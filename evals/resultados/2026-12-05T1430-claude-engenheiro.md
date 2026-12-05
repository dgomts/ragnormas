# Eval claude-engenheiro — 2026-12-05T14:30:13

Modelo `claude-engenheiro`, k = 6, reescrita: True, raciocínio: None, perfil `publico`, público `engenheiro`. Custo: R$ 0 (local).

| Métrica | Valor |
|---|---|
| perguntas | 4 |
| acerto_% | 100.0 |
| recuperacao_% | 100.0 |
| mrr | 1.0 |
| citacao_certa_% | 100.0 |
| citacoes_verificadas_% | 100.0 |
| resposta_curta_% | 100.0 |
| pontos_medios | 3.8 |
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
Para 220/127 V, a faixa adequada é 202 V ≤ TL ≤ 231 V entre fases e 117 V ≤ TL ≤ 133 V entre fase e neutro (Anexo I, Tabela 4) [1].
- *valor*: Precária: 191 ≤ TL < 202 ou 231 < TL ≤ 233 V; 110 ≤ TL < 117 ou 133 < TL ≤ 135 V [1].
- *valor*: Crítica: TL < 191 ou TL > 233 V; TL < 110 ou TL > 135 V [1].
- *exige*: Tolerância na medição: até 3% das leituras na faixa precária e até 0,5% na crítica (Art. 437, § 2º) [4].
- *atenção*: Tabela do PRODIST Módulo 8 rev. 12, edição desatualizada: valide na revisão vigente antes de emitir laudo [1].

**q32** Depois de uma reclamação sobre o nível de tensão, em quanto tempo a distribuidora deve comunicar o resultado da medição ao consumidor?  
Pelo Art. 438, § 1º, I, a distribuidora tem até 15 dias da reclamação para inspecionar, medir e comunicar o resultado [5]. A medição de 168 horas, quando cabível, tem laudo em até 30 dias (§ 1º, II) [5].
- *valor*: 15 dias: inspeção técnica, medição instantânea do valor eficaz de duas leituras e comunicação ou providências [5].
- *valor*: 30 dias: medição de 168 horas e laudo técnico, se não houver medição permanente e o problema persistir [5].
- *exige*: Aviso ao consumidor com pelo menos 48 horas de antecedência da instalação do medidor (§ 3º) [5].
- *atenção*: A medição de 168 horas a pedido do consumidor é cobrada se não houver leituras nas faixas precária ou crítica (§ 2º, II) [5].

**q42** Uma indústria ligada em 13,8 kV pode escolher entre a tarifa verde e a azul?  
Sim. Para tensão de conexão menor que 69 kV, o Art. 220, II, permite o enquadramento na horária azul ou na verde, por opção do consumidor [1].
- *exige*: Verde (Art. 213): tarifa de demanda única, sem segmentação horária, e tarifas de consumo por posto, ponta e fora de ponta [2].
- *exige*: Azul (Art. 214): tarifas de demanda e de consumo segmentadas em ponta e fora de ponta [3].
- *atenção*: O enquadramento na azul abre período de testes restrito ao montante contratado na ponta (Art. 311, parágrafo único) [4].
- *exige*: Grupo A com tensão de 2,3 kV a menos de 69 kV pressupõe carga acima de 75 kW e maior demanda contratada de até 2.500 kW (Art. 23, I, c) [5].

**q48** Tenho um sítio com transformador de 75 kVA ligado em média tensão. Posso pagar tarifa de baixa tensão?  
Sim. O Art. 292, I, admite o faturamento com tarifa do grupo B quando a soma das potências nominais dos transformadores é de até 112,5 kVA, e 75 kVA atende ao critério [1].
- *valor*: Limite de 112,5 kVA; 1.125 kVA para cooperativa de eletrificação rural (Art. 292, II) [1].
- *valor*: A aplicação da tarifa do grupo B, ou o retorno ao grupo A, ocorre até o segundo ciclo de faturamento após a formalização (Art. 292, § 2º) [1].
- *atenção*: Com micro ou minigeração no SCEE, a opção exige também que não haja alocação nem recebimento de excedentes em outra unidade (Art. 292, § 3º) [1].
