# Eval claude-trabalho-tecnico — 2026-12-05T14:30:13

Modelo `claude-trabalho-tecnico`, k = 6, reescrita: True, raciocínio: None, perfil `publico`, público `tecnico`. Custo: R$ 0 (local).

| Métrica | Valor |
|---|---|
| perguntas | 24 |
| acerto_% | 100.0 |
| recuperacao_% | 100.0 |
| mrr | 1.0 |
| citacao_certa_% | 100.0 |
| citacoes_verificadas_% | 100.0 |
| resposta_curta_% | 100.0 |
| pontos_medios | 3.5 |
| pontos_com_fonte_% | 100.0 |
| tempo_medio_s | 0.0 |
| tempo_p95_s | 0.0 |
| tokens_medios | 0 |

| Tipo | n | Acerto % | Recuperação % |
|---|---|---|---|
| coloquial | 2 | 100.0 | 100.0 |
| condicao | 7 | 100.0 | 100.0 |
| numero | 15 | 100.0 | 100.0 |

## Erros

## Respostas no formato de trabalho

**q24** Quais os limites de tensão adequada para ponto de conexão com tensão nominal de 220/127 V?  
Em 220/127 V, a tensão de leitura é adequada entre 202 V e 231 V (fase-fase) e entre 117 V e 133 V (fase-neutro) [1].
- *valor*: Precária: 191 a 202 V ou 231 a 233 V; 110 a 117 V ou 133 a 135 V [1].
- *valor*: Crítica: abaixo de 191 V ou acima de 233 V; abaixo de 110 V ou acima de 135 V [1].
- *exige*: O consumidor tem direito a tensão adequada; na medição se admite até 3% das leituras na faixa precária e até 0,5% na crítica [4].
- *atenção*: As faixas vêm do PRODIST Módulo 8 revisão 12, edição desatualizada: confira na revisão vigente antes de usar em laudo [1].

**q26** Qual o limite do indicador DRP?  
O limite do indicador DRP é de 3% [1].
- *valor*: DRP até 3% e DRC até 0,5% [1].
- *exige*: DRP é o número de leituras na faixa precária dividido por 1008, em %, considerando a pior fase [2].
- *exige*: Passou do limite, a distribuidora compensa o consumidor, e a compensação continua enquanto o indicador estiver acima [1].
- *atenção*: Valor do PRODIST Módulo 8 revisão 12, edição desatualizada: confira na revisão vigente [1].

**q28** Qual a faixa de fator de potência exigida para unidade consumidora com tensão inferior a 230 kV?  
Abaixo de 230 kV, o fator de potência no ponto de conexão deve ficar entre 0,92 e 1,00 indutivo ou entre 1,00 e 0,92 capacitivo [1].
- *exige*: A medição do fator de potência é permanente e obrigatória para unidades atendidas em média e alta tensão (SDMT e SDAT) [1].
- *exige*: O resultado das medições fica arquivado na distribuidora por pelo menos 5 anos [1].
- *atenção*: Item do PRODIST Módulo 8 revisão 12, edição desatualizada: confira na revisão vigente [1].

**q30** Qual o limite de DTT95% para tensão nominal até 1 kV?  
Para tensão nominal até 1 kV, o limite de DTT95% é de 10,0% [1].
- *valor*: DTT95%: 10,0% até 1 kV; 8,0% entre 1 kV e 69 kV; 5,0% de 69 kV a 230 kV [1].
- *atenção*: Com TPs em V ou delta aberto, o limite de DTT395% cai para 50% do valor da tabela [1].
- *exige*: Os limites são o máximo valor desejável no sistema de distribuição [1].
- *atenção*: Tabela do PRODIST Módulo 8 revisão 12, edição desatualizada: confira na revisão vigente [1].

**q32** Depois de uma reclamação sobre o nível de tensão, em quanto tempo a distribuidora deve comunicar o resultado da medição ao consumidor?  
A distribuidora tem até 15 dias da reclamação para a inspeção, a medição instantânea e a comunicação do resultado [5]. Se for preciso medir por 168 horas, o laudo sai em até 30 dias [5].
- *passo*: Na reclamação, informe os dias e horários prováveis do problema e descreva o que foi verificado [5].
- *valor*: 15 dias para inspeção e resultado; 30 dias para a medição de 168 horas e o laudo [5].
- *exige*: O consumidor pode acompanhar a instalação do medidor e deve ser avisado com pelo menos 48 horas de antecedência [5].
- *atenção*: Sem medição permanente, se a reclamação for improcedente, o consumidor tem 5 dias para pedir a medição de 168 horas, que é cobrada se a tensão estiver adequada [5].
- *exige*: Confirmada a tensão inadequada, a distribuidora corrige e compensa o consumidor até a regularização [5].

**q36** Com quantos dias de antecedência um consumidor do subgrupo A4 deve pedir a redução da demanda contratada?  
O consumidor A4 deve formalizar o pedido de redução da demanda contratada com pelo menos 90 dias de antecedência [1].
- *valor*: 90 dias para AS ou A4; 180 dias para os demais usuários [1].
- *atenção*: Só é permitida uma redução de demanda a cada 12 meses [1].
- *atenção*: A redução nos primeiros 5 anos após investimentos da distribuidora pode gerar ressarcimento, cobrado na fatura seguinte com memória de cálculo [4].
- *exige*: O prazo de antecedência não se aplica quando a redução decorre de medidas de eficiência energética dos arts. 134 a 137 [1].

**q37** Qual a antecedência mínima para um consumidor ligado em 69 kV pedir redução da demanda contratada?  
Fora dos subgrupos AS e A4, o pedido de redução da demanda contratada exige pelo menos 180 dias de antecedência [1].
- *valor*: 90 dias só para AS ou A4; 180 dias para os demais [1].
- *atenção*: Confirme o subgrupo da unidade em 69 kV: os trechos recuperados não trazem a faixa de tensão de cada subgrupo, só que o prazo menor vale para AS e A4 [1].
- *atenção*: Só é permitida uma redução a cada 12 meses [1].

**q38** Posso reduzir a demanda contratada duas vezes no mesmo ano?  
Não. É vedada mais de uma redução de demanda em um período de 12 meses [1].
- *valor*: Antecedência do pedido: 90 dias para AS ou A4 e 180 dias para os demais [1].
- *atenção*: A regra não se aplica à redução decorrente de medidas de eficiência energética dos arts. 134 a 137 [1].
- *exige*: Ao final do período de testes, o consumidor pode reduzir até 50% da demanda adicional ou inicial contratada [2].
- *atenção*: A demanda contratada não pode ficar abaixo de 30 kW em pelo menos um posto tarifário (500 kW para consumidor especial) [6].

**q39** A partir de quantos por cento acima da demanda contratada o consumidor paga ultrapassagem?  
A ultrapassagem é cobrada quando a demanda medida excede em mais de 5% a demanda contratada de consumo [2].
- *valor*: Tolerância de 5% para demanda de consumo; 1% para demanda de injeção, armazenador autônomo, importador e exportador; 10% para outra distribuidora [2].
- *exige*: A cobrança é calculada por posto tarifário (ponta e fora de ponta) nas modalidades horárias [2].
- *atenção*: No período de testes a tolerância é outra: mais de 35% da demanda inicial no início do fornecimento [3].
- *atenção*: Se a ultrapassagem puder causar distúrbios ou danos, a distribuidora pode exigir sistema que a impeça, como o SEP [1].

**q40** Qual o fator de potência de referência usado na cobrança de reativo excedente?  
O fator de potência de referência é 0,92, indutivo ou capacitivo, para unidade consumidora do grupo A [2].
- *valor*: Das 23h30 às 6h30, num período de 6 horas definido pela distribuidora, conta só o fator de potência abaixo de 0,92 capacitivo [1].
- *valor*: No restante do dia, conta só o fator de potência abaixo de 0,92 indutivo [4].
- *exige*: A apuração é feita a cada intervalo de uma hora [1].
- *atenção*: O grupo B não tem fator de potência de referência e não pode ser cobrado por reativo excedente [3].
- *exige*: A distribuidora deve informar o período de 6 horas com pelo menos um ciclo completo de faturamento de antecedência [4].

**q41** Uma unidade consumidora conectada em 138 kV pode escolher a modalidade horária verde?  
Não. Com tensão de conexão maior ou igual a 69 kV, a unidade é enquadrada na horária azul [1].
- *exige*: A escolha entre azul e verde só existe para tensão de conexão menor que 69 kV [1].
- *atenção*: No enquadramento na azul, o período de testes vale só para o montante contratado na ponta [6].

**q42** Uma indústria ligada em 13,8 kV pode escolher entre a tarifa verde e a azul?  
Sim. Com tensão de conexão menor que 69 kV, o consumidor escolhe entre a horária azul e a verde [1].
- *exige*: Verde: uma tarifa de demanda sem segmentação horária e consumo com tarifas de ponta e fora de ponta [2].
- *exige*: Azul: demanda e consumo com tarifas separadas para ponta e fora de ponta [3].
- *atenção*: Ao entrar na azul, há período de testes apenas para o montante contratado na ponta [4].

**q43** Um cliente residencial baixa renda pode aderir à tarifa branca?  
Não. A tarifa branca é vedada às unidades das subclasses baixa renda e desconto social da classe residencial [1].
- *exige*: No grupo B, a convencional é automática para todos; a branca depende de opção do consumidor [1].
- *atenção*: A branca também é vedada à iluminação pública e às unidades faturadas por pré-pagamento [1].
- *exige*: A classificação como baixa renda é feita de forma automática pela distribuidora quando os critérios são atendidos [3].

**q44** Em quanto tempo a distribuidora deve atender o pedido de tarifa branca de uma unidade consumidora já ligada?  
A distribuidora deve atender o pedido de tarifa branca em até 30 dias para unidade consumidora já atendida [1].
- *exige*: O pedido deve ser formalizado por meio que possa ser comprovado [1].
- *exige*: Unidade do grupo A com opção de faturamento pelo grupo B adere à branca por aditivo contratual [1].
- *exige*: A distribuidora deve orientar sobre os impactos da branca e alertar quando o consumo medido for menor que o custo de disponibilidade [4].
- *atenção*: Em nova conexão, valem os prazos e procedimentos de conexão do Capítulo II [1].

**q45** Mudei para a tarifa branca e me arrependi. Depois de voltar para a convencional, quanto tempo preciso esperar para aderir de novo?  
Depois de voltar para a convencional, a nova adesão à tarifa branca só pode ocorrer após 180 dias, ou antes se a distribuidora aceitar [1].
- *valor*: O retorno à convencional pode ser pedido a qualquer tempo e deve ser feito em até 30 dias [1].
- *valor*: Espera para aderir de novo: 180 dias, ou prazo menor a critério da distribuidora [1].
- *exige*: O novo pedido de adesão deve ser formalizado por meio que possa ser comprovado [2].

**q46** Em que condições o consumidor pode pedir a troca de modalidade tarifária?  
O consumidor pode pedir a troca se não houve alteração nos últimos 12 ciclos de faturamento, ou em até 3 ciclos completos após a revisão tarifária da distribuidora [1]. A adesão à tarifa branca segue regras próprias [1].
- *valor*: 12 últimos ciclos sem alteração, ou até 3 ciclos completos após a revisão tarifária [1].
- *exige*: A distribuidora também altera a modalidade quando muda a demanda contratada, a tensão de conexão ou a opção de faturamento, se isso implicar novo enquadramento [1].
- *exige*: A distribuidora deve informar as modalidades disponíveis sempre que solicitado, e o consumidor formaliza a opção [4].
- *atenção*: Quem sai da branca pode voltar à convencional a qualquer tempo, mas só readere à branca após 180 dias [3].

**q47** Até que potência de transformação uma unidade do grupo A pode optar pelo faturamento com tarifa do grupo B?  
A opção pelo faturamento com tarifa do grupo B vale quando a soma das potências nominais dos transformadores é de até 112,5 kVA [1].
- *valor*: Até 112,5 kVA em geral; até 1.125 kVA para cooperativa de eletrificação rural [1].
- *exige*: Também podem optar, sem limite de potência, hotel ou pousada em área de veraneio ou turismo e instalações esportivas ou de exposição agropecuária com refletores de pelo menos 2/3 da carga [1].
- *valor*: A mudança é aplicada até o segundo ciclo de faturamento após a formalização da opção [1].
- *atenção*: Com micro ou minigeração no SCEE, só pode optar com até 112,5 kVA e sem alocar ou receber excedentes de outra unidade [1].

**q48** Tenho um sítio com transformador de 75 kVA ligado em média tensão. Posso pagar tarifa de baixa tensão?  
Sim. Uma unidade do grupo A pode optar pelo faturamento com tarifa do grupo B quando a soma dos transformadores é de até 112,5 kVA, e 75 kVA está dentro desse limite [1].
- *passo*: Formalize a opção de faturamento junto à distribuidora; a tarifa do grupo B passa a valer até o segundo ciclo de faturamento seguinte [1].
- *exige*: O retorno ao faturamento do grupo A segue o mesmo prazo de até dois ciclos [1].
- *atenção*: Se houver micro ou minigeração participando do SCEE, a unidade também não pode alocar nem receber excedentes de outra unidade [1].

**q49** Qual a demanda mínima que um consumidor do grupo A precisa contratar?  
O consumidor do grupo A deve contratar pelo menos 30 kW em pelo menos um dos postos tarifários [1].
- *valor*: Mínimo de 500 kW para consumidor especial e de 30 kW para os demais do grupo A [1].
- *atenção*: A contratação de demanda não se aplica à unidade do grupo A que opta por tarifa do grupo B [1].
- *atenção*: Unidade rural ou sazonal do grupo A paga demandas complementares se não registrar, a cada 12 ciclos, ao menos três demandas faturadas iguais ou maiores que as contratadas [6].

**q50** Quantos postos tarifários tem a tarifa branca?  
A tarifa branca tem três postos tarifários: ponta, intermediário e fora de ponta [1].
- *exige*: Os horários de cada posto são os homologados pela ANEEL na revisão tarifária periódica da distribuidora [5].
- *atenção*: A distribuidora pode ter mais de um posto de ponta, intermediário e fora de ponta na área de atuação, com aprovação prévia da ANEEL [2].
- *atenção*: Posto de ponta dinâmico exige acordo com o consumidor, aprovação da ANEEL e ponta de 3 horas consecutivas em 5 dias da semana [4].

**q51** Em que horário a distribuidora apura o reativo capacitivo excedente?  
O reativo capacitivo é apurado num período de 6 horas consecutivas, definido pela distribuidora entre as 23h30 e as 6h30 [1].
- *valor*: Nesse período, contam só os fatores de potência abaixo de 0,92 capacitivo, a cada intervalo de uma hora [1].
- *valor*: No restante do dia, contam só os fatores de potência abaixo de 0,92 indutivo [2].
- *exige*: A distribuidora deve informar o período de 6 horas com antecedência de pelo menos um ciclo completo de faturamento [2].
- *atenção*: O grupo B não paga reativo excedente [3].

**q52** Se a minha demanda contratada mudar, a distribuidora pode mudar minha modalidade tarifária?  
Sim. A distribuidora deve alterar a modalidade tarifária quando a mudança na demanda contratada implicar novo enquadramento [1].
- *exige*: O mesmo vale para alteração na tensão de conexão ou na opção de faturamento [1].
- *atenção*: Acréscimo de demanda maior que 5% da contratada abre período de testes [4].
- *exige*: A distribuidora deve informar as modalidades disponíveis, e a opção é formalizada pelo consumidor [2].

**q53** A distribuidora é obrigada a avisar o consumidor sobre os riscos da tarifa branca?  
Sim. A distribuidora deve orientar o consumidor sobre os possíveis impactos da tarifa branca e alertar quando o consumo medido for menor que o custo de disponibilidade [1].
- *exige*: Ela também deve informar as modalidades disponíveis na conexão, na mudança de grupo ou sempre que solicitado [1].
- *exige*: Na tarifa branca, o custo de disponibilidade é calculado com a tarifa da modalidade convencional [4].
- *valor*: Arrependido, o consumidor volta à convencional em até 30 dias, mas só readere à branca após 180 dias [2].

**q54** Qual o percentual de perdas acrescentado quando a medição de uma unidade em 13,8 kV fica no secundário do transformador?  
Para conexão em 13,8 kV, abaixo de 69 kV, o acréscimo de perdas é de 2,5% sobre os valores medidos [1].
- *valor*: 2,5% abaixo de 69 kV; 1% a partir de 69 kV [1].
- *exige*: A compensação vale para medição no secundário de transformador de responsabilidade do consumidor, no grupo A [1].
- *exige*: O acréscimo incide sobre energia e demanda ativas e reativas excedentes [1].
