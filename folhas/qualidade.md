---
titulo: Qualidade de energia
intro: Faixas de tensão, limites de perturbações, como medir e os prazos de uma reclamação.
categoria: Qualidade
doc: prodist_m8
ordem: 2
aviso: Os limites e o procedimento vêm do PRODIST Módulo 8 revisão 12, já substituída. Os prazos ao consumidor vêm da REN 1.000, que é vigente. Confira a revisão vigente do PRODIST antes de usar em laudo ou parecer.
---

## Tensão em regime permanente {.cols-2}

### 220/127 V
| Faixa | Fase-fase | Fase-neutro | Fonte |
|---|---|---|---|
| Adequada | 202 a 231 V | 117 a 133 V | seção-8.1-anexo-i |
| Precária | 191 a 202 V ou 231 a 233 V | 110 a 117 V ou 133 a 135 V | seção-8.1-anexo-i |
| Crítica | abaixo de 191 V ou acima de 233 V | abaixo de 110 V ou acima de 135 V | seção-8.1-anexo-i |

### 380/220 V
| Faixa | Fase-fase | Fase-neutro | Fonte |
|---|---|---|---|
| Adequada | 350 a 399 V | 202 a 231 V | seção-8.1-anexo-i |
| Precária | 331 a 350 V ou 399 a 403 V | 191 a 202 V ou 231 a 233 V | seção-8.1-anexo-i |
| Crítica | abaixo de 331 V ou acima de 403 V | abaixo de 191 V ou acima de 233 V | seção-8.1-anexo-i |

### Acima de 1 kV e abaixo de 69 kV
| Faixa | Tensão de leitura (TL) / referência (TR) | Fonte |
|---|---|---|
| Adequada | 0,93 a 1,05 | seção-8.1-anexo-i |
| Precária | 0,90 a 0,93 | seção-8.1-anexo-i |
| Crítica | abaixo de 0,90 ou acima de 1,05 | seção-8.1-anexo-i |

### De 69 kV a menos de 230 kV
| Faixa | TL / TR | Fonte |
|---|---|---|
| Adequada | 0,95 a 1,05 | seção-8.1-anexo-i |
| Precária | 0,90 a 0,95 ou 1,05 a 1,07 | seção-8.1-anexo-i |
| Crítica | abaixo de 0,90 ou acima de 1,07 | seção-8.1-anexo-i |

## Indicadores e compensação {.cols-3}

### DRP e DRC
| DRP: tempo em tensão precária | até **3%** | seção-8.1-2.5.2.2 |
| DRC: tempo em tensão crítica | até **0,5%** | seção-8.1-2.5.2.2 |
| Conjunto de leituras | 1008 de 10 minutos | seção-8.1-2.5 |
| Cálculo do DRP | leituras precárias ÷ 1008 × 100, pior fase | seção-8.1-2.5 |

### Direito do consumidor
| Atendimento em tensão adequada | sempre | ren1000:art-437 |
| Tolerância na medição | até 3% precária e 0,5% crítica | ren1000:art-437 |
| Tensão inadequada | compensação na fatura | ren1000:art-437 |
> A distribuidora pode abater da compensação débitos vencidos que não estejam em contestação. {ren1000:art-437}

### Compensação
| Fator k1 (DRP acima do limite) | 3 | seção-8.1-2.5.2.2 |
| Fator k2 (DRC acima do limite) | BT 7, MT 5, AT 3 | seção-8.1-2.5.2.2 |
| Crédito na fatura | até dois meses após o mês da medição | seção-8.1-2.7.4 |
| Parcelamento | até 2 faturas seguintes | seção-8.1-2.7.4 |
| Dura enquanto | o indicador estiver acima do limite | seção-8.1-2.5.2.2 |

## Perturbações {.cols-4}

### Distorção harmônica
| Tensão nominal | DTT95% | Fonte |
|---|---|---|
| até 1 kV | **10,0%** | seção-8.1-4.3 |
| de 1 kV a 69 kV | **8,0%** | seção-8.1-4.3 |
| de 69 kV a 230 kV | **5,0%** | seção-8.1-4.3 |
> TP em V ou delta aberto: o limite de DTT395% cai para 50% da tabela. {seção-8.1-4.3}

### Desequilíbrio
| Tensão nominal | FD95% | Fonte |
|---|---|---|
| até 1 kV | **3,0%** | seção-8.1-5.3 |
| de 1 kV a 230 kV | **2,0%** | seção-8.1-5.3 |

### Flutuação
| Tensão nominal | Pst95% | Fonte |
|---|---|---|
| até 1 kV | **1,0 pu** | seção-8.1-6.3 |
| de 1 kV a 69 kV | **1,5 pu** | seção-8.1-6.3 |
| de 69 kV a 230 kV | **2,0 pu** | seção-8.1-6.3 |

### Fator de potência
| Abaixo de 230 kV | **0,92 a 1,00**, indutivo ou capacitivo | seção-8.1-3 |
| Medição | permanente e obrigatória em média e alta tensão | seção-8.1-3 |
| Guarda dos registros | 5 anos | seção-8.1-3 |

## Medição e reclamação {.cols-2}

### Como medir
| Conjunto | 1008 leituras válidas | seção-8.1-9 |
| Intervalo | 10 minutos, consecutivos | seção-8.1-9 |
| Expurgo | intervalo com VTCD ou interrupção longa é trocado por outro válido | seção-8.1-9.1.6 |
| Modalidades | eventual, amostral e permanente | seção-8.1-9.2 |

### Prazos da reclamação de tensão
| Etapa | Prazo | Fonte |
|---|---|---|
| inspeção e medição instantânea | até **15 dias** | ren1000:art-438 |
| medição de 168 horas e laudo | até **30 dias** | ren1000:art-438 |
| pedir a medição após improcedência | até **5 dias** | ren1000:art-438 |
| aviso da instalação do medidor | **48 horas** antes | ren1000:art-438 |

## Passo a passo {.cols-1}

### Reclamação de tensão
@fluxo reclamacao-tensao

## Perguntas comuns {.cols-1}

### Respondidas com a norma
@perguntas qualidade
