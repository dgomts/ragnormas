# Eval claude-eletricista — 2026-12-05T14:30:13

Modelo `claude-eletricista`, k = 6, reescrita: True, raciocínio: None, perfil `publico`, público `eletricista`. Custo: R$ 0 (local).

| Métrica | Valor |
|---|---|
| perguntas | 4 |
| acerto_% | 100.0 |
| recuperacao_% | 100.0 |
| mrr | 1.0 |
| citacao_certa_% | 100.0 |
| citacoes_verificadas_% | 100.0 |
| resposta_curta_% | 100.0 |
| pontos_medios | 3 |
| pontos_com_fonte_% | 100.0 |
| tempo_medio_s | 0.0 |
| tempo_p95_s | 0.0 |
| tokens_medios | 0 |

| Tipo | n | Acerto % | Recuperação % |
|---|---|---|---|
| coloquial | 1 | 100.0 | 100.0 |
| condicao | 1 | 100.0 | 100.0 |
| numero | 2 | 100.0 | 100.0 |

## Erros

## Respostas no formato de trabalho

**q24** Quais os limites de tensão adequada para ponto de conexão com tensão nominal de 220/127 V?  
Em 220/127 V, a tensão está boa (adequada) entre 202 e 231 V de fase para fase, e entre 117 e 133 V de fase para neutro [1].
- *valor*: Precária (aceitável por pouco tempo): 191 a 202 V ou 231 a 233 V; 110 a 117 V ou 133 a 135 V [1].
- *valor*: Crítica (ruim): abaixo de 191 V ou acima de 233 V; abaixo de 110 V ou acima de 135 V [1].
- *exige*: Numa medição, só se admite até 3% das leituras na faixa precária e 0,5% na crítica [4].
- *atenção*: Esses números são de uma versão antiga do PRODIST (a norma de qualidade da ANEEL): confira na versão atual [1].

**q32** Depois de uma reclamação sobre o nível de tensão, em quanto tempo a distribuidora deve comunicar o resultado da medição ao consumidor?  
A distribuidora tem até 15 dias depois da reclamação para ir ao local, medir e dar o resultado [5]. Se precisar medir por uma semana (168 horas), o laudo sai em até 30 dias [5].
- *passo*: Ao reclamar, diga os dias e horários em que o problema aparece e o que acontece [5].
- *exige*: O cliente pode acompanhar a instalação do medidor e tem que ser avisado com 48 horas de antecedência [5].
- *atenção*: Se o cliente pedir a medição de uma semana e a tensão estiver boa, ele paga por ela [5].

**q42** Uma indústria ligada em 13,8 kV pode escolher entre a tarifa verde e a azul?  
Sim. Ligada abaixo de 69 kV, a indústria escolhe entre a tarifa azul e a verde [1].
- *exige*: Na verde, a demanda (a potência reservada para a unidade) tem um preço só, o dia todo; o consumo tem preço de ponta e fora de ponta [2].
- *exige*: Na azul, tanto a demanda quanto o consumo têm preço de ponta e fora de ponta [3].
- *atenção*: Quem entra na azul tem um período de testes, mas só para a demanda da ponta [4].

**q48** Tenho um sítio com transformador de 75 kVA ligado em média tensão. Posso pagar tarifa de baixa tensão?  
Sim. Somando os transformadores até 112,5 kVA, dá para pedir a cobrança com tarifa de baixa tensão (grupo B), e 75 kVA está dentro [1].
- *passo*: Peça a opção à distribuidora; a cobrança muda até a segunda fatura depois do pedido [1].
- *atenção*: Tem placa solar compensando energia (SCEE)? Aí só pode se a geração for usada no próprio sítio, sem mandar crédito para outra unidade [1].
