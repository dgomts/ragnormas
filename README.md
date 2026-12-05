# rag-normas

**Prazo, limite e artigo da norma elétrica em segundos.**

Folhas de consulta rápida das normas do setor elétrico para engenheiro, técnico e eletricista, do escritório ao poste. Cada valor traz o artigo que o sustenta, e um verificador confere o número no texto da norma antes de ele aparecer na página. Para o que não está nas folhas, uma busca híbrida e um LLM local respondem citando a norma, e cada citação é conferida.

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

```mermaid
flowchart LR
    subgraph ingest["1 · Preparar as normas (uma vez por norma)"]
        direction TB
        pdf["PDF da norma<br/>data/pdf/ (fora do git)"]
        md["Markdown com marca de página<br/>data/md/"]
        chunks["Trechos por artigo ou item<br/>data/chunks/*.jsonl"]
        idx[("Índice<br/>BM25 (SQLite FTS5)<br/>+ vetores")]
        pdf -- "scripts/pdf_to_md.py" --> md
        md -- "rag.chunk" --> chunks
        chunks -- "rag.index" --> idx
    end

    subgraph curado["2 · Conteúdo escrito à mão"]
        direction TB
        folhas["folhas/*.md<br/>valores com o artigo"]
        temas["temas.toml<br/>passo a passo"]
        prontas["prontas.json<br/>respostas conferidas"]
    end

    subgraph servidor["3 · Servidor local (rag.web, 127.0.0.1:8765)"]
        direction TB
        verif{{"Verificador<br/>número está no artigo citado?"}}
        busca["Busca híbrida<br/>rag.retrieve"]
        llm["LLM local (Ollama)<br/>rag.answer"]
    end

    pagina["Página<br/>web/index.html"]

    idx --> verif
    idx --> busca
    folhas --> verif
    temas --> verif
    prontas --> pagina
    verif --> pagina
    busca --> llm
    busca --> pagina
    llm --> pagina
```

1. **Preparar as normas.** Cada norma vira trechos que respeitam a estrutura dela (um artigo, ou um grupo de itens), com o caminho da hierarquia e a página de origem. Os trechos vão para um índice léxico e um índice de vetores.
2. **Conteúdo escrito à mão.** Folhas, passo a passo e respostas prontas citam os trechos do índice pelo id (`ren1000:art-655-l`). Nada disso é gerado pelo LLM na hora.
3. **Servidor local.** Confere as folhas contra o índice, faz a busca e chama o LLM. Folhas e passo a passo são relidos a cada pedido.

### O que acontece numa consulta

```mermaid
flowchart TD
    inicio(["Usuário abre a página"]) --> escolha{"O que ele faz?"}

    escolha -- "abre uma folha" --> folha["Folha com tabelas<br/>cada valor tem o artigo"]
    folha -- "toca no artigo" --> leitor["Painel com o texto da norma<br/>número grifado"]

    escolha -- "⌘K" --> paleta["Busca nas folhas, seções,<br/>passo a passo e respostas prontas"]
    paleta -- "achou" --> folha
    paleta -- "não achou" --> pergunta

    escolha -- "abre uma resposta pronta" --> pronta["Resposta conferida<br/>abre na hora, sem LLM"]

    escolha -- "escreve uma pergunta" --> pergunta["Pergunta às normas"]
    pergunta --> modo{"Modo"}

    modo -- "Só busca" --> hibrida["Busca híbrida<br/>BM25 + vetores + referências explícitas<br/>fusão por RRF"]
    hibrida --> trechos["Trechos mais próximos<br/>com a posição em cada busca"]

    modo -- "Resposta do LLM" --> termos["LLM extrai termos da norma<br/>'cortar a luz' → 'suspensão do fornecimento'"]
    termos --> hibrida2["Busca híbrida com os termos"]
    hibrida2 --> gerar["LLM responde em JSON<br/>resposta + citações literais"]
    gerar --> confere{"Cada citação está<br/>no texto do trecho?"}
    confere -- "sim" --> resposta["Resposta com marcadores [n]<br/>e frase citada grifada"]
    confere -- "nenhuma confere" --> recusa["'Não encontrei a resposta<br/>nas normas indexadas.'"]

    resposta --> proceder["Como proceder<br/>passo a passo ligado aos artigos citados"]
    pronta --> proceder
```

Folhas e respostas prontas funcionam com o Ollama desligado. O modo **Só busca** carrega só o modelo de embeddings (cerca de 0,7 GB). O modo **Resposta do LLM** carrega o `qwen3:4b` (cerca de 3,5 GB) e leva de 30 a 70 segundos por resposta num Mac M2 de 8 GB.

Mais diagramas (como uma folha é conferida, como entra uma norma nova) em [docs/OVERVIEW.md](docs/OVERVIEW.md).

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

## Como acrescentar uma norma

1. Baixe o PDF de uma fonte oficial para `data/pdf/` e rode `scripts/pdf_to_md.py`.
2. Registre a norma em `corpus.toml` (id, edição, vigência, perfil, estrutura).
3. Rode `rag.chunk` e `rag.index`, e reinicie `rag.web`.
4. Se quiser uma folha, escreva `folhas/novo-tema.md` e rode `rag.folhas` até todas as linhas conferirem.

O formato das folhas e dos passo a passo está em [docs/ARQUITETURA.md](docs/ARQUITETURA.md#4-interface).

## Licença

Código sob a licença [MIT](LICENSE). Os textos das normas são atos públicos da ANEEL e do Congresso Nacional.
