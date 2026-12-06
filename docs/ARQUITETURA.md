# Arquitetura do rag-normas

RAG sobre normas do setor elétrico que responde com citação obrigatória (documento, artigo ou item, página) e um conjunto de evals que mede acerto, citação e custo por pergunta.

Para uma visão rápida, com diagramas de fluxo, veja [OVERVIEW.md](OVERVIEW.md).

## Corpus

| Documento | Fonte | No repositório | Perfil |
|---|---|---|---|
| REN ANEEL 1.000/2021, texto compilado (alterações até a REN 1.181/2026) | Leis.org, texto público | Markdown | público e local |
| PRODIST Módulo 8 (hoje a rev. 12; falta a revisão vigente) | ANEEL, público | Markdown | público e local |
| Lei 14.300/2022 (marco legal da micro e minigeração), norma atualizada | Câmara dos Deputados, texto público | Markdown | público e local |
| NBR 5410, NBR 5419 | ABNT, direitos autorais | nunca | só local |

Os PDFs ficam só na máquina do autor, em `data/pdf/`, e nunca entram no git. O Markdown dos textos públicos (REN 1.000, PRODIST Módulo 8 e Lei 14.300) está no repositório, em `data/md/`: quem clonar pula a conversão e roda direto `rag.chunk` e `rag.index`. O Markdown das NBRs, não: ele reproduz o texto integral da norma.

Os metadados de cada documento (edição, vigência, perfil, padrões de ruído) ficam em `corpus.toml`.

O perfil `publico` indexa só os textos públicos (ANEEL e a Lei 14.300) e é o que roda na demonstração do site. O perfil `local` inclui as NBRs, para demonstrar em entrevista.

## Pipeline

```
PDF ──pdf_to_md.py──▶ Markdown com <!-- pagina: N -->
    ──chunk.py──▶ trechos com metadados (JSONL)
    ──index.py──▶ índice léxico (BM25) + índice vetorial
pergunta ──busca híbrida──▶ top-k trechos ──LLM local──▶ resposta com citações verificadas
```

### 1. Divisão por estrutura da norma (`chunk.py`)

O texto é dividido pela estrutura da norma, e não por número fixo de tokens:

- **REN 1.000 (`artigos`):** um trecho por artigo, com seus parágrafos e incisos. Um artigo longo é dividido por parágrafo ou inciso, e cada parte repete o caput (e o parágrafo ou inciso de origem). No texto compilado, a redação revogada (riscada) é removida, e um artigo revogado vira "Art. N. Revogado." com a nota de revogação, para o RAG saber responder que ele não vale mais.
- **PRODIST e NBR (`itens`):** os itens de um capítulo são agrupados em trechos de 1.200 a 2.400 caracteres, quebrando de preferência no começo de um item de 2 níveis (`2.3`). Se uma tabela é dividida, cada parte repete o cabeçalho. Os anexos viram trechos próprios.
- **Cabeçalho de contexto:** cada trecho carrega o caminho da hierarquia, por exemplo "REN 1.000 › Título II › Cap. IV › Seção III › Art. 421". Esse caminho vai no texto indexado e também no prompt.

Metadados de cada trecho: `doc`, `edicao`, `vigente` (sim ou não), `nota`, `ref` (por exemplo "Art. 2º (incisos XIII a XXIII)" ou "Seção 8.1, itens 2.3 a 2.3.2.3"), `pagina_inicio`, `pagina_fim`, `caminho`, `perfil`. Saída: `data/chunks/<doc>.jsonl`, gerada por `python -m rag.chunk`.

Limites conhecidos da conversão, para os evals confirmarem: fórmulas que no PDF são desenho (DRP, DRC) saem desmontadas, e algumas tabelas da NBR 5410:1997 saem com as colunas embaralhadas.

### 2. Índice e busca híbrida (`index.py`, `retrieve.py`)

`python -m rag.index` monta um índice por perfil em `data/index/<perfil>/`: `indice.sqlite` (trechos e FTS5), `vetores.npy` e `meta.json`.

- **Léxica:** BM25 em SQLite FTS5, sem distinguir acentos. O cabeçalho (documento, referência, caminho) pesa o dobro do texto. Como o FTS5 não tem stemmer para português, cada palavra vira um prefixo: "suspender" vira `suspen*` e casa com "suspensão". Pega bem siglas e números (DRP, "10 dias úteis", "subgrupo A4").
- **Vetorial:** `embeddinggemma:300m` servido pelo Ollama (API `/api/embed`), com os prefixos de tarefa do modelo (`title: … | text: …` para trechos, `task: search result | query: …` para perguntas). São 768 dimensões normalizadas, e a busca é exata em NumPy. Os vetores ficam em cache SQLite pelo hash do texto, então trocar um documento só recalcula o que mudou. A indexação completa do perfil público leva cerca de 1,5 minuto num M2 de 8 GB.
- **Referências explícitas:** "art. 421", "item 2.3" e "Anexo IV" entram direto, com peso dobrado.
- **Fusão:** Reciprocal Rank Fusion de 30 candidatos por busca, com k = 10 em vez do usual 60. Com k = 60, quem aparece em todas as listas em posições medianas vencia quem era 1º em 3 de 5 listas: na pergunta da geladeira, o Art. 613 ficava em 8º. Com k = 10 e os termos da norma, o trecho certo fica entre os 6 primeiros nas 32 perguntas com referência, e o MRR sobe de 0,835 para 0,909. O valor foi ajustado no próprio gabarito; confirmar quando o gabarito crescer.

Limite conhecido: pergunta em linguagem do dia a dia ("cortar a luz no fim de semana") fica longe do vocabulário da norma ("suspensão do fornecimento… sextas-feiras, sábados, domingos"). Nesse teste, o Art. 359 ficou em 15º. A próxima etapa testa reescrever a pergunta em termos normativos com o LLM antes da busca, medindo nos evals.

### 3. Geração com citação verificada (`answer.py`, `llm.py`)

Tudo roda local, sem custo por uso: o LLM é o `qwen3:4b` no Ollama (o maior que cabe em 8 GB de RAM), configurável por `RAG_MODELO`.

O Ollama pode rodar em outra máquina da rede, com mais memória para um modelo maior. Nela, suba o servidor com `OLLAMA_HOST=0.0.0.0 ollama serve` e baixe o modelo. Aqui, aponte o LLM para lá com `OLLAMA_URL=http://<ip>:11434 RAG_MODELO=qwen3:14b`. Os embeddings seguem `OLLAMA_EMBED_URL`, que por padrão é o mesmo endereço; para mantê-los nesta máquina, use `OLLAMA_EMBED_URL=http://localhost:11434`. O modelo de embeddings tem que ser o mesmo do índice (`embeddinggemma:300m`), onde quer que rode. A porta 11434 não tem autenticação: abra-a só na rede local.

Na demonstração da Cloudflare (`cloudflare/src/worker.js`), a geração usa o `llama-3.3-70b-instruct-fp8-fast` do Workers AI, com os mesmos prompts (exportados de `rag.answer`) e a mesma conferência das citações. Duas diferenças, ambas por comportamento do Llama medido nos evals de 06/12/2026: o esquema exige ao menos uma citação (sem isso ele deixava a lista vazia; quando `encontrou` é false as citações são descartadas do mesmo jeito), e um ponto copiado literalmente da norma vira citação se conferir no trecho que marca. Numa amostra de 30 perguntas, cerca de 85 a 90% de acerto, 100% das citações conferidas, 7 a 25 s por resposta e cerca de 190 neurons por pergunta. Os vetores do `embeddinggemma-300m` do Workers AI são idênticos aos do Ollama (cosseno 1,0), então o índice local serve sem recalcular.

1. **Termos da norma:** uma chamada curta extrai de 3 a 6 termos técnicos da pergunta ("cortar a luz" → "suspensão do fornecimento", "inadimplemento"). Os termos viram consultas extras na busca e entram no prompt. É o que leva o Art. 359 ao 1º lugar na pergunta "a distribuidora pode cortar a luz no fim de semana?".
2. **Resposta em JSON forçado por esquema:** `citacoes` (número do trecho + frase literal), `encontrou` e `resposta` com marcadores `[n]`. Temperatura 0, contexto de 8k tokens.
3. **Verificação:** cada frase citada é conferida contra o texto do trecho (normalização + similaridade ≥ 0,9). Citação que não confere é descartada; sem citação válida, ou quando o modelo recusa com outras palavras, a resposta vira "Não encontrei a resposta nas normas indexadas.". Trecho de edição revogada gera aviso.
4. **Modo `--raciocinio`:** deixa o Qwen3 pensar antes de responder. Acerta mais em perguntas coloquiais, mas leva ~6 min por resposta nesta máquina (contra 30 a 70 s no modo rápido, o padrão).

### 4. Interface

- **Página local** (`python -m rag.web`, em http://127.0.0.1:8765): servidor com a biblioteca padrão (`rag/web.py`) e uma página sem build (`web/index.html`). Escuta só em 127.0.0.1. Tem dois modos:
  - **Só busca:** mostra os trechos que iriam para o LLM, com a posição de cada um em cada busca (BM25, vetores, termos). Usa só o modelo de embeddings (~0,7 GB). Um campo opcional de "termos da norma" simula a reescrita da pergunta sem o LLM.
  - **Resposta do LLM:** a resposta com marcadores `[n]`. Cada marcador leva ao trecho, onde a frase citada aparece grifada; uma citação que não confere ganha sublinhado ondulado e um selo "não confere". Carrega o LLM (~3,5 GB com o `qwen3:4b`), que o Ollama descarrega 2 minutos depois (`RAG_KEEP_ALIVE`). O modo fica desativado quando o Ollama ou o modelo não estão disponíveis.
- **Folhas de consulta** (`folhas/*.md`, lidas por `rag/folhas.py`): a página abre num índice de folhas, no espírito de uma coleção de cheatsheets. Hoje são seis: Modalidade tarifária, Qualidade de energia (PRODIST Módulo 8), Micro e minigeração (REN 1.000 e Lei 14.300), Ligação nova e vistoria, Suspensão e religação, e Ressarcimento de danos elétricos. Cada folha tem seções em grade (`## Seção {.cols-3}`) e blocos (`### Bloco {.span-2 .alerta}`) com tabelas curtas, listas, notas, um passo a passo (`@fluxo id`) e as perguntas respondidas do tema (`@perguntas tema`). Toda linha termina com as referências (`art-221`, `ren1000:art-437`, `seção-8.1-4.3`), e cada uma vira um chip que abre o texto da norma num painel lateral, com os números da linha grifados.
  - **Verificador:** `python -m rag.folhas` confere que todo número de cada linha aparece no texto dos trechos citados, ignorando os números de artigo, parágrafo e inciso. Linha com número sem referência, que não confere ou com referência fora do índice é acusada, aparece marcada na página e faz o comando sair com erro. A folha mostra no topo quantas linhas conferem.
  - **Busca ⌘K** (ou Ctrl+K e /): procura sem acento em folhas, seções, linhas, passo a passo e perguntas respondidas. Escolher uma linha leva até ela na folha. No fim da lista ficam "Buscar no texto das normas" e "Perguntar ao LLM", o plano B.
  - As folhas, o `temas.toml` e o `prontas.json` são relidos a cada pedido; editar não exige reiniciar o servidor.
- **Fluxos de solicitação** (`[[tema.fluxo]]` no `temas.toml`): o passo a passo de um pedido, em ordem: troca de modalidade, redução e aumento de demanda, opção do grupo A pelo faturamento do grupo B, reclamação de tensão, conexão de micro e minigeração, ligação nova, religação e pedido de ressarcimento de danos. Cada etapa diz quem age (conferir, consumidor ou distribuidora), o prazo que a norma fixa, a condição em que vale ("se…") e os dispositivos. Não usa o LLM. Quando a norma indexada não fixa um prazo, a nota do fluxo diz isso em vez de preencher. Aparecem dentro das folhas e no "como proceder" das respostas.
- **Perguntas já respondidas** (`prontas.json`, gerado por `python -m rag.prontas`): lista na abertura, com filtro por tema, e no fim de cada folha. Cada resposta abre na hora, sem LLM: resposta curta, pontos, "como proceder" e os trechos citados. Vêm de uma pasta de `evals/externo` (hoje, as respostas do teste do formato de trabalho escritas pelo Claude). O gerador reconfere tudo com `montar_resposta` e só publica a resposta com todas as citações conferidas, sem avisos e com todo ponto ligado a um trecho. Se o índice mudar, a página recusa abrir a resposta e pede para gerar de novo.
- **Como proceder**: toda resposta, pronta ou do LLM, mostra o fluxo de solicitação ligado a ela. A ligação é determinística, não vem do LLM: cada fluxo declara `gatilhos` (os artigos que o tornam pertinente) e vence o que tiver mais gatilhos entre os trechos citados (citação vale 2, fonte de ponto vale 1). As etapas que usam os trechos citados ficam em laranja. Resposta sem gatilho, como a de limite de harmônicos, fica sem fluxo.
- **No celular** (até 640 px): a página foi revista em 390 px com uma crítica de UX (skill impeccable, comandos `critique` e `adapt`), pensando em quem confere um valor em pé, com uma mão. O que mudou:
  - **Tabela vira ficha.** Em 390 px as tabelas de três ou quatro colunas espremiam o texto em colunas de duas palavras e empurravam o chip do artigo para fora da tela. Agora cada linha mostra o rótulo e o artigo lado a lado, e os valores embaixo. Quando a tabela tem mais de um valor por linha, cada valor leva o nome da coluna em cima (`data-rotulo`). O cabeçalho continua no HTML para leitores de tela.
  - **Topo numa tela só.** Título alinhado à esquerda e menor (31 px), sem os contadores da coleção. "Trechos" e "termos" ficam atrás de "Ajustes da busca", porque são opções de quem já conhece a busca. Os dois modos dividem a largura em partes iguais.
  - **Coleção como índice.** No desktop são blocos coloridos. No celular, a mesma coleção vira uma lista: um quadrado pequeno na cor do condutor, o título, a linha de apoio e o ícone do tipo à direita. A primeira fileira, que repetia as folhas listadas logo abaixo, some. A página de abertura caiu de cerca de 17.300 px para 12.000 px de altura.
  - **Busca ⌘K.** O tipo do resultado (folha, seção, passo a passo) fica acima do título, e não numa coluna à direita. Em tela de toque somem as dicas de teclado, e "esc" vira um botão "Fechar".
  - **Toque.** Modos, ajustes, filtros, perguntas e o botão de busca têm pelo menos 44 px de altura. Os chips de artigo têm 36 px, para caber ao lado do rótulo.
  - O desktop não mudou. A grade de duas colunas das seções `.cols-4` passou a valer só a partir de 641 px.
- Pela linha de comando: `python -m rag.answer "..."` (resposta) e `python -m rag.retrieve "..."` (busca).
- Depois, a demonstração pública no site dg.codes, com o perfil `publico`. Antes, falta decidir onde o LLM roda: um Mac de 8 GB não serve isso a visitantes.

## Evals

O conjunto de perguntas com gabarito fica em `evals/perguntas.jsonl`. Cada pergunta tem: `pergunta`, `resposta_esperada`, `refs` (trechos esperados), `valores` (com grafias alternativas), `conclusao` (sim/não), `tipo`, `tema` (`tarifa`, `qualidade` ou `geral`) e `perfil`. São 54 perguntas, 19 delas de modalidade tarifária, e os relatórios trazem o resultado por tema.

**Tipos de pergunta**, 35 na primeira versão (meta: 60 a 100), só sobre a ANEEL no perfil público:

| Tipo | Exemplo |
|---|---|
| fato pontual | prazo de resposta da Ouvidoria |
| valor numérico ou tabela | limites de tensão adequada, precária e crítica do PRODIST |
| condição ou exceção | quando a distribuidora não pode suspender o fornecimento |
| combinação de artigos | uma resposta que depende de 2 ou mais artigos |
| sem resposta no corpus | a pergunta deve ser recusada |
| armadilha de vigência | um dispositivo alterado ou revogado |

**Métricas**, todas determinísticas (um modelo de 4B julgando outro não seria confiável, e um juiz pago fere o requisito de custo zero):

1. **Recuperação:** o trecho esperado está entre os k enviados ao modelo? Mais o MRR.
2. **Acerto:** os valores do gabarito (prazos, limites, com grafias alternativas) aparecem na resposta, a conclusão sim/não está certa e, nas perguntas sem resposta no corpus, houve recusa.
3. **Citação:** o modelo citou o trecho esperado com frase que confere? E qual % das frases citadas existe de fato no trecho?
4. **Operação:** tempo médio e p95 por pergunta e tokens. Custo: R$ 0.

Cada execução grava `evals/resultados/<data>-<config>.json` e um relatório `.md` com os erros comentados, para comparar configurações (modelo, raciocínio, top-k, reescrita, divisão do texto). Toda mudança no pipeline tem que passar pelos evals antes de entrar.

## Estrutura do repositório

```
corpus.toml                documentos, edição, vigência e perfil
temas.toml                 temas, fluxos de solicitação (passo a passo) e perguntas práticas
folhas/*.md                folhas de consulta rápida, uma linha por valor com o artigo
PRODUCT.md                 público, propósito e princípios de design da página
prontas.json               perguntas já respondidas, com citações conferidas (rag/prontas.py gera)
scripts/pdf_to_md.py       PDF → Markdown
rag/chunk.py               divisão do texto por estrutura
rag/index.py               índices BM25 e vetorial
rag/retrieve.py            busca híbrida
rag/embeddings.py          embeddings via Ollama, com cache
rag/llm.py                 cliente do Ollama (JSON por esquema)
rag/answer.py              geração com citações verificadas
rag/web.py                 servidor da página local
rag/folhas.py              lê as folhas e confere os números no texto da norma
rag/prontas.py             gera prontas.json
web/index.html             página de consulta
evals/perguntas.jsonl      gabarito
evals/run.py               executa e pontua (--so-busca: só recuperação)
evals/externo.py           pontua respostas de outro gerador (ex.: o Claude no chat)
data/pdf/                  local, fora do git
data/md/                   só o Markdown da ANEEL vai para o git
docs/ARQUITETURA.md
docs/OVERVIEW.md           visão geral com diagramas de fluxo
scripts/exportar_cloudflare.py  exporta o perfil publico para a demonstração
cloudflare/                Worker da demonstração: src/worker.js, wrangler.jsonc, public/
evals/nuvem.py             roda o gabarito contra o Worker
```
