# Overview: como o rag-normas funciona

O rag-normas é uma consulta às normas do setor elétrico que roda inteira na sua máquina, sem custo por uso. Ele junta duas coisas:

- **Folhas de consulta:** prazos, limites e enquadramentos em tabelas curtas, com o artigo ao lado de cada valor. Um verificador confere cada número no texto da norma antes de ele aparecer na página.
- **Pergunta às normas (plano B):** para o que não está nas folhas. Uma busca híbrida acha os trechos da norma e, se você quiser, um LLM local escreve a resposta citando os trechos. Toda citação é conferida contra o texto.

O público é quem trabalha com a norma: engenheiro, técnico e eletricista, no escritório ou em campo. Os detalhes de cada etapa estão em [ARQUITETURA.md](ARQUITETURA.md).

## Visão geral

![Visão geral do rag-normas](img/overview.png)

A mesma visão em Mermaid, para editar no texto:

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

    subgraph nuvem["4 · Demonstração na Cloudflare (plano grátis)"]
        direction TB
        gh["GitHub<br/>dados exportados"]
        worker["Worker<br/>página, /api e limite diário"]
        d1[("D1<br/>trechos + FTS5")]
        ai["Workers AI<br/>llama-3.3-70b + embeddinggemma"]
        gh -- "Workers Builds" --> worker
        worker --> d1
        worker --> ai
    end

    idx --> verif
    idx --> busca
    folhas --> verif
    temas --> verif
    prontas --> pagina
    verif --> pagina
    busca --> llm
    busca --> pagina
    llm --> pagina
    idx -- "exportar_cloudflare.py + git push" --> gh
```

- **1 · Preparar as normas:** cada norma vira trechos que respeitam a estrutura dela (um artigo, ou um grupo de itens), com o caminho da hierarquia e a página de origem. Os trechos vão para um índice léxico (BM25) e um índice de vetores (`embeddinggemma` no Ollama).
- **2 · Conteúdo escrito à mão:** as folhas, os passo a passo e as respostas prontas citam trechos do índice pelo id (`ren1000:art-655-l`). Nada aqui é gerado pelo LLM na hora.
- **3 · Servidor:** relê as folhas, o `temas.toml` e o `prontas.json` a cada pedido. Editar uma folha não exige reiniciar nada.
- **4 · Demonstração na Cloudflare:** `scripts/exportar_cloudflare.py` gera, só do perfil `publico`, as folhas em JSON, os vetores e os prompts de `rag.answer`. Cada `git push` publica o Worker pelo Workers Builds. O Worker faz a mesma busca (FTS5 no D1, vetores num arquivo estático) e chama o `llama-3.3-70b` do Workers AI, com a mesma conferência das citações. Limite: 5 perguntas ao LLM por pessoa por dia e um teto de 9.000 neurons, abaixo da cota grátis.

## O que acontece quando alguém consulta

![O que acontece numa consulta](img/consulta.png)

A mesma visão em Mermaid:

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

- As **folhas** e as **respostas prontas** não dependem do LLM: abrem na hora e funcionam com o Ollama desligado.
- O modo **Só busca** usa só o modelo de embeddings (cerca de 0,7 GB). O modo **Resposta do LLM** carrega o `qwen3:4b` (cerca de 3,5 GB) e leva de 30 a 70 segundos por resposta num M2 de 8 GB. Na demonstração da Cloudflare, o `llama-3.3-70b` responde em 7 a 25 segundos.
- O **como proceder** é escolhido sem LLM: cada passo a passo declara os artigos que o tornam pertinente (`gatilhos`), e vence o que tiver mais artigos entre os trechos citados.

## Como uma folha é conferida

```mermaid
flowchart LR
    linha["Linha da folha<br/>'validade dos créditos | 60 meses | art-655-l'"]
    linha --> nums["Extrai os números<br/>60"]
    linha --> refs["Resolve as referências<br/>ren1000:art-655-l → trechos do índice"]
    nums --> cmp{"Todo número aparece<br/>no texto citado?"}
    refs --> cmp
    cmp -- "sim" --> ok["Linha confere ✓"]
    cmp -- "não" --> erro["Linha marcada na página<br/>e rag.folhas sai com erro"]
```

Números de artigo, parágrafo e inciso são ignorados na comparação. Rode `.venv/bin/python -m rag.folhas` depois de editar qualquer folha; o comando lista as linhas que não conferem.

## Como entra uma norma nova

```mermaid
flowchart TD
    a["1. Baixar o PDF de fonte oficial<br/>para data/pdf/"] --> b["2. Converter<br/>scripts/pdf_to_md.py"]
    b --> c["3. Registrar em corpus.toml<br/>id, edição, vigência, perfil, estrutura"]
    c --> d["4. Dividir e indexar<br/>rag.chunk e rag.index"]
    d --> e["5. Reiniciar rag.web<br/>o índice é carregado na partida"]
    e --> f["6. Opcional: escrever a folha<br/>folhas/novo-tema.md"]
    f --> g["7. Conferir<br/>rag.folhas"]
    g -- "alguma linha não confere" --> f
    g -- "tudo confere" --> h["Pronto: a folha aparece na página,<br/>no ⌘K e no rodapé"]
```

```sh
.venv/bin/python scripts/pdf_to_md.py         # PDF → Markdown (converte todos os PDFs de data/pdf/)
.venv/bin/python -m rag.chunk                 # Markdown → trechos
.venv/bin/python -m rag.index                 # trechos → índices (perfil publico e local)
.venv/bin/python -m rag.folhas                # confere as folhas
.venv/bin/python -m rag.web                   # página em http://127.0.0.1:8765
```

A página não cita norma nenhuma no topo: os números da coleção (folhas, valores conferidos, passo a passo, respostas prontas) são contados na hora, então crescem sozinhos.

## O que vai para o git

| Vai | Não vai |
|---|---|
| código (`rag/`, `scripts/`, `web/`) | PDFs (`data/pdf/`) |
| folhas, `temas.toml`, `prontas.json`, `corpus.toml` | Markdown e trechos das NBRs da ABNT (direitos autorais) |
| Markdown de textos públicos (ANEEL, leis) | índices e cache de embeddings (`data/index/`, `.cache/`) |
| evals e documentação | `.env` |
| dados da demonstração (`cloudflare/public/dados/`, só do perfil `publico`) | `cloudflare/seed.sql` (gerado; carrega o D1) |

O perfil `publico` indexa só textos públicos e é o que pode ir para uma demonstração. O perfil `local` inclui as NBRs e fica só na máquina.

## Requisitos

- Python com o ambiente em `.venv/`
- [Ollama](https://ollama.com) com `embeddinggemma:300m` (busca) e, para o modo de resposta, `qwen3:4b`
- Nenhuma API paga: tudo roda local
