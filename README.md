# rag-normas

**Prazo, limite e artigo da norma elétrica em segundos.**

Folhas de consulta rápida das normas do setor elétrico para engenheiro, técnico e eletricista, do escritório ao poste. Cada valor traz o artigo que o sustenta, e um verificador confere o número no texto da norma antes de ele aparecer na página. Para o que não está nas folhas, uma busca híbrida e um LLM local respondem citando a norma, e cada citação é conferida.

Por baixo, é um **RAG** (retrieval-augmented generation): a pergunta busca os trechos da norma num índice híbrido, e o LLM só responde a partir desses trechos, citando a frase exata. Um conjunto de **evals** com gabarito mede cada mudança antes de ela entrar.

Tudo roda na sua máquina, com [Ollama](https://ollama.com). Nenhuma API paga, custo por consulta R$ 0.

> Ferramenta de estudo. Não substitui a leitura da norma oficial nem orientação jurídica.

## O que tem hoje

| Folha | O que traz |
|---|---|
| Modalidade tarifária | modalidades, quem pode o quê, prazos, faturamento do grupo A |
| Qualidade de energia | faixas de tensão, DRP e DRC com compensação, harmônicos, desequilíbrio, flutuação, fator de potência, prazos da reclamação |
| Micro e minigeração (energia solar) | enquadramento, conexão, créditos, GD I, II e III, garantia de fiel cumprimento |
| Ligação nova e vistoria | prazos de orçamento, obras, vistoria e reprovação |
| Suspensão e religação | aviso, horário do corte, prazos e cobrança da religação |
| Ressarcimento de danos elétricos | prazos, verificação, resposta e quando a distribuidora pode negar |

Cada folha termina com um passo a passo do pedido (quem age, em que prazo, com qual artigo). Há também respostas prontas, já conferidas, que abrem sem LLM.

## Overview

![Visão geral do rag-normas: preparação das normas, servidor local, Ollama, índice e a demonstração na Cloudflare](docs/img/overview.png)

1. **Preparar as normas.** Cada norma vira trechos que respeitam a estrutura dela (um artigo, ou um grupo de itens), com o caminho da hierarquia e a página de origem. Os trechos vão para um índice léxico e um índice de vetores.
2. **Conteúdo escrito à mão.** Folhas, passo a passo e respostas prontas citam os trechos do índice pelo id (`ren1000:art-655-l`). Nada disso é gerado pelo LLM na hora.
3. **Servidor local.** Confere as folhas contra o índice, faz a busca e chama o LLM. Folhas e passo a passo são relidos a cada pedido.
4. **Demonstração na Cloudflare.** O mesmo índice público, exportado para um Worker grátis que publica a cada `git push`. Detalhes em [Versão de demonstração na Cloudflare](#versão-de-demonstração-na-cloudflare).

### O que acontece numa consulta

![O que acontece numa consulta: folhas e respostas prontas sem LLM; pergunta com busca híbrida e LLM local com citação conferida](docs/img/consulta.png)

Folhas e respostas prontas funcionam com o Ollama desligado. O modo **Só busca** carrega só o modelo de embeddings (cerca de 0,7 GB). O modo **Resposta do LLM** carrega o `qwen3:4b` (cerca de 3,5 GB) e leva de 30 a 70 segundos por resposta num Mac M2 de 8 GB. Na demonstração da Cloudflare, o `llama-3.3-70b` leva de 7 a 25 segundos.

Mais diagramas (como uma folha é conferida, como entra uma norma nova) em [docs/OVERVIEW.md](docs/OVERVIEW.md). As imagens são geradas a partir de [docs/diagramas/](docs/diagramas/).

## Arquitetura

| Etapa | Módulo | Como funciona |
|---|---|---|
| Conversão | `scripts/pdf_to_md.py` | PDF para Markdown com `<!-- pagina: N -->`, para citar a página; remove cabeçalhos repetidos e corrige símbolos de fórmulas |
| Divisão | `rag/chunk.py` | pela estrutura da norma, não por tokens: um trecho por artigo na REN e na lei, grupos de itens no PRODIST; artigo revogado vira "Revogado" com a nota |
| Índice | `rag/index.py` | BM25 em SQLite FTS5 (sem acento, por prefixo) e vetores do `embeddinggemma:300m`, com cache por hash do texto |
| Busca | `rag/retrieve.py` | léxica, vetorial e referências explícitas ("art. 421"), fundidas por Reciprocal Rank Fusion com k = 10 |
| Resposta | `rag/answer.py`, `rag/llm.py` | o LLM traduz a pergunta para termos da norma, responde em JSON por esquema e cada frase citada é conferida no trecho (similaridade ≥ 0,9); sem citação válida, recusa |
| Folhas | `rag/folhas.py` | lê `folhas/*.md` e confere que todo número de cada linha está no texto dos artigos citados |
| Página | `rag/web.py`, `web/index.html` | servidor da biblioteca padrão em 127.0.0.1 e uma página sem build, com busca ⌘K |
| Evals | `evals/run.py` | 54 perguntas com gabarito; mede recuperação (MRR), acerto de valores, citação e tempo, sem juiz LLM |

Decisões, números dos evals e limites conhecidos em [docs/ARQUITETURA.md](docs/ARQUITETURA.md).

## RAG com citação conferida

1. **Recuperação.** Os trechos seguem a estrutura da norma (um artigo, um grupo de itens), não um corte por tokens. A busca junta três sinais: BM25 no SQLite FTS5, vetores do `embeddinggemma:300m` e as referências explícitas da pergunta ("art. 421"), fundidos por Reciprocal Rank Fusion.
2. **Reescrita da pergunta.** Antes da busca, o LLM traduz a linguagem do dia a dia para o vocabulário da norma ("cortar a luz no fim de semana" vira "suspensão do fornecimento… sábados, domingos").
3. **Geração com esquema.** O LLM responde em JSON por esquema: resposta curta, pontos e as frases da norma que sustentam cada ponto.
4. **Conferência.** Cada frase citada é procurada no trecho (similaridade ≥ 0,9). O que não confere aparece marcado. Sem nenhuma citação válida, o sistema recusa em vez de inventar.

## Evals

São 54 perguntas com gabarito em `evals/perguntas.jsonl`, com fato pontual, valor de tabela, condição ou exceção, combinação de artigos, pergunta sem resposta (que deve ser recusada) e armadilha de vigência. A pontuação é toda determinística, sem LLM como juiz: recuperação (recall@k e MRR), acerto dos valores e da conclusão, recusa quando devida, citação do trecho certo, % de frases citadas que existem no texto, e tempo.

| Medição | Resultado |
|---|---|
| Busca, 51 perguntas, sem reescrita | recall@6 92,2% · MRR 0,857 |
| Busca, 51 perguntas, com os termos da norma (escritos em arquivo, simulando a reescrita) | recall@6 100% · MRR 0,943 |
| Resposta na nuvem (`llama-3.3-70b`), amostra de 30 perguntas, 1ª rodada | acerto 70% · recuperação 92,6% · 100% das citações conferidas · 7,1 s em média (p95 14,7 s) |
| As 9 que erraram, depois de ajustar esquema e recusa | 7 passaram a acertar |

Os evals também decidiram o desenho: o peso de fusão (RRF k = 10 subiu o MRR de 0,81 para 0,83), a reescrita da pergunta e as duas regras extras do Llama na nuvem. Cada rodada grava um JSON e um relatório com os erros comentados em `evals/resultados/`. Para rodar: `.venv/bin/python -m evals.run` (local, com LLM), `.venv/bin/python -m evals.run --so-busca` (só a busca) e `.venv/bin/python -m evals.nuvem` (nuvem).

## Normas no índice

| Documento | Fonte | Situação |
|---|---|---|
| REN ANEEL nº 1.000/2021, texto compilado | ANEEL, texto público | vigente |
| PRODIST Módulo 8, revisão 12 | ANEEL, público | desatualizado; a revisão vigente ainda vai entrar |
| Lei nº 14.300/2022 (marco legal da micro e minigeração) | Câmara dos Deputados, norma atualizada | vigente |

O Markdown dessas normas está em `data/md/`. Os PDFs ficam fora do git. As NBRs da ABNT têm direitos autorais: só entram no perfil `local`, na máquina de quem tem a norma, e nunca no repositório.

## Como rodar

Requisitos: Python 3.11 e [Ollama](https://ollama.com).

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
ollama pull embeddinggemma:300m          # busca
ollama pull qwen3:4b                     # opcional: modo de resposta do LLM

.venv/bin/python -m rag.chunk            # Markdown → trechos
.venv/bin/python -m rag.index --perfil publico
.venv/bin/python -m rag.folhas           # confere as folhas no texto da norma
.venv/bin/python -m rag.web              # http://127.0.0.1:8765
```

Pela linha de comando: `python -m rag.retrieve "pergunta"` (busca) e `python -m rag.answer "pergunta"` (resposta).

## Versão de demonstração na Cloudflare

A pasta [`cloudflare/`](cloudflare/) publica o perfil `publico` num Worker grátis, para quem quiser testar sem instalar nada:

- a mesma página, folhas, passo a passo e respostas prontas (arquivos estáticos);
- busca por palavras no D1 (o mesmo FTS5 e os mesmos pesos) e por sentido com os vetores do índice local (o `embeddinggemma-300m` do Workers AI gera os mesmos vetores do Ollama);
- resposta do `llama-3.3-70b` no Workers AI, com a mesma conferência das citações;
- limite de 5 perguntas ao LLM por pessoa por dia e um teto de neurons abaixo da cota grátis. A busca não tem limite.

Cada `git push` na `main` publica pelo Workers Builds. Depois de editar folhas, prontas ou a página, rode `.venv/bin/python scripts/exportar_cloudflare.py` antes do commit. Quando entrar uma norma nova, carregue também os trechos no D1: `cd cloudflare && npx wrangler d1 execute rag-normas --remote --file seed.sql`. Para medir a versão na nuvem: `.venv/bin/python -m evals.nuvem --modelo llama-3.3-70b --url <endereço>`.

## Como acrescentar uma norma

1. Baixe o PDF de uma fonte oficial para `data/pdf/` e rode `scripts/pdf_to_md.py`.
2. Registre a norma em `corpus.toml` (id, edição, vigência, perfil, estrutura).
3. Rode `rag.chunk` e `rag.index`, e reinicie `rag.web`.
4. Se quiser uma folha, escreva `folhas/novo-tema.md` e rode `rag.folhas` até todas as linhas conferirem.

O formato das folhas e dos passo a passo está em [docs/ARQUITETURA.md](docs/ARQUITETURA.md#4-interface).

## Licença

Código sob a licença [MIT](LICENSE). Os textos das normas são atos públicos da ANEEL e do Congresso Nacional.
