# Product

## Register

product

## Users

Engenheiros, técnicos e eletricistas que trabalham com consumidores de energia: troca de modalidade tarifária, alteração de demanda contratada, opção de faturamento e reclamações de qualidade de energia (tensão, fator de potência, harmônicos). Usam a ferramenta tanto no escritório, em tela grande, montando um parecer ou respondendo a um cliente, quanto em campo, no celular, às vezes sob sol e com pressa, para conferir um prazo, um limite ou um enquadramento antes de agir.

O trabalho a ser feito: achar em segundos o número certo (prazo, limite, tolerância, faixa) e o dispositivo da norma que o sustenta, e saber o passo a passo de uma solicitação. Só a norma: nada de comparação de custo, porque o valor depende do perfil de consumo de cada cliente.

## Product Purpose

Folhas de consulta rápida das normas do setor elétrico (REN ANEEL 1.000/2021 e PRODIST Módulo 8), no espírito de uma coleção de cheatsheets: uma folha por assunto, seções em blocos densos (tabelas curtas, linhas do tempo de etapas, notas), em que cada linha cita o artigo e um verificador confere que o número escrito está no texto do artigo. Perguntas comuns já respondidas abrem na hora. A busca no texto e a pergunta ao LLM local são o plano B, para o que a folha não cobre.

Sucesso: a pessoa acha o valor e o artigo sem rolar texto corrido, confia no que leu porque vê a fonte ao lado, e sabe o próximo passo da solicitação.

## Brand Personality

Manual técnico preciso: sóbrio, exato, confiável. O número e o artigo vêm primeiro; a prosa só quando a regra precisa de uma condição. Voz direta, em português de obra e de escritório ao mesmo tempo, sem juridiquês e sem entusiasmo de marketing.

## Visual Direction

Referência escolhida pelo usuário em 05/12/2026: cheatsheets.zip (captura em `web/screencapture-cheatsheets-zip-2026-12-05-15_32_42.png`). Seguir de perto: tema escuro azul-marinho, topo em gradiente roxo com a barra por cima, título grande centralizado, a pergunta às normas só no topo, grade de 4 blocos coloridos por categoria (ícone, título, linha de apoio), títulos de categoria sublinhados por uma barra roxa e rodapé em colunas. Em 05/12/2026 o usuário pediu as cores da elétrica: fundo grafite, topo em azul elétrico com faixa de sinalização amarela e preta, amarelo de alta tensão como destaque e blocos nas cores dos condutores (no lugar do roxo da referência). Isso prevalece sobre o tema claro pensado antes; o que vale da marca dela é só o layout, nunca o nome, o logotipo ou os anúncios.

## Anti-references

- Site de governo ou da ANEEL: páginas longas de texto corrido, PDF na tela, menus burocráticos.
- Painel SaaS genérico: métricas grandes, gráficos decorativos, cara de dashboard de startup.
- Chatbot: tela de conversa vazia esperando a pergunta; a resposta escondida atrás do LLM.
- Visual corporativo de distribuidora, banners e propaganda.

## Design Principles

1. A fonte ao lado do número. Nenhum valor aparece sem o dispositivo que o sustenta, a um toque do texto integral.
2. Bater o olho, não ler. Densidade de tabela técnica: rótulo curto, valor, artigo. Frases só para condições.
3. A folha primeiro, o LLM por último. O que é conhecido e conferido já está na tela; perguntar é para o resto.
4. Dizer o que não se sabe. Edição desatualizada, prazo que a norma não fixa, número que não confere: marcado na hora, nunca escondido.
5. Serve no escritório e no poste. Mesmo conteúdo no desktop e no celular.

## Accessibility & Inclusion

WCAG 2.2 AA como piso; no tema escuro, texto claro com contraste alto sobre os blocos coloridos. Alvos de toque de pelo menos 44 px no celular. Navegação completa por teclado (busca com ⌘K/Ctrl+K e /, foco visível). Estados nunca só por cor (selo com texto: "desatualizada", "não confere"). Respeitar prefers-reduced-motion. Tabelas com cabeçalhos semânticos para leitores de tela.
