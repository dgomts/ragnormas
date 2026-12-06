// rag-normas na Cloudflare: a mesma API da versão local (rag/web.py), com
// busca no D1 (FTS5) + vetores num arquivo estático, LLM do Workers AI e um
// limite diário de perguntas por pessoa e no total.
//
// Porta de rag/retrieve.py e rag/answer.py: mudou o motor, não as regras.
// Prompts e esquemas vêm de src/gerado/prompts.json (exportados de rag.answer).

import P from "./gerado/prompts.json";

// O Llama no JSON mode deixa "citacoes" vazio se o esquema permitir. Exigir uma
// citação é seguro: quando "encontrou" é false, as citações são descartadas.
const ESQUEMA_RESPOSTA = structuredClone(P.esquema_resposta);
ESQUEMA_RESPOSTA.properties.citacoes.minItems = 1;

const MODELO_EMBED = "@cf/google/embeddinggemma-300m";
const MODELOS_LLM = {
  "llama-3.3-70b": { id: "@cf/meta/llama-3.3-70b-instruct-fp8-fast", jsonMode: true },
  // Testados em 06/12/2026: qwen3-30b-a3b foi descontinuado em 20/11/2026; gemma-4-26b
  // gasta o limite de tokens raciocinando antes do JSON.
  "llama-3.1-8b": { id: "@cf/meta/llama-3.1-8b-instruct", jsonMode: true },
};
const RRF_K = 10;
const CANDIDATOS = 30;
const PESO_CABECALHO = 2.0;
const MAX_PERGUNTA = 500;
const MAX_IDS = 12;
const MAX_K_LLM = 8;

const PALAVRAS_VAZIAS = new Set(`a à ao aos as às o os um uma uns umas de da das do dos dum duma em na nas no nos
num numa por pela pelas pelo pelos para pra com sem sob sobre entre até após
e ou mas se que qual quais quando como onde quem cujo cuja é são ser sido está
estão foi há ter tem têm deve devem pode podem posso qual quanto quantos quanta
meu minha seu sua seus suas isso isto esse essa este esta aquele aquela não sim
mais menos muito já ainda também lá cá eu você ele ela eles elas nós vocês`.split(/\s+/));

const REF_ARTIGO = /\bart(?:igo)?s?\.?\s*(\d+)\s*[º°o]?(?:\s*-\s*([A-Za-z])\b)?/gi;
const REF_ITEM = /\bite(?:m|ns)\s+(\d+(?:\.\d+)+)/gi;
const REF_ANEXO = /\banexo\s+([IVXLC]+|[A-Z])\b/gi;

class ErroHttp extends Error {
  constructor(status, mensagem) { super(mensagem); this.status = status; }
}

// ───────────────────────────────────────────── busca

function termoFts(p) {
  if (/^\d+$/.test(p) || [...p].length < 5) return `"${p}"`;
  const letras = [...p];
  return `"${letras.slice(0, Math.max(4, letras.length - 3)).join("")}"*`;
}

async function bm25(env, pergunta, n = CANDIDATOS) {
  const termos = (pergunta.toLowerCase().match(/[\p{L}\p{N}_º°§]+/gu) || [])
    .filter((t) => /^\d+$/.test(t) || (!PALAVRAS_VAZIAS.has(t) && [...t].length > 1));
  if (!termos.length) return [];
  const consulta = [...new Set(termos.map(termoFts))].join(" OR ");
  const { results } = await env.DB.prepare(
    "SELECT rowid FROM trecho_fts WHERE trecho_fts MATCH ? ORDER BY bm25(trecho_fts, ?, 1.0) LIMIT ?",
  ).bind(consulta, PESO_CABECALHO, n).all();
  return results.map((r) => r.rowid);
}

let VETORES = null; // Float32Array, carregado uma vez por isolate
async function vetores(env, origem) {
  if (!VETORES) {
    const r = await env.ASSETS.fetch(new URL("/dados/vetores.bin", origem));
    if (!r.ok) throw new ErroHttp(500, "vetores não encontrados");
    VETORES = new Float32Array(await r.arrayBuffer());
  }
  return VETORES;
}

async function embeddings(env, textos) {
  const r = await env.AI.run(MODELO_EMBED, { text: textos });
  return r.data.map((v) => {
    const norma = Math.hypot(...v) || 1;
    return Float32Array.from(v, (x) => x / norma);
  });
}

function vetorial(V, q, n = CANDIDATOS) {
  const dim = P.dimensao, total = V.length / dim;
  const scores = new Float32Array(total);
  for (let i = 0; i < total; i++) {
    let s = 0;
    const base = i * dim;
    for (let j = 0; j < dim; j++) s += V[base + j] * q[j];
    scores[i] = s;
  }
  const idx = Array.from({ length: total }, (_, i) => i);
  idx.sort((a, b) => scores[b] - scores[a]);
  return idx.slice(0, n).map((i) => i + 1); // rowid = posição + 1
}

async function referencias(env, pergunta) {
  const filtros = [];
  for (const [, num, letra] of pergunta.matchAll(REF_ARTIGO)) {
    const sufixo = `art-${num}` + (letra ? `-${letra.toLowerCase()}` : "");
    filtros.push(["id LIKE ? OR id LIKE ?", [`%:${sufixo}`, `%:${sufixo}-p%`]]);
  }
  for (const [, num] of pergunta.matchAll(REF_ITEM)) filtros.push(["ref LIKE ? OR ref LIKE ?", [`%item ${num}`, `%itens ${num} a %`]]);
  for (const [, num] of pergunta.matchAll(REF_ANEXO)) filtros.push(["ref LIKE ?", [`%Anexo ${num.toUpperCase()}%`]]);
  if (!filtros.length) return [];
  const res = await env.DB.batch(filtros.map(([w, a]) =>
    env.DB.prepare(`SELECT rowid FROM trecho WHERE ${w} ORDER BY rowid LIMIT 6`).bind(...a)));
  return [...new Set(res.flatMap((r) => r.results.map((x) => x.rowid)))];
}

async function trechosPorRowid(env, rowids) {
  if (!rowids.length) return [];
  const { results } = await env.DB.prepare(
    `SELECT * FROM trecho WHERE rowid IN (${rowids.map(() => "?").join(",")})`).bind(...rowids).all();
  const por = new Map(results.map((r) => [r.rowid, { ...r, caminho: JSON.parse(r.caminho), vigente: !!r.vigente }]));
  return rowids.map((id) => por.get(id)).filter(Boolean);
}

async function buscar(env, origem, pergunta, k, extras = []) {
  const consultas = [pergunta, ...extras];
  const [V, qs, refs, ...lexicas] = await Promise.all([
    vetores(env, origem),
    embeddings(env, consultas.map((t) => `task: search result | query: ${t}`)),
    referencias(env, pergunta),
    ...consultas.map((c) => bm25(env, c)),
  ]);
  const listas = { referencia: refs };
  consultas.forEach((_, i) => {
    const suf = i ? `_extra${i}` : "";
    listas[`bm25${suf}`] = lexicas[i];
    listas[`vetor${suf}`] = vetorial(V, qs[i]);
  });
  const scores = new Map(), origens = new Map();
  for (const [nome, rowids] of Object.entries(listas)) {
    const peso = nome === "referencia" ? 2.0 : 1.0;
    rowids.forEach((rowid, i) => {
      scores.set(rowid, (scores.get(rowid) || 0) + peso / (RRF_K + i + 1));
      if (!origens.has(rowid)) origens.set(rowid, {});
      origens.get(rowid)[nome] = i + 1;
    });
  }
  const melhores = [...scores.keys()].sort((a, b) => scores.get(b) - scores.get(a)).slice(0, k);
  return (await trechosPorRowid(env, melhores)).map((t) => ({ trecho: t, origens: origens.get(t.rowid) }));
}

const CAMPOS = ["id", "doc", "titulo_doc", "edicao", "ref", "pagina_inicio", "pagina_fim", "caminho", "vigente", "nota", "texto"];
const trechoPublico = (t, origens) => {
  const d = Object.fromEntries(CAMPOS.map((c) => [c, t[c] ?? null]));
  if (origens) d.origens = origens;
  return d;
};

// ───────────────────────────────────────────── LLM

function extrairJson(texto) {
  const limpo = String(texto).replace(/<think>[\s\S]*?<\/think>/g, "").replace(/```(?:json)?/g, "");
  const ini = limpo.indexOf("{"), fim = limpo.lastIndexOf("}");
  if (ini < 0 || fim < ini) throw new ErroHttp(502, "o modelo não devolveu JSON");
  return JSON.parse(limpo.slice(ini, fim + 1));
}

async function gerarJson(env, modelo, sistema, usuario, esquema, maxTokens) {
  const m = MODELOS_LLM[modelo];
  const pedido = {
    messages: [
      { role: "system", content: m.jsonMode ? sistema
        : `${sistema}\n\nResponda só com um objeto JSON válido neste esquema, sem texto antes ou depois:\n${JSON.stringify(esquema)}` },
      { role: "user", content: m.jsonMode ? usuario : `${usuario}\n\n/no_think` },
    ],
    max_tokens: maxTokens,
    temperature: 0,
  };
  if (m.jsonMode) pedido.response_format = { type: "json_schema", json_schema: esquema };
  const inicio = Date.now();
  let r;
  try {
    r = await env.AI.run(m.id, pedido);
  } catch (e) {
    const msg = String(e?.message || e);
    if (/4006|daily free allocation|neurons/i.test(msg)) throw new ErroHttp(429, "COTA_DIA");
    throw new ErroHttp(502, `o LLM falhou: ${msg.slice(0, 160)}`);
  }
  const bruto = r?.response ?? r?.choices?.[0]?.message?.content ?? r;
  if (env.DEBUG) console.log("BRUTO", modelo, JSON.stringify(r).slice(0, 3000));
  const dados = typeof bruto === "object" && bruto !== null ? bruto : extrairJson(bruto);
  const u = r?.usage || {};
  return { dados, entrada: u.prompt_tokens || 0, saida: u.completion_tokens || 0, neurons: u.neurons || 0,
    segundos: (Date.now() - inicio) / 1000 };
}

function formatarTrechos(trechos) {
  return trechos.map((t, i) => {
    const pag = t.pagina_inicio === t.pagina_fim ? `p. ${t.pagina_inicio}` : `pp. ${t.pagina_inicio}-${t.pagina_fim}`;
    let cab = `[${i + 1}] ${t.titulo_doc}, ${t.ref} (${pag})`;
    if (t.caminho.length) cab += "\nLocalização: " + t.caminho.join(" › ");
    if (!t.vigente) cab += `\nEDIÇÃO DESATUALIZADA: ${t.nota}`;
    return `${cab}\n${t.texto}`;
  }).join("\n\n");
}

// ───────────────────────────────────────────── conferência das citações

function normalizar(texto) {
  return String(texto).toLowerCase().normalize("NFKD").replace(/\p{M}/gu, "")
    .replace(/[^\p{L}\p{N}_%§º°≤≥<>=,]+/gu, " ").replace(/\s+/g, " ").trim();
}

// Maior trecho em comum entre a[alo:ahi] e b[blo:bhi] (como difflib.find_longest_match).
function maiorBloco(a, b, alo, ahi, blo, bhi) {
  let melhor = { i: alo, j: blo, n: 0 };
  let ant = new Int32Array(bhi - blo + 1), cur = new Int32Array(bhi - blo + 1);
  for (let i = alo; i < ahi; i++) {
    for (let j = blo; j < bhi; j++) {
      const v = a.charCodeAt(i) === b.charCodeAt(j) ? ant[j - blo] + 1 : 0;
      cur[j - blo + 1] = v;
      if (v > melhor.n) melhor = { i: i - v + 1, j: j - v + 1, n: v };
    }
    [ant, cur] = [cur, ant];
    cur.fill(0);
  }
  return melhor;
}
// Soma dos blocos casados em ordem (como difflib.get_matching_blocks).
function casados(a, b, alo = 0, ahi = a.length, blo = 0, bhi = b.length) {
  if (alo >= ahi || blo >= bhi) return 0;
  const m = maiorBloco(a, b, alo, ahi, blo, bhi);
  if (!m.n) return 0;
  return m.n + casados(a, b, alo, m.i, blo, m.j) + casados(a, b, m.i + m.n, ahi, m.j + m.n, bhi);
}
function citacaoConfere(citacao, texto, minimo = 0.9) {
  const c = normalizar(citacao), t = normalizar(texto);
  if (c.length < 8) return false;
  if (t.includes(c)) return true;
  if (maiorBloco(t, c, 0, t.length, 0, c.length).n / c.length >= minimo) return true;
  return casados(t, c) / c.length >= minimo;
}

const RECUSA = /nao encontrei|nao (?:ha|existe|existem) (?:informac|mencao|dados)|nao (?:contem|contém|mencionam?|especificam?|trazem|tratam|abordam)|nao (?:consta|constam|esta|estao) (?:nos|nas|presentes)|sem informac|nao e possivel (?:determinar|calcular|responder|afirmar)/;
const pareceRecusa = (r) => RECUSA.test(normalizar(r));
const marcadores = (s) => [...String(s).matchAll(/\[(\d+)\]/g)].map((m) => +m[1]);

function montarResposta(pergunta, dados, trechos, reescrita, modelo, tempos, tokens, avisos) {
  let citacoes = [];
  for (const c of dados.citacoes || []) {
    const n = c?.trecho;
    if (!Number.isInteger(n) || n < 1 || n > trechos.length) { avisos.push(`citação aponta para trecho inexistente: ${n}`); continue; }
    const t = trechos[n - 1];
    citacoes.push({ n, ref: t.ref, titulo_doc: t.titulo_doc, pagina: t.pagina_inicio,
      citacao: c.citacao || "", verificada: citacaoConfere(c.citacao || "", t.texto) });
  }
  // O Llama às vezes deixa "citacoes" vazio e copia a frase da norma num ponto.
  // O ponto entra como citação só se conferir no texto do trecho que ele marca.
  if (!citacoes.length && dados.encontrou) {
    for (const p of dados.pontos || []) {
      const fontes = [...new Set(marcadores(p?.texto))].filter((n) => n >= 1 && n <= trechos.length);
      const frase = String(p?.texto || "").replace(/\s*\[\d+\]/g, "").trim();
      if (fontes.length !== 1 || !citacaoConfere(frase, trechos[fontes[0] - 1].texto)) continue;
      const t = trechos[fontes[0] - 1];
      citacoes.push({ n: fontes[0], ref: t.ref, titulo_doc: t.titulo_doc, pagina: t.pagina_inicio, citacao: frase, verificada: true });
    }
    if (citacoes.length) avisos.push("citações tiradas dos pontos copiados da norma");
  }
  let texto = String(dados.resposta || "").trim();
  const encontrou = !!dados.encontrou && citacoes.length > 0 && !pareceRecusa(texto);
  let pontos = [];
  if (!encontrou) {
    citacoes = [];
    if (!pareceRecusa(texto)) texto = P.sem_resposta;
  } else {
    for (const p of dados.pontos || []) {
      const tipo = p?.tipo, ptexto = String(p?.texto || "").trim();
      if (!P.tipos_ponto.includes(tipo) || !ptexto) { avisos.push(`ponto descartado (tipo ${tipo} ou texto vazio)`); continue; }
      const fontes = [...new Set(marcadores(ptexto).filter((n) => n >= 1 && n <= trechos.length))].sort((a, b) => a - b);
      pontos.push({ tipo, texto: ptexto, fontes });
    }
    if (pontos.length > P.max_pontos) { avisos.push(`${pontos.length} pontos; mantidos os ${P.max_pontos} primeiros`); pontos = pontos.slice(0, P.max_pontos); }
    const sem = pontos.filter((p) => !p.fontes.length).length;
    if (sem) avisos.push(`${sem} ponto(s) sem número de trecho`);
  }
  const fora = [...new Set(marcadores([texto, ...pontos.map((p) => p.texto)].join(" ")))].filter((n) => n < 1 || n > trechos.length).sort((a, b) => a - b);
  if (fora.length) avisos.push(`resposta marca trechos inexistentes: [${fora.join(", ")}]`);
  if (encontrou && !citacoes.some((c) => c.verificada)) avisos.push("nenhuma citação confere com o texto dos trechos");
  tempos.total = Object.values(tempos).reduce((a, b) => a + b, 0);
  return { resposta: texto, encontrou, modelo, pontos, termos: reescrita, avisos, tempos, tokens, citacoes,
    trechos: trechos.map((t) => trechoPublico(t)) };
}

async function perguntar(env, origem, pergunta, k, modelo) {
  const tempos = {}, tokens = { entrada: 0, saida: 0, neurons: 0 }, avisos = [];
  let reescrita = null;
  try {
    const s = await gerarJson(env, modelo, P.sistema_reescrita, `Pergunta: ${pergunta}\nTermos:`, P.esquema_reescrita, 128);
    const termos = (s.dados.termos || []).map((t) => String(t).trim()).filter(Boolean);
    reescrita = termos.slice(0, 6).join(", ") || null;
    tempos.reescrita = s.segundos;
    tokens.entrada += s.entrada; tokens.saida += s.saida; tokens.neurons += s.neurons;
  } catch (e) {
    if (e.message === "COTA_DIA") throw e;
    avisos.push(`reescrita falhou: ${e.message}`);
  }
  const ini = Date.now();
  const trechos = (await buscar(env, origem, pergunta, k, reescrita ? [reescrita] : [])).map((r) => r.trecho);
  tempos.busca = (Date.now() - ini) / 1000;
  const termos = reescrita ? `\nEm termos da norma, a pergunta trata de: ${reescrita}` : "";
  const usuario = `Pergunta: ${pergunta}${termos}\n\nTrechos:\n\n${formatarTrechos(trechos)}\n\nPergunta (repetida): ${pergunta}${termos}`;
  const s = await gerarJson(env, modelo, P.sistema_resposta, usuario, ESQUEMA_RESPOSTA, 1536);
  tempos.geracao = s.segundos;
  tokens.entrada += s.entrada; tokens.saida += s.saida; tokens.neurons += s.neurons;
  return montarResposta(pergunta, s.dados, trechos, reescrita, modelo, tempos, tokens, avisos);
}

// ───────────────────────────────────────────── limite de uso

const hoje = () => new Date().toISOString().slice(0, 10); // a cota da Cloudflare zera às 00:00 UTC

async function chaveDe(request, env) {
  const ip = request.headers.get("CF-Connecting-IP") || "local";
  const bytes = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(`${env.SAL || "rag-normas"}:${ip}`));
  return [...new Uint8Array(bytes).slice(0, 12)].map((b) => b.toString(16).padStart(2, "0")).join(""); // o IP não é guardado
}

async function usoDe(env, chave) {
  const { results } = await env.DB.prepare("SELECT chave, n FROM uso WHERE dia = ? AND chave IN (?, '__total__', '__fechado__', '__neurons__')")
    .bind(hoje(), chave).all();
  const n = Object.fromEntries(results.map((r) => [r.chave, r.n]));
  return { pessoa: n[chave] || 0, total: n.__total__ || 0, neurons: n.__neurons__ || 0, fechado: !!n.__fechado__ };
}

async function contar(env, chave) {
  const sql = "INSERT INTO uso (dia, chave, n) VALUES (?, ?, 1) ON CONFLICT (dia, chave) DO UPDATE SET n = n + 1 RETURNING n";
  const [p, t] = await env.DB.batch([env.DB.prepare(sql).bind(hoje(), chave), env.DB.prepare(sql).bind(hoje(), "__total__")]);
  return { pessoa: p.results[0].n, total: t.results[0].n };
}

const limites = (env) => ({ pessoa: +(env.LIMITE_PESSOA || 5), total: +(env.LIMITE_TOTAL || 70),
  neurons: +(env.LIMITE_NEURONS || 9000) });

async function somarNeurons(env, n) {
  if (!n) return;
  await env.DB.prepare("INSERT INTO uso (dia, chave, n) VALUES (?, '__neurons__', ?) ON CONFLICT (dia, chave) DO UPDATE SET n = n + excluded.n")
    .bind(hoje(), Math.ceil(n)).run();
}

// ───────────────────────────────────────────── HTTP

const json = (dados, status = 200) => new Response(JSON.stringify(dados), {
  status, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" } });

async function corpoJson(request) {
  const texto = await request.text();
  if (texto.length > 8192) throw new ErroHttp(413, "pedido grande demais");
  try {
    const d = JSON.parse(texto || "{}");
    if (d && typeof d === "object" && !Array.isArray(d)) return d;
  } catch {}
  throw new ErroHttp(400, "JSON inválido");
}

async function api(request, env, url) {
  const caminho = url.pathname;
  const estatico = { "/api/folhas": "folhas", "/api/temas": "temas", "/api/prontas": "prontas" }[caminho];
  if (request.method === "GET" && estatico) return env.ASSETS.fetch(new URL(`/dados/${estatico}.json`, url));

  if (request.method === "GET" && caminho === "/api/status") {
    const docs = await (await env.ASSETS.fetch(new URL("/dados/docs.json", url))).json();
    const lim = limites(env);
    const uso = await usoDe(env, await chaveDe(request, env));
    const restantes = uso.fechado || uso.neurons >= lim.neurons ? 0 : Math.max(0, Math.min(lim.pessoa - uso.pessoa, lim.total - uso.total));
    return json({ perfil: "publico", docs: docs.docs, k: P.k_padrao,
      llm: { disponivel: restantes > 0, modelo: env.MODELO || "llama-3.3-70b",
        erro: restantes > 0 ? null : "limite de perguntas de hoje atingido" },
      nuvem: { restantes, limite_pessoa: lim.pessoa, zera: "21h (horário de Brasília)" } });
  }
  if (request.method !== "POST") throw new ErroHttp(404, "não encontrado");

  const dados = await corpoJson(request);
  if (caminho === "/api/trechos") {
    const ids = dados.ids;
    if (!Array.isArray(ids) || !ids.every((i) => typeof i === "string")) throw new ErroHttp(400, "ids deve ser uma lista de textos");
    const lista = ids.slice(0, MAX_IDS);
    if (!lista.length) return json({ trechos: [] });
    const { results } = await env.DB.prepare(`SELECT * FROM trecho WHERE id IN (${lista.map(() => "?").join(",")})`).bind(...lista).all();
    const por = new Map(results.map((r) => [r.id, r]));
    return json({ trechos: lista.map((i) => por.get(i)).filter(Boolean)
      .map((r) => trechoPublico({ ...r, caminho: JSON.parse(r.caminho), vigente: !!r.vigente })) });
  }

  const pergunta = String(dados.pergunta || "").trim();
  if (!pergunta) throw new ErroHttp(400, "escreva uma pergunta");
  if (pergunta.length > MAX_PERGUNTA) throw new ErroHttp(400, `pergunta com mais de ${MAX_PERGUNTA} caracteres`);
  let k = parseInt(dados.k ?? P.k_padrao, 10);
  if (!Number.isFinite(k)) throw new ErroHttp(400, "k inválido");
  k = Math.min(Math.max(k, 1), 20);

  if (caminho === "/api/buscar") {
    const termos = String(dados.termos || "").trim().slice(0, MAX_PERGUNTA);
    const ini = Date.now();
    const res = await buscar(env, url, pergunta, k, termos ? [termos] : []);
    return json({ trechos: res.map((r) => trechoPublico(r.trecho, r.origens)), segundos: (Date.now() - ini) / 1000 });
  }
  if (caminho === "/api/perguntar") {
    const lim = limites(env);
    const chave = await chaveDe(request, env);
    const uso = await usoDe(env, chave);
    if (uso.fechado || uso.total >= lim.total || uso.neurons >= lim.neurons)
      throw new ErroHttp(429, "As perguntas ao LLM de hoje acabaram. Voltam às 21h (horário de Brasília). Enquanto isso, use o modo Só busca ou as folhas.");
    if (uso.pessoa >= lim.pessoa)
      throw new ErroHttp(429, `Você já fez as ${lim.pessoa} perguntas ao LLM de hoje. Voltam às 21h (horário de Brasília). O modo Só busca continua liberado.`);
    await contar(env, chave);
    try {
      const modelo = MODELOS_LLM[dados.modelo] && env.PERMITIR_TROCA_MODELO ? dados.modelo : (env.MODELO || "llama-3.3-70b");
      const r = await perguntar(env, url, pergunta, Math.min(k, MAX_K_LLM), modelo);
      await somarNeurons(env, r.tokens.neurons);
      return json(r);
    } catch (e) {
      if (e.message === "COTA_DIA") {
        await env.DB.prepare("INSERT OR REPLACE INTO uso (dia, chave, n) VALUES (?, '__fechado__', 1)").bind(hoje()).run();
        throw new ErroHttp(429, "A cota grátis de LLM de hoje acabou. Volta às 21h (horário de Brasília). O modo Só busca continua liberado.");
      }
      throw e;
    }
  }
  throw new ErroHttp(404, "não encontrado");
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (!url.pathname.startsWith("/api/")) return env.ASSETS.fetch(request);
    if (env.DEBUG && url.pathname === "/api/_teste") {
      const casos = JSON.parse(url.searchParams.get("c"));
      const saida = [];
      for (const [modelo, entrada] of casos) {
        try { const r = await env.AI.run(modelo, entrada); saida.push({ modelo, ok: url.searchParams.get("inteiro") ? r : JSON.stringify(r).slice(0, 300) }); }
        catch (e) { saida.push({ modelo, erro: String(e?.message || e), nome: e?.name }); }
      }
      return json(saida);
    }
    try {
      return await api(request, env, url);
    } catch (e) {
      if (e instanceof ErroHttp) return json({ erro: e.message }, e.status);
      console.error(e);
      return json({ erro: `erro interno: ${e?.name || "Error"}` }, 500);
    }
  },
};
