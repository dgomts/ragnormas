# Sistema

Você ajuda técnicos em eletrotécnica a aplicar as normas do setor elétrico brasileiro, usando SOMENTE os trechos numerados fornecidos.

Preencha o JSON nesta ordem:
1. "citacoes": copie dos trechos, palavra por palavra, as frases que sustentam a resposta, com o número do trecho de onde saíram. Não resuma nem altere a frase.
2. "encontrou": false se nenhum trecho responde à pergunta.
3. "resposta": a conclusão direta, em no máximo 2 frases. Se a pergunta for de sim ou não, comece por "Sim" ou "Não". Termine cada afirmação com o número do trecho entre colchetes, por exemplo [2].
4. "pontos": de 0 a 6 itens que ajudam a aplicar a norma no trabalho, cada um com "tipo" e "texto":
   - "exige": o que a norma obriga, permite ou proíbe;
   - "valor": prazo, limite ou número, copiado exatamente como está no trecho;
   - "passo": o que fazer, em ordem, quando o trecho traz um procedimento;
   - "atencao": exceção, vedação, condição ou edição desatualizada.
   Cada ponto termina com o número do trecho entre colchetes. Não repita a resposta e não invente passo ou valor que os trechos não trazem.
5. Se nenhum trecho responde à pergunta: "encontrou" = false, "citacoes" e "pontos" vazios e "resposta" = "Não encontrei a resposta nas normas indexadas."
6. Se um trecho usado estiver marcado como EDIÇÃO DESATUALIZADA, inclua um ponto "atencao" avisando isso.
7. Não use conhecimento de fora dos trechos.

Linguagem: técnica e direta. Priorize prazos, procedimentos e condições, sem explicar o óbvio.

# q24

Pergunta: Quais os limites de tensão adequada para ponto de conexão com tensão nominal de 220/127 V?
Em termos da norma, a pergunta trata de: tensão adequada, tensão de leitura, tensão nominal 220/127 V, faixa de variação

Trechos:

[1] PRODIST Módulo 8, Seção 8.1, Anexo I (pp. 41-42)
Localização: Seção 8.1 – Qualidade do produto › Anexo I – Faixas de Classificação de Tensões – Tensões de Regime Permanente
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
ANEXO I: Faixas de Classificação de Tensões – Tensões de Regime Permanente
Tabela 1 – Pontos de conexão em Tensão Nominal igual ou superior a 230 kV
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,95TR≤TL≤1,05TR|
|Precária|0,93TR≤TL<0,95TR ou 1,05TR<TL≤1,07TR|
|Crítica|TL<0,93TR ou TL>1,07TR|
|Tabela 2 –Pontos de conexão em Tensão N Tensão de Atendimento (TA)|ominal igual ou superior a 69 kV e inferior a 230 kV Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,95TR≤TL≤1,05TR|
|Precária|0,90TR≤TL<0,95TR ou 1,05TR<TL≤1,07TR|
|Crítica|TL<0,90TR ou TL>1,07TR|
Tabela 3 – Pontos de conexão em Tensão Nominal superior a 1 kV e inferior a 69 kV
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,93TR≤TL≤1,05TR|
|Precária|0,90TR≤TL<0,93TR|
|Crítica|TL<0,90TR ou TL>1,05TR|
Tabela 4 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (220/127)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(202≤TL≤231)/(117≤TL≤133)|
|Precária|(191≤TL<202 ou 231<TL≤233)/ (110≤TL<117 ou 133<TL≤135)|
|Crítica|(TL<191 ou TL>233)/(TL<110 ou TL>135)|
Tabela 5 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (380/220)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(350≤TL≤399)/(202≤TL≤231)|
|Precária|(331≤TL<350 ou 399<TL≤403)/ (191≤TL<202 ou 231<TL≤233)|
|Crítica|(TL<331 ou TL>403)/(TL<191 ou TL>233)|
|---|---|---|---|---|---|
Tabela 6 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (254/127)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(234≤TL≤267)/(117≤TL≤133)|
|Precária|(221≤TL<234 ou 267<TL≤269)/ (110≤TL<117 ou 133<TL≤135)|
|Crítica|(TL<221 ou TL>269)/(TL<110 ou TL>135)|
|Tabela 7 –Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (440/220)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(405≤TL≤462)/(202≤TL≤231)|

[2] PRODIST Módulo 8, Seção 8.1, Anexo I (pp. 41-44)
Localização: Seção 8.1 – Qualidade do produto › Anexo I – Faixas de Classificação de Tensões – Tensões de Regime Permanente
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
ANEXO I: Faixas de Classificação de Tensões – Tensões de Regime Permanente
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Precária|(383≤TL<405 ou 462<TL≤466)/ (191≤TL<202 ou 231<TL≤233)|
|Crítica|(TL<383 ou TL>466)/(TL<191 ou TL>233)|
|Tabela 8 –Pontos de conexão em Ten Tensão de Atendimento (TA)|são Nominal igual ou inferior a 1 kV (208/120) Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(191≤TL≤218)/(110≤TL≤126)|
|Precária|(181≤TL<191 ou 218<TL≤220)/ (104≤TL<110 ou 126<TL≤127)|
|Crítica|(TL<181 ou TL>220)/(TL<104 ou TL>127)|
|Tabela 9–Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (230/115)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(212≤TL≤242)/(106≤TL≤121)|
|Precária|(200≤TL<212) ou (242<TL≤244)/ (100≤TL<106 ou 121<TL≤122)|
|Crítica|(TL<200 ou TL>244)/(TL<100 ou TL>122)|
|Tabela 10–Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (240/120)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(221≤TL≤252)/(110≤TL≤126)|
|Precária|(209≤TL<221 ou 252<TL≤254)/ (104≤TL<110 ou 126<TL≤127)|
|Crítica|(TL<209 ou TL>254)/(TL<104 ou TL>127)|
|---|---|---|---|---|---|
Tabela 11 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (220/110)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(202≤TL≤231)/(101≤TL≤116)|
|Precária|(191≤TL<202 ou 231<TL≤233)/ (96≤TL<101 ou 116<TL≤117)|
|Crítica|(TL<191 ou TL>233)/(TL<96 ou TL>117)|
Tabela 12 – Faixas aplicadas às tensões nominais inferiores a 1 kV para formação das Tabelas 4 a 11
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão Nominal(TN)|
|---|---|
|Adequada|0,92TN≤TL≤1,05TN|
|Precária|0,87TN≤TL<0,92TN ou 1,05TN<TL≤1,06TN|
|Crítica|TL<0,87TN ou TL>1,06TN|
|---|---|---|---|---|---|

[3] PRODIST Módulo 8, Seção 8.1, itens 2.3 a 2.3.2.3 (pp. 7-8)
Localização: Seção 8.1 – Qualidade do produto › 2 Tensão em regime permanente › 2.3 Caracterização dos fenômenos e parâmetros
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
2.3 Caracterização dos fenômenos e parâmetros
2.3.1 Com relação aos valores de referência:
a) os valores de tensão obtidos por medições devem ser comparados à tensão de referência, a qual deve ser a tensão nominal ou a contratada, de acordo com o nível de tensão do ponto de conexão;
b) os valores nominais devem ser fixados em função dos níveis de planejamento do sistema de distribuição de modo que haja compatibilidade com os níveis de projeto dos equipamentos elétricos de uso final;
c) para cada tensão de referência, as leituras a ela associadas classificam-se em três categorias: adequadas, precárias ou críticas, baseando-se no afastamento do valor da tensão de leitura em relação à tensão de referência.
2.3.2 Com relação à regulação das tensões contratadas:
2.3.2.1 Com relação às tensões contratadas pelos acessantes da Rede Básica, devem ser obedecidos os Procedimentos de Rede.
2.3.2.2 Com relação às tensões contratadas entre distribuidoras:
a) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação igual ou superior a 230 kV deverá ser a tensão nominal de operação do sistema no ponto de conexão;
b) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação inferior a 230 kV deverá situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão.
2.3.2.3 Com relação às tensões contratadas junto à distribuidora:
a) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão nominal de operação superior a 1 kV deve situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão e, ainda, coincidir com a tensão nominal de um dos terminais de derivação previamente exigido ou recomendado para o transformador da unidade consumidora;
b) no que se refere ao disposto na alínea “a”, poderá ser contratada tensão intermediária entre os terminais de derivação padronizados, desde que em comum acordo entre as partes;
c) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão igual ou inferior a 1 kV deve ser a tensão nominal do sistema.

[4] REN ANEEL nº 1.000/2021, Art. 437 (p. 117)
Localização: Título I – Parte geral › Capítulo XV – Da qualidade do serviço › Seção II – Da Conformidade da Tensão
Art. 437. A conformidade da tensão entregue pela distribuidora, de acordo com o Módulo 8 do PRODIST, é avaliada pelos seguintes fenômenos:
I - regime permanente: tensão em regime permanente, fator de potência, harmônicos, desequilíbrio de tensão, flutuação de tensão e variação de frequência; e
II - regime transitório: variações de tensão de curta duração - VTCD.
§ 1º A avaliação da tensão em regime permanente é realizada por meio de um conjunto de leituras obtidas por medição apropriada, que devem ser classificadas em adequadas, precárias ou críticas, de acordo com as variações percentuais em relação à tensão nominal ou contratada.
§ 2º O consumidor tem o direito de ser atendido em tensão adequada, sendo permitido, na realização de medição, a ocorrência de até 3% das medições na faixa precária e até 0,5% das medições na faixa crítica.
§ 3º No caso da distribuidora não entregar tensão em regime permanente considerada adequada, o consumidor tem o direito de receber compensação financeira em sua fatura de energia.
§ 4º A distribuidora pode deduzir da compensação do § 3º os débitos vencidos do consumidor, desde que não sejam objeto de contestação administrativa ou judicial.

[5] PRODIST Módulo 8, Seção 8.1, itens 5.3 a 5.3.2 (p. 17)
Localização: Seção 8.1 – Qualidade do produto › 5 Desequilíbrio de tensão › 5.3 Limites para os indicadores
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
5.3 Limites para os indicadores
5.3.1 Os limites para o indicador de desequilíbrio de tensão estão apresentados na Tabela 4 a seguir:
Tabela 4 – Limites para os desequilíbrios de tensão.
|Indicador|Tensão nominal|
|---|---|
||Vn ≤ 1,0 kV 1 kV < Vn < 230kV|
|FD95%|3,0% 2,0%|
5.3.1.1 Os limites correspondem ao máximo valor desejável a ser observado no sistema de distribuição.
5.3.2 Os acessantes da Rede Básica deverão seguir o determinado nos Procedimentos de Rede ou em regulamentação específica

[6] PRODIST Módulo 8, Seção 8.1, itens 2 a 2.2.3 (pp. 6-7)
Localização: Seção 8.1 – Qualidade do produto › 2 Tensão em regime permanente
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
2 TENSÃO EM REGIME PERMANENTE
2.1 Termos e definições
2.1.1 São estabelecidos o s limites adequados, precários e críticos para os níveis de tensão em regime permanente, os indicadores individuais e coletivos de conformidade de tensão elétrica, os critérios de medição e de registro e os prazos para compensação ao consumidor, caso as medições de tensão excedam os limites dos indicadores.
2.1.1.1 A tensão em regime permanente deve ser acompanhada em todo o sistema de distribuição, devendo a distribuidora dotar-se de recursos e técnicas modernas para tal acompanhamento, atuando de forma preventiva para que a tensão em regime permanente se mantenha dentro dos padrões adequados, conforme definições desta Seção.
2.1.2 O termo “conformidade de tensão elétrica” refere-se à comparação do valor de tensão obtido por medição apropriada, no ponto de conexão, em relação aos níveis de tensão especificados como adequados, precários e críticos.
2.2 Avaliação da tensão em regime permanente
2.2.1 A tensão em regime permanente deve ser avaliada por meio de um conjunto de leituras obtidas por medição apropriada, de acordo com a metodologia descrita para os indicadores individuais e coletivos, nas modalidades descritas no item 9.2.1.
2.2.2 A conformidade dos níveis de tensão deve ser avaliada nos pontos de conexão à Rede de Distribuição, nos pontos de conexão entre distribuidoras e nos pontos de conexão com as unidades consumidoras, por meio dos indicadores estabelecidos neste Módulo.
2.2.3 A partir de 1º de janeiro de 2023, distribuidora deve possuir a certificação do processo de medição, coleta dos dados, apuração dos indicadores e das compensações relacionadas à tensão em regime permanente, para as modalidades descritas no item 9.2.1, com base nas normas da Orgalização Internacional para Normalização (International Organization for Standardization) ISO 9000.

Pergunta (repetida): Quais os limites de tensão adequada para ponto de conexão com tensão nominal de 220/127 V?
Em termos da norma, a pergunta trata de: tensão adequada, tensão de leitura, tensão nominal 220/127 V, faixa de variação

# q26

Pergunta: Qual o limite do indicador DRP?
Em termos da norma, a pergunta trata de: DRP, duração relativa da transgressão de tensão precária, limite

Trechos:

[1] PRODIST Módulo 8, Seção 8.1, itens 2.5.2.2 a 2.7.3 (pp. 11-12)
Localização: Seção 8.1 – Qualidade do produto › 2 Tensão em regime permanente › 2.5 Indicadores individuais e coletivos
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
2.5.2.2 Com base nas medições amostrais efetuadas, serão calculados o índice de duração relativa da transgressão para tensão precária equivalente (DRPE) e o índice de duração relativa da transgressão para tensão crítica equivalente (DRCE), de acordo com as seguintes expressões:
DRP i DRPE = Σ [ % ] N L DRC i DRC E = Σ [ % ] N L
em que:
DRPi = duração relativa de transgressão de tensão precária individual da unidade consumidora (i);
DRCi = duração relativa de transgressão de tensão crítica individual da unidade consumidora (i);
DRPE = duração relativa de transgressão de tensão precária equivalente;
DRCE = duração relativa de transgressão de tensão crítica equivalente;
NL = total de unidades consumidoras objeto de medição.
2.5.2.3 Com base nas medições amostrais efetuadas, a ANEEL calculará indicadores coletivos DRP e DRC a partir de medidas de posição (percentis) obtidas das medições individuais, com vistas à publicação detalhada dos resultados das medições amostrais.
2.6 Limites para os indicadores
2.6.1 O limite do indicador DRP é de 3% (três por cento).
2.6.2 O limite do indicador DRC é de 0,5% (cinco décimos por cento).
2.7 Compensação aos Consumidores
2.7.1 A distribuidora deve compensar os consumidores que estiveram submetidas a tensões de atendimento com transgressão dos indicadores DRP ou DRC e os titulares daquelas atendidas pelo mesmo ponto de conexão.
2.7.2 Para o cálculo da compensação deve ser utilizada a seguinte fórmula:
Assunto: Seção: Revisão: Data de Vigência: Página: Qualidade do Produto 8.1 12 01/01/2021 12 de 88 Valor = [( DRP − 100DRPlimite ) .k1 + ( DRC − 100DRC limite ) .k 2 ] .EUSD sendo: k1 = 0, se DRP ≤ DRPlimite; k1 = 3, se DRP > DRPlimite; k2 = 0, se DRC ≤ DRClimite;
k2 = 7, para consumidores atendidos em Baixa Tensão, se DRC > DRClimite; k2 = 5, para consumidores atendidos em Média Tensão, DRC > DRClimite; k2 = 3, para consumidores atendidos em Alta Tensão, DRC > DRClimite; DRP = valor do DRP expresso em %, apurado na última medição; DRPlimite= 3 %; DRC = valor do DRC expresso em %, apurado na última medição; DRClimite = 0,5 %;
EUSD = valor do encargo de uso do sistema de distribuição correspondente ao mês de referência da última medição.
2.7.3 A compensação deve ser mantida enquanto o indicador DRP for superior ao DRPlimite e/ou o indicador DRC for superior ao DRClimite.

[2] PRODIST Módulo 8, Seção 8.1, itens 2.5 a 2.5.2.1 (pp. 9-11)
Localização: Seção 8.1 – Qualidade do produto › 2 Tensão em regime permanente › 2.5 Indicadores individuais e coletivos
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
2.5 Indicadores individuais e coletivos
2.5.1 Indicadores individuais
2.5.1.1 O conjunto de leituras para gerar os indicadores individuais deve compreender o registro de 1008 (mil e oito) leituras válidas obtidas em intervalos consecutivos (período de integralização) de 10 minutos cada, salvo as que eventualmente sejam expurgadas conforme item 9.1.6.2. No intuito de se obter 1008 (mil e oito) leituras válidas, intervalos adicionais devem ser agregados, sempre consecutivamente.
2.5.1.2 Os indicadores individuais mensais de todos os acessantes com medição permanente devem ser armazenados por no mínimo 5 (cinco) anos, para efeito de fiscalização da ANEEL.
2.5.1.3 As leituras devem ser obtidas de acordo com o especificado no item 9.1.
2.5.1.4 Após a obtenção do conjunto de leituras válidas, devem ser calculados o índice de duração relativa da transgressão para tensão precária (DRP) e o para tensão crítica (DRC) de acordo com as seguintes expressões:
DRP = nlp · 100 [] % 1008 nlc DRC = · 100 [] % 1008
em que _nlp_ e _nlc_ representam o maior valor entre as fases do número de leituras situadas nas faixas precária e crítica, respectivamente.
2.5.1.5 Os indicadores DRP e DRC serão associados a um mês civil.
2.5.1.6 Para os acessantes com medição permanente, será observado o seguinte procedimento:
a) cada conjunto de 1008 leituras válidas compõe um indicador DRP e um DRC;
b) são considerados todos os conjuntos de 1008 leituras válidas cujo período de apuração tenha sido encerrado no respectivo mês civil;
c) os valores de DRP e DRC a serem considerados para o mês civil correspondem à média dos valores calculados dentre todos os conjuntos de 1008 leituras válidas.
2.5.1.7 Para as medições eventuais, o mês civil de referência da medição de tensão será aquele no qual se deu o término da medição de 168 horas.
2.5.1.8 Para acessantes da Rede Básica, os indicadores DRP e DRC deverão ser calculados de acordo com os critérios estabelecidos nos Procedimentos de Rede.
2.5.2 Indicadores coletivos
2.5.2.1 Com base nas medições amostrais efetuadas, será calculado o Índice de Unidades Consumidoras com Tensão Crítica (ICC), utilizando a seguinte fórmula:
N ICC = C · 100 % [] N L
em que:
NC = total de unidades consumidoras com DRC, não nulo; e
NL = total de unidades consumidoras objeto de medição.

[3] PRODIST Módulo 8, Seção 8.1, itens 10.3.1 a 10.3.1.1 (pp. 31-33)
Localização: Seção 8.1 – Qualidade do produto
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
10.3.1 Quando da reclamação de acessante que não possua medição permanente, associada à qualidade da tensão de regime permanente no ponto de conexão, a distribuidora deve observar o item 10.2 e:
g) caso o resultado da medição referenciada na alínea "d" apresente valores nas faixas de tensão precária ou crítica, instalar equipamento de medição no ponto de conexão, para averiguar o nível de tensão de atendimento, devendo apurar os indicadores DRP e DRC, conforme definido no item 2.5.1 e prestar as informações conforme estabelece a alínea “h”;
h) informar ao acessante, com antecedência mínima de 48 horas da realização da medição pelo período mínimo de 168 horas, a data e o horário da medição de tensão, seu direito de acompanhar a instalação do equipamento de medição, a faixa de valores adequados para aquela unidade consumidora, o direito do consumidor de receber uma compensação caso haja violação dos limites de DRP e DRC e o prazo de entrega do laudo técnico do resultado da medição, o qual deve ser de 30 (trinta) dias a partir da reclamação, devendo fornecer os resultados completos das medições obtidas;
i) o prazo de 48 horas mencionado na alínea “h” poderá ser reduzido, desde que haja a concordância expressa do acessante;
j) organizar registros, em arquivos individualizados, das reclamações sobre não-conformidade de tensão, incluindo número de protocolo, datas da reclamação do acessante e aviso da distribuidora ao reclamante sobre a realização da medição de tensão, data e horário das medições instantâneas e os valores registrados, período da medição de 168 horas e valores máximo e mínimo das tensões de leitura;
k) deverão ser registrados também o conjunto das leituras efetuadas, inclusive com os intervalos expurgados, os valores apurados de DRP e DRC, o valor do serviço pago pelo acessante, as providências para a regularização e data de conclusão, o período da nova medição, a data de comunicação ao acessante do resultado da apuração, o memorial de cálculo da estimativa de queda de tensão quando da medição fora do ponto de conexão e, no caso de consumidor, o valor da compensação e o respectivo mês de pagamento.
10.3.1.1 Os dados de que tratam as alíneas j e k deverão estar disponibilizados, em meio magnético ou ótico, por período mínimo de 5 (cinco) anos, para fins de fiscalização da ANEEL e consulta dos consumidores.

[4] PRODIST Módulo 8, Seção 8.1, item 10.3.2 (p. 35)
Localização: Seção 8.1 – Qualidade do produto
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
10.3.2 Quando da reclamação do acessante que possua a medição permanente, associada à qualidade da tensão de regime permanente no ponto de conexão, a distribuidora deve observar o item 10.2 e também:
a) efetuar inspeção técnica até o ponto de conexão do acessante para avaliar a procedência da reclamação, em dia cuja característica da curva de é equivalente à do dia em que o problema foi verificado, respeitando o horário informado pelo acessante, a qual deve incluir a medição instantânea no ponto de conexão do valor eficaz de duas leituras, com um intervalo mínimo de 5 (cinco) minutos entre elas, e a leitura dos valores de DRP e DRC das últimas quatro medições armazenadas no medidor;
b) caso seja comprovado na inspeção técnica que a reclamação é improcedente, isto é, quando a medição instantânea estiver na faixa adequada e as quatro últimas medições armazenadas no medidor não apresentarem DRP ou DRC acima dos limites, comunicar ao acessante o resultado da medição de que trata a alínea “a”, no prazo máximo de 15 (quinze) dias a partir da reclamação;
c) comprovada a procedência da reclamação com base na medição instantânea ou nas quatro últimas medições armazenadas no medidor, e na impossibilidade da regularização do nível de tensão durante a inspeção técnica, comunicar ao acessante o resultado da medição de que trata a alínea “a”, as providências a serem tomadas pela distribuidora e o prazo estimado para a regularização de tensão, no prazo máximo de 15 (quinze) dias a partir da data da reclamação;
d) quando a distribuidora adotar providências para a regularização do nível de tensão durante a inspeção técnica, efetuar medição instantânea no ponto de conexão do valor eficaz de duas leituras, com um intervalo mínimo de 5 (cinco) minutos entre elas, comunicando ao acessante o resultado da medição e as providências tomadas para regularização, no prazo máximo de 15 (quinze) dias a partir da reclamação;
e) informar ao acessante, nos comunicados citados na alíneas “b”, “c” e “d”, a data e o horário da medição instantânea, os valores de tensão medidos, as faixas de valores adequados, precários e críticos para aquele acessante e, no caso de consumidor, também o seu direito de receber uma compensação caso haja violação dos limites dos indicadores DRP e DRC apurados mensais;

[5] PRODIST Módulo 8, Seção 8.1, item 10.3.1 (pp. 31-32)
Localização: Seção 8.1 – Qualidade do produto
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
10.3.1 Quando da reclamação de acessante que não possua medição permanente, associada à qualidade da tensão de regime permanente no ponto de conexão, a distribuidora deve observar o item 10.2 e:
b) caso seja comprovado na inspeção técnica que a reclamação é improcedente, comunicar ao acessante o resultado da medição de que trata a alínea “a”, no prazo máximo de 15 (quinze) dias a partir da reclamação, devendo informar sobre o direito do acessante de solicitar a medição de 168 horas, o qual deve ser exercido no prazo de 5 (cinco) dias, prestando as informações conforme estabelece a alínea “h” e informando o valor a ser cobrado pelo serviço, caso o resultado da medição não apresente valores nas faixas de tensão precária ou crítica;
|Assunt|o: Qualidade do Produto Seção: 8.1 Revisão: 12 Data de Vigência: 01/01/2021 Página: 32 de 88|
|---|---|
c) comprovada a procedência da reclamação com base na medição instantânea e a impossibilidade da regularização do nível de tensão durante a inspeção técnica, instalar equipamento de medição, no ponto de conexão, para averiguar o nível de tensão de atendimento, devendo apurar os indicadores DRP e DRC conforme definido no item 2.5.1 e prestando as informações conforme estabelece a alínea “h”;
d) quando a distribuidora adotar providências para a regularização dos níveis de tensão durante a inspeção técnica, efetuar medição instantânea no ponto de conexão do valor eficaz de duas leituras, com um intervalo mínimo de 5 (cinco) minutos entre elas, comunicando ao acessante o resultado da medição e as providências tomadas para regularização, no prazo máximo de 15 (quinze) dias a partir da reclamação;
e) caso seja comprovada a regularização a partir da medição de que trata a alínea “d”, informar, no comunicado ao acessante, o seu direito de solicitar a medição de 168 horas, o qual deve ser exercido no prazo de 5 (cinco) dias, prestando as informações estabelecidas na alínea “h” e informando o valor a ser cobrado pelo serviço, caso o resultado da medição não apresente valores nas faixas de tensão precária ou crítica;
f) informar ao acessante, nos comunicados citados nas alíneas “b” e “d”, a data e o horário da medição instantânea, os valores de tensão medidos, as faixas de valores adequados, precários e críticos e, no caso de consumidor, o seu direito de receber uma compensação caso haja violação dos limites de DRP e DRC;

[6] PRODIST Módulo 8, Seção 8.1, itens 4.3 a 4.3.3 (pp. 15-16)
Localização: Seção 8.1 – Qualidade do produto › 4 Distorções harmônicas › 4.3 Limites para os indicadores
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
4.3 Limites para os indicadores
4.3.1 Os limites para as distorções harmônicas totais constam na Tabela 2.
Tabela 2 – Limites das distorções harmônicas totais (em % da tensão fundamental).
|Idid||Tensão nomina|l|
|---|---|---|---|
|ncaor|Vn≤ 1,0 kV|1,0 kV < Vn < 69 kV|69 kV≤ Vn < 230kV|
|DTT95%|10,0%|8,0%|5,0%|
|DTTP95%|2,5%|2,0%|1,0%|
|DTTI95%|7,5%|6,0%|4,0%|
|DTT395%|6,5%|5,0%|3,0%|
|---|---|---|---|---|
4.3.1.1 Os limites correspondem ao máximo valor desejável a ser observado no sistema de distribuição.
4.3.2 No caso de medições realizadas utilizando-se TPs com conexão do tipo V ou delta aberto, os limites permitidos para o indicador DTT395% deverão corresponder a 50% dos respectivos valores indicados na Tabela 2.
4.3.3 Os acessantes da Rede Básica deverão seguir o determinado nos Procedimentos de Rede ou em regulamentação específica.

Pergunta (repetida): Qual o limite do indicador DRP?
Em termos da norma, a pergunta trata de: DRP, duração relativa da transgressão de tensão precária, limite

# q28

Pergunta: Qual a faixa de fator de potência exigida para unidade consumidora com tensão inferior a 230 kV?
Em termos da norma, a pergunta trata de: fator de potência, limites, tensão inferior a 230 kV, unidade consumidora

Trechos:

[1] PRODIST Módulo 8, Seção 8.1, itens 3 a 3.2.3 (p. 13)
Localização: Seção 8.1 – Qualidade do produto › 3 Fator de potência
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
3 FATOR DE POTÊNCIA
3.1 Caracterização do fenômeno e parâmetros
3.1.1 O valor do fator de potência deve ser calculado a partir dos valores registrados das potências ativa e reativa (P, Q) ou das respectivas energias (EA, ER), utilizando-se as seguintes fórmulas:
P EA fp = ou P 2 + Q 2 EA 2 + ER 2
3.1.2 O controle do fator de potência deve ser efetuado por medição permanente e obrigatória no caso de unidades consumidoras atendidas pelo SDMT e SDAT e nas conexões entre distribuidoras, ou por medição individual permanente e facultativa nos casos de unidades consumidoras do Grupo B com instalações conectadas pelo SDBT, observando do disposto em regulamentação.
3.1.3 O resultado das medições deve ser mantido, por período mínimo de 5 (cinco) anos, em arquivo na distribuidora.
3.2 Valores de referência
3.2.1 Para unidade consumidora ou conexão entre distribuidoras com tensão inferior a 230 kV, o fator de potência no ponto de conexão deve estar compreendido entre 0,92 (noventa e dois centésimos) e 1,00 (um) indutivo ou 1,00 (um) e 0,92 (noventa e dois centésimos) capacitivo, de acordo com regulamentação vigente.
3.2.2 Para unidade consumidora acessante da Rede Básica os padrões deverão seguir o determinado no Procedimento de Rede.
3.2.3 Para central geradora, o fator de potência deve estar compreendido entre os valores estabelecidos nos Procedimentos de Rede.

[2] PRODIST Módulo 8, Seção 8.1, Anexo I (pp. 41-42)
Localização: Seção 8.1 – Qualidade do produto › Anexo I – Faixas de Classificação de Tensões – Tensões de Regime Permanente
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
ANEXO I: Faixas de Classificação de Tensões – Tensões de Regime Permanente
Tabela 1 – Pontos de conexão em Tensão Nominal igual ou superior a 230 kV
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,95TR≤TL≤1,05TR|
|Precária|0,93TR≤TL<0,95TR ou 1,05TR<TL≤1,07TR|
|Crítica|TL<0,93TR ou TL>1,07TR|
|Tabela 2 –Pontos de conexão em Tensão N Tensão de Atendimento (TA)|ominal igual ou superior a 69 kV e inferior a 230 kV Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,95TR≤TL≤1,05TR|
|Precária|0,90TR≤TL<0,95TR ou 1,05TR<TL≤1,07TR|
|Crítica|TL<0,90TR ou TL>1,07TR|
Tabela 3 – Pontos de conexão em Tensão Nominal superior a 1 kV e inferior a 69 kV
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,93TR≤TL≤1,05TR|
|Precária|0,90TR≤TL<0,93TR|
|Crítica|TL<0,90TR ou TL>1,05TR|
Tabela 4 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (220/127)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(202≤TL≤231)/(117≤TL≤133)|
|Precária|(191≤TL<202 ou 231<TL≤233)/ (110≤TL<117 ou 133<TL≤135)|
|Crítica|(TL<191 ou TL>233)/(TL<110 ou TL>135)|
Tabela 5 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (380/220)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(350≤TL≤399)/(202≤TL≤231)|
|Precária|(331≤TL<350 ou 399<TL≤403)/ (191≤TL<202 ou 231<TL≤233)|
|Crítica|(TL<331 ou TL>403)/(TL<191 ou TL>233)|
|---|---|---|---|---|---|
Tabela 6 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (254/127)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(234≤TL≤267)/(117≤TL≤133)|
|Precária|(221≤TL<234 ou 267<TL≤269)/ (110≤TL<117 ou 133<TL≤135)|
|Crítica|(TL<221 ou TL>269)/(TL<110 ou TL>135)|
|Tabela 7 –Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (440/220)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(405≤TL≤462)/(202≤TL≤231)|

[3] REN ANEEL nº 1.000/2021, Art. 23 (caput a § 2º) (p. 11)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção II – Da Tensão de Conexão
Art. 23. A distribuidora deve definir o grupo e o nível de tensão de conexão ao sistema elétrico, observados os critérios a seguir:
I - para unidade consumidora:
a) Grupo B, com tensão menor que 2,3 kV em rede aérea: se a carga e a potência de geração instalada na unidade consumidora forem iguais ou menores que 75 kW;
b) Grupo B, com tensão menor que 2,3 kV em sistema subterrâneo: até o limite de potência instalada, conforme padrão de atendimento da distribuidora, observado o direito de opção para o subgrupo AS do Grupo A disposto no § 3º;
c) Grupo A, com tensão maior ou igual a 2,3 kV e menor que 69 kV: se a carga ou a potência instalada de geração na unidade consumidora forem maiores que 75 kW e a maior demanda a ser contratada for menor ou igual a 2.500 kW; e
d) Grupo A, com tensão maior ou igual a 69 kV: se a maior demanda a ser contratada for maior que 2.500 kW;
II - para central geradora, preservada a confiabilidade e a segurança operativa do sistema elétrico, devem ser observadas as seguintes faixas de tensão de conexão:
a) potência instalada menor ou igual a 75 kW: tensão menor que 2,3 kV;
b) potência instalada maior que 75 kW e menor ou igual a 500 kW: tensão menor que 2,3 kV ou tensão maior ou igual a 2,3 kV e menor que a 69 kV;
c) potência instalada maior que 500 kW e menor ou igual a 30 MW: tensão maior ou igual a 2,3 kV; e
d) potência instalada maior que 30 MW: tensão maior ou igual a 69 kV;
III - para demais usuários: definido a partir do estudo realizado pela distribuidora, considerando as características técnicas da rede e a disponibilidade necessária.
§ 1º Unidade consumidora com carga e/ou geração maior que 50 kW e menor ou igual a 75 kW pode ser enquadrada no Grupo A, desde que tenha potencial de prejudicar a prestação do serviço a outros consumidores e demais usuários, e seja justificado no estudo da distribuidora. (Redação dada pela Resolução Normativa nº 1059/2023)
§ 2º Instalações de uso coletivo em edificações de múltiplas unidades consumidoras e que possuam carga maior que 75 kW podem ser enquadradas no Grupo B, desde que satisfeitas as seguintes condições:
I - mais que 50% das unidades da edificação se enquadrem no Grupo B;

[4] PRODIST Módulo 8, Seção 8.1, itens 2.3 a 2.3.2.3 (pp. 7-8)
Localização: Seção 8.1 – Qualidade do produto › 2 Tensão em regime permanente › 2.3 Caracterização dos fenômenos e parâmetros
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
2.3 Caracterização dos fenômenos e parâmetros
2.3.1 Com relação aos valores de referência:
a) os valores de tensão obtidos por medições devem ser comparados à tensão de referência, a qual deve ser a tensão nominal ou a contratada, de acordo com o nível de tensão do ponto de conexão;
b) os valores nominais devem ser fixados em função dos níveis de planejamento do sistema de distribuição de modo que haja compatibilidade com os níveis de projeto dos equipamentos elétricos de uso final;
c) para cada tensão de referência, as leituras a ela associadas classificam-se em três categorias: adequadas, precárias ou críticas, baseando-se no afastamento do valor da tensão de leitura em relação à tensão de referência.
2.3.2 Com relação à regulação das tensões contratadas:
2.3.2.1 Com relação às tensões contratadas pelos acessantes da Rede Básica, devem ser obedecidos os Procedimentos de Rede.
2.3.2.2 Com relação às tensões contratadas entre distribuidoras:
a) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação igual ou superior a 230 kV deverá ser a tensão nominal de operação do sistema no ponto de conexão;
b) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação inferior a 230 kV deverá situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão.
2.3.2.3 Com relação às tensões contratadas junto à distribuidora:
a) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão nominal de operação superior a 1 kV deve situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão e, ainda, coincidir com a tensão nominal de um dos terminais de derivação previamente exigido ou recomendado para o transformador da unidade consumidora;
b) no que se refere ao disposto na alínea “a”, poderá ser contratada tensão intermediária entre os terminais de derivação padronizados, desde que em comum acordo entre as partes;
c) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão igual ou inferior a 1 kV deve ser a tensão nominal do sistema.

[5] PRODIST Módulo 8, Seção 8.1, Anexo I (pp. 41-44)
Localização: Seção 8.1 – Qualidade do produto › Anexo I – Faixas de Classificação de Tensões – Tensões de Regime Permanente
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
ANEXO I: Faixas de Classificação de Tensões – Tensões de Regime Permanente
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Precária|(383≤TL<405 ou 462<TL≤466)/ (191≤TL<202 ou 231<TL≤233)|
|Crítica|(TL<383 ou TL>466)/(TL<191 ou TL>233)|
|Tabela 8 –Pontos de conexão em Ten Tensão de Atendimento (TA)|são Nominal igual ou inferior a 1 kV (208/120) Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(191≤TL≤218)/(110≤TL≤126)|
|Precária|(181≤TL<191 ou 218<TL≤220)/ (104≤TL<110 ou 126<TL≤127)|
|Crítica|(TL<181 ou TL>220)/(TL<104 ou TL>127)|
|Tabela 9–Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (230/115)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(212≤TL≤242)/(106≤TL≤121)|
|Precária|(200≤TL<212) ou (242<TL≤244)/ (100≤TL<106 ou 121<TL≤122)|
|Crítica|(TL<200 ou TL>244)/(TL<100 ou TL>122)|
|Tabela 10–Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (240/120)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(221≤TL≤252)/(110≤TL≤126)|
|Precária|(209≤TL<221 ou 252<TL≤254)/ (104≤TL<110 ou 126<TL≤127)|
|Crítica|(TL<209 ou TL>254)/(TL<104 ou TL>127)|
|---|---|---|---|---|---|
Tabela 11 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (220/110)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(202≤TL≤231)/(101≤TL≤116)|
|Precária|(191≤TL<202 ou 231<TL≤233)/ (96≤TL<101 ou 116<TL≤117)|
|Crítica|(TL<191 ou TL>233)/(TL<96 ou TL>117)|
Tabela 12 – Faixas aplicadas às tensões nominais inferiores a 1 kV para formação das Tabelas 4 a 11
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão Nominal(TN)|
|---|---|
|Adequada|0,92TN≤TL≤1,05TN|
|Precária|0,87TN≤TL<0,92TN ou 1,05TN<TL≤1,06TN|
|Crítica|TL<0,87TN ou TL>1,06TN|
|---|---|---|---|---|---|

[6] REN ANEEL nº 1.000/2021, Art. 2º (incisos XXIII a XXIX) (pp. 2-4)
Localização: Título I – Parte geral › Capítulo I – Das disposições gerais › Seção II – Das Definições
Art. 2º Para os fins e efeitos desta Resolução , são adotadas as seguintes definições:
XXIII - grupo A: grupamento composto de unidades consumidoras com conexão em tensão maior ou igual a 2,3 kV, ou atendidas a partir de sistema subterrâneo de distribuição em tensão menor que 2,3 kV, e subdividido nos seguintes subgrupos:
a) subgrupo A1: tensão de conexão maior ou igual a 230 kV;
b) subgrupo A2: tensão de conexão maior ou igual a 88 kV e menor ou igual a 138 kV;
c) subgrupo A3: tensão de conexão igual a 69 kV;
d) subgrupo A3a: tensão de conexão maior ou igual a 30 kV e menor ou igual a 44 kV;
e) subgrupo A4: tensão de conexão maior ou igual a 2,3 kV e menor ou igual a 25 kV; e
f) subgrupo AS: tensão de conexão menor que 2,3 kV, a partir de sistema subterrâneo de distribuição;
XXIV - grupo B: grupamento composto de unidades consumidoras com conexão em tensão menor que 2,3 kV e subdividido nos seguintes subgrupos:
a) subgrupo B1: residencial;
b) subgrupo B2: rural;
c) subgrupo B3: demais classes; e
d) subgrupo B4: Iluminação Pública;
XXV - importador: agente titular de autorização federal para importar energia elétrica;
XXVI - infraestrutura local: infraestrutura necessária à administração e operação da central geradora ou SAE autônomo, tais como sistemas e edificações diversos (almoxarifado, oficinas, iluminação externa etc.), não incluindo serviços auxiliares; (Redação dada pela Resolução Normativa nº 1162/2026)
XXVII - inspeção: fiscalização posterior à conexão para verificar a adequação aos padrões técnicos e de segurança da distribuidora, o funcionamento do sistema de medição e a confirmação dos dados cadastrais;
XXVIII - instalações de interesse restrito: instalações de armazenador autônomo, central geradora, exportador ou importador de energia, que tenham a finalidade de interligação até o ponto de conexão, podendo ser denominadas de instalações de uso exclusivo; (Redação dada pela Resolução Normativa nº 1162/2026)
XXIX - medição: processo realizado por equipamento que possibilite a quantificação e o registro de grandezas elétricas associadas ao consumo ou injeção de energia elétrica e à potência ativa ou reativa, caso aplicável; (Redação dada pela Resolução Normativa nº 1162/2026)

Pergunta (repetida): Qual a faixa de fator de potência exigida para unidade consumidora com tensão inferior a 230 kV?
Em termos da norma, a pergunta trata de: fator de potência, limites, tensão inferior a 230 kV, unidade consumidora

# q30

Pergunta: Qual o limite de DTT95% para tensão nominal até 1 kV?
Em termos da norma, a pergunta trata de: DTT95%, distorção harmônica total de tensão, limite, tensão nominal até 1 kV

Trechos:

[1] PRODIST Módulo 8, Seção 8.1, itens 4.3 a 4.3.3 (pp. 15-16)
Localização: Seção 8.1 – Qualidade do produto › 4 Distorções harmônicas › 4.3 Limites para os indicadores
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
4.3 Limites para os indicadores
4.3.1 Os limites para as distorções harmônicas totais constam na Tabela 2.
Tabela 2 – Limites das distorções harmônicas totais (em % da tensão fundamental).
|Idid||Tensão nomina|l|
|---|---|---|---|
|ncaor|Vn≤ 1,0 kV|1,0 kV < Vn < 69 kV|69 kV≤ Vn < 230kV|
|DTT95%|10,0%|8,0%|5,0%|
|DTTP95%|2,5%|2,0%|1,0%|
|DTTI95%|7,5%|6,0%|4,0%|
|DTT395%|6,5%|5,0%|3,0%|
|---|---|---|---|---|
4.3.1.1 Os limites correspondem ao máximo valor desejável a ser observado no sistema de distribuição.
4.3.2 No caso de medições realizadas utilizando-se TPs com conexão do tipo V ou delta aberto, os limites permitidos para o indicador DTT395% deverão corresponder a 50% dos respectivos valores indicados na Tabela 2.
4.3.3 Os acessantes da Rede Básica deverão seguir o determinado nos Procedimentos de Rede ou em regulamentação específica.

[2] PRODIST Módulo 8, Seção 8.1, itens 5.3 a 5.3.2 (p. 17)
Localização: Seção 8.1 – Qualidade do produto › 5 Desequilíbrio de tensão › 5.3 Limites para os indicadores
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
5.3 Limites para os indicadores
5.3.1 Os limites para o indicador de desequilíbrio de tensão estão apresentados na Tabela 4 a seguir:
Tabela 4 – Limites para os desequilíbrios de tensão.
|Indicador|Tensão nominal|
|---|---|
||Vn ≤ 1,0 kV 1 kV < Vn < 230kV|
|FD95%|3,0% 2,0%|
5.3.1.1 Os limites correspondem ao máximo valor desejável a ser observado no sistema de distribuição.
5.3.2 Os acessantes da Rede Básica deverão seguir o determinado nos Procedimentos de Rede ou em regulamentação específica

[3] PRODIST Módulo 8, Seção 8.1, Anexo I (pp. 41-42)
Localização: Seção 8.1 – Qualidade do produto › Anexo I – Faixas de Classificação de Tensões – Tensões de Regime Permanente
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
ANEXO I: Faixas de Classificação de Tensões – Tensões de Regime Permanente
Tabela 1 – Pontos de conexão em Tensão Nominal igual ou superior a 230 kV
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,95TR≤TL≤1,05TR|
|Precária|0,93TR≤TL<0,95TR ou 1,05TR<TL≤1,07TR|
|Crítica|TL<0,93TR ou TL>1,07TR|
|Tabela 2 –Pontos de conexão em Tensão N Tensão de Atendimento (TA)|ominal igual ou superior a 69 kV e inferior a 230 kV Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,95TR≤TL≤1,05TR|
|Precária|0,90TR≤TL<0,95TR ou 1,05TR<TL≤1,07TR|
|Crítica|TL<0,90TR ou TL>1,07TR|
Tabela 3 – Pontos de conexão em Tensão Nominal superior a 1 kV e inferior a 69 kV
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,93TR≤TL≤1,05TR|
|Precária|0,90TR≤TL<0,93TR|
|Crítica|TL<0,90TR ou TL>1,05TR|
Tabela 4 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (220/127)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(202≤TL≤231)/(117≤TL≤133)|
|Precária|(191≤TL<202 ou 231<TL≤233)/ (110≤TL<117 ou 133<TL≤135)|
|Crítica|(TL<191 ou TL>233)/(TL<110 ou TL>135)|
Tabela 5 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (380/220)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(350≤TL≤399)/(202≤TL≤231)|
|Precária|(331≤TL<350 ou 399<TL≤403)/ (191≤TL<202 ou 231<TL≤233)|
|Crítica|(TL<331 ou TL>403)/(TL<191 ou TL>233)|
|---|---|---|---|---|---|
Tabela 6 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (254/127)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(234≤TL≤267)/(117≤TL≤133)|
|Precária|(221≤TL<234 ou 267<TL≤269)/ (110≤TL<117 ou 133<TL≤135)|
|Crítica|(TL<221 ou TL>269)/(TL<110 ou TL>135)|
|Tabela 7 –Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (440/220)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(405≤TL≤462)/(202≤TL≤231)|

[4] PRODIST Módulo 8, Seção 8.1, Anexo I (pp. 41-44)
Localização: Seção 8.1 – Qualidade do produto › Anexo I – Faixas de Classificação de Tensões – Tensões de Regime Permanente
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
ANEXO I: Faixas de Classificação de Tensões – Tensões de Regime Permanente
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Precária|(383≤TL<405 ou 462<TL≤466)/ (191≤TL<202 ou 231<TL≤233)|
|Crítica|(TL<383 ou TL>466)/(TL<191 ou TL>233)|
|Tabela 8 –Pontos de conexão em Ten Tensão de Atendimento (TA)|são Nominal igual ou inferior a 1 kV (208/120) Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(191≤TL≤218)/(110≤TL≤126)|
|Precária|(181≤TL<191 ou 218<TL≤220)/ (104≤TL<110 ou 126<TL≤127)|
|Crítica|(TL<181 ou TL>220)/(TL<104 ou TL>127)|
|Tabela 9–Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (230/115)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(212≤TL≤242)/(106≤TL≤121)|
|Precária|(200≤TL<212) ou (242<TL≤244)/ (100≤TL<106 ou 121<TL≤122)|
|Crítica|(TL<200 ou TL>244)/(TL<100 ou TL>122)|
|Tabela 10–Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (240/120)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(221≤TL≤252)/(110≤TL≤126)|
|Precária|(209≤TL<221 ou 252<TL≤254)/ (104≤TL<110 ou 126<TL≤127)|
|Crítica|(TL<209 ou TL>254)/(TL<104 ou TL>127)|
|---|---|---|---|---|---|
Tabela 11 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (220/110)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(202≤TL≤231)/(101≤TL≤116)|
|Precária|(191≤TL<202 ou 231<TL≤233)/ (96≤TL<101 ou 116<TL≤117)|
|Crítica|(TL<191 ou TL>233)/(TL<96 ou TL>117)|
Tabela 12 – Faixas aplicadas às tensões nominais inferiores a 1 kV para formação das Tabelas 4 a 11
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão Nominal(TN)|
|---|---|
|Adequada|0,92TN≤TL≤1,05TN|
|Precária|0,87TN≤TL<0,92TN ou 1,05TN<TL≤1,06TN|
|Crítica|TL<0,87TN ou TL>1,06TN|
|---|---|---|---|---|---|

[5] PRODIST Módulo 8, Seção 8.1, itens 2.3 a 2.3.2.3 (pp. 7-8)
Localização: Seção 8.1 – Qualidade do produto › 2 Tensão em regime permanente › 2.3 Caracterização dos fenômenos e parâmetros
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
2.3 Caracterização dos fenômenos e parâmetros
2.3.1 Com relação aos valores de referência:
a) os valores de tensão obtidos por medições devem ser comparados à tensão de referência, a qual deve ser a tensão nominal ou a contratada, de acordo com o nível de tensão do ponto de conexão;
b) os valores nominais devem ser fixados em função dos níveis de planejamento do sistema de distribuição de modo que haja compatibilidade com os níveis de projeto dos equipamentos elétricos de uso final;
c) para cada tensão de referência, as leituras a ela associadas classificam-se em três categorias: adequadas, precárias ou críticas, baseando-se no afastamento do valor da tensão de leitura em relação à tensão de referência.
2.3.2 Com relação à regulação das tensões contratadas:
2.3.2.1 Com relação às tensões contratadas pelos acessantes da Rede Básica, devem ser obedecidos os Procedimentos de Rede.
2.3.2.2 Com relação às tensões contratadas entre distribuidoras:
a) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação igual ou superior a 230 kV deverá ser a tensão nominal de operação do sistema no ponto de conexão;
b) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação inferior a 230 kV deverá situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão.
2.3.2.3 Com relação às tensões contratadas junto à distribuidora:
a) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão nominal de operação superior a 1 kV deve situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão e, ainda, coincidir com a tensão nominal de um dos terminais de derivação previamente exigido ou recomendado para o transformador da unidade consumidora;
b) no que se refere ao disposto na alínea “a”, poderá ser contratada tensão intermediária entre os terminais de derivação padronizados, desde que em comum acordo entre as partes;
c) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão igual ou inferior a 1 kV deve ser a tensão nominal do sistema.

[6] PRODIST Módulo 8, Seção 8.1, itens 4 a 4.2.2 (pp. 13-15)
Localização: Seção 8.1 – Qualidade do produto › 4 Distorções harmônicas
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
4 DISTORÇÕES HARMÔNICAS
4.1 Definição
4.1.1 As distorções harmônicas são fenômenos associados a deformações nas formas de onda das tensões e correntes em relação à onda senoidal da frequência fundamental.
4.2 Terminologia
4.2.1 A Tabela 1 sintetiza a terminologia aplicável ao cálculo das distorções harmônicas.
Tabela 1 – Terminologia.
|Identificação da Grandeza|Símbolo|
|---|---|
|Distorção harmônica individual de tensão de ordem h|DITh%|
|Distorção harmônica total de tensão|DTT%|
|Distorção harmônica total de tensão para as componentes pares não múltiplas de 3|DTTP%|
|Distorção harmônica total de tensão para as componentes ímpares não múltiplas de 3|DTTi%|
|Distorção harmônica total de tensão para as componentes múltiplas de 3|DTT3%|
|Tensão harmônica de ordem h|Vh|
|Ordem harmônica|h|
|Ordem harmônica máxima|hmáx|
|Ordem harmônica mínima|hmin|
|Tensão fundamental medida|V1|
|Valor do indicador DTT% que foi superado em apenas 5 % das 1008 leituras válidas|DTT95%|
|Valor do indicador DTTP% que foi superado em apenas 5 % das 1008 leituras válidas|DTTp95%|
|Valor do indicador DTTI% que foi superado em apenas 5 % das 1008 leituras válidas|DTTi95%|
|Valor do indicador DTT3% que foi superado em apenas 5 % das 1008 leituras válidas|DTT395%|
4.2.2 As expressões para o cálculo das grandezas DITh%, DTT%, DTTp%, DTTi% e DTT3% são:
V DIT % = h × 100 h V 1
sendo:
h = ordem harmônica individual.
||max 2 2 1 % _h_ _h_ _h_ _V_ _DTT_ _V_ = = Σ sendo: h = todas as ordens harmônicas de 2 até hmáx. hmáx = conforme a classe A ou S.|100 ×|||
|| % 1 2 2 _V_ _V_ _DTT_ _hp_ _h_ _h_ _p_ Σ = =|100 x|||
sendo:
h = todas as ordens harmônicas pares, não múltiplas de 3 (h = 2, 4, 8, 10, 14, 16, 20, 22, 26, 28, 32, 34, 38, ...).
hp = máxima ordem harmônica par, não múltipla de 3.
hi Σ Vh 2 h = 5 DTTI % = V 1 x 100
sendo:
h = todas as ordens harmônicas ímpares, não múltiplas de 3 (h = 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37,...).
hi = máxima ordem harmônica ímpar, não múltipla de 3.
h 3 Σ Vh 2 h = 3 DTT 3 % = V 1 x 100
sendo:
h = todas as ordens harmônicas múltiplas de 3 (h = 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39,...)
h3 = máxima ordem harmônica múltipla de 3.

Pergunta (repetida): Qual o limite de DTT95% para tensão nominal até 1 kV?
Em termos da norma, a pergunta trata de: DTT95%, distorção harmônica total de tensão, limite, tensão nominal até 1 kV

# q32

Pergunta: Depois de uma reclamação sobre o nível de tensão, em quanto tempo a distribuidora deve comunicar o resultado da medição ao consumidor?
Em termos da norma, a pergunta trata de: reclamação, nível de tensão, medição, prazo, comunicação do resultado ao consumidor

Trechos:

[1] PRODIST Módulo 8, Seção 8.1, item 10.3.1 (pp. 31-32)
Localização: Seção 8.1 – Qualidade do produto
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
10.3.1 Quando da reclamação de acessante que não possua medição permanente, associada à qualidade da tensão de regime permanente no ponto de conexão, a distribuidora deve observar o item 10.2 e:
b) caso seja comprovado na inspeção técnica que a reclamação é improcedente, comunicar ao acessante o resultado da medição de que trata a alínea “a”, no prazo máximo de 15 (quinze) dias a partir da reclamação, devendo informar sobre o direito do acessante de solicitar a medição de 168 horas, o qual deve ser exercido no prazo de 5 (cinco) dias, prestando as informações conforme estabelece a alínea “h” e informando o valor a ser cobrado pelo serviço, caso o resultado da medição não apresente valores nas faixas de tensão precária ou crítica;
|Assunt|o: Qualidade do Produto Seção: 8.1 Revisão: 12 Data de Vigência: 01/01/2021 Página: 32 de 88|
|---|---|
c) comprovada a procedência da reclamação com base na medição instantânea e a impossibilidade da regularização do nível de tensão durante a inspeção técnica, instalar equipamento de medição, no ponto de conexão, para averiguar o nível de tensão de atendimento, devendo apurar os indicadores DRP e DRC conforme definido no item 2.5.1 e prestando as informações conforme estabelece a alínea “h”;
d) quando a distribuidora adotar providências para a regularização dos níveis de tensão durante a inspeção técnica, efetuar medição instantânea no ponto de conexão do valor eficaz de duas leituras, com um intervalo mínimo de 5 (cinco) minutos entre elas, comunicando ao acessante o resultado da medição e as providências tomadas para regularização, no prazo máximo de 15 (quinze) dias a partir da reclamação;
e) caso seja comprovada a regularização a partir da medição de que trata a alínea “d”, informar, no comunicado ao acessante, o seu direito de solicitar a medição de 168 horas, o qual deve ser exercido no prazo de 5 (cinco) dias, prestando as informações estabelecidas na alínea “h” e informando o valor a ser cobrado pelo serviço, caso o resultado da medição não apresente valores nas faixas de tensão precária ou crítica;
f) informar ao acessante, nos comunicados citados nas alíneas “b” e “d”, a data e o horário da medição instantânea, os valores de tensão medidos, as faixas de valores adequados, precários e críticos e, no caso de consumidor, o seu direito de receber uma compensação caso haja violação dos limites de DRP e DRC;

[2] PRODIST Módulo 8, Seção 8.1, item 10.3.2 (p. 35)
Localização: Seção 8.1 – Qualidade do produto
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
10.3.2 Quando da reclamação do acessante que possua a medição permanente, associada à qualidade da tensão de regime permanente no ponto de conexão, a distribuidora deve observar o item 10.2 e também:
a) efetuar inspeção técnica até o ponto de conexão do acessante para avaliar a procedência da reclamação, em dia cuja característica da curva de é equivalente à do dia em que o problema foi verificado, respeitando o horário informado pelo acessante, a qual deve incluir a medição instantânea no ponto de conexão do valor eficaz de duas leituras, com um intervalo mínimo de 5 (cinco) minutos entre elas, e a leitura dos valores de DRP e DRC das últimas quatro medições armazenadas no medidor;
b) caso seja comprovado na inspeção técnica que a reclamação é improcedente, isto é, quando a medição instantânea estiver na faixa adequada e as quatro últimas medições armazenadas no medidor não apresentarem DRP ou DRC acima dos limites, comunicar ao acessante o resultado da medição de que trata a alínea “a”, no prazo máximo de 15 (quinze) dias a partir da reclamação;
c) comprovada a procedência da reclamação com base na medição instantânea ou nas quatro últimas medições armazenadas no medidor, e na impossibilidade da regularização do nível de tensão durante a inspeção técnica, comunicar ao acessante o resultado da medição de que trata a alínea “a”, as providências a serem tomadas pela distribuidora e o prazo estimado para a regularização de tensão, no prazo máximo de 15 (quinze) dias a partir da data da reclamação;
d) quando a distribuidora adotar providências para a regularização do nível de tensão durante a inspeção técnica, efetuar medição instantânea no ponto de conexão do valor eficaz de duas leituras, com um intervalo mínimo de 5 (cinco) minutos entre elas, comunicando ao acessante o resultado da medição e as providências tomadas para regularização, no prazo máximo de 15 (quinze) dias a partir da reclamação;
e) informar ao acessante, nos comunicados citados na alíneas “b”, “c” e “d”, a data e o horário da medição instantânea, os valores de tensão medidos, as faixas de valores adequados, precários e críticos para aquele acessante e, no caso de consumidor, também o seu direito de receber uma compensação caso haja violação dos limites dos indicadores DRP e DRC apurados mensais;

[3] PRODIST Módulo 8, Seção 8.1, itens 10.3.2 a 10.3.3.4 (pp. 35-36)
Localização: Seção 8.1 – Qualidade do produto
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
10.3.2 Quando da reclamação do acessante que possua a medição permanente, associada à qualidade da tensão de regime permanente no ponto de conexão, a distribuidora deve observar o item 10.2 e também:
f) caso o resultado da medição referenciada na alínea "d" apresente valores nas faixas de tensão precária ou crítica, comunicar ao acessante o resultado da medição de que trata a alínea “a”, as providências a serem tomadas pela distribuidora e o prazo estimado para a regularização, no prazo máximo de 15 (quinze) dias a partir da data da reclamação;
g) organizar registros, em arquivos individualizados, das reclamações sobre não-conformidade da qualidade da tensão, incluindo número de protocolo, data da reclamação do acessante, data e horário das medições instantâneas e os valores registrados;
h) deverão ser registrados também os valores apurados de DRP e DRC das últimas quatro medições armazenadas no medidor na data da medição instantânea, providências para a regularização e data de conclusão, data de comunicação ao acessante do resultado da medição e, no caso de consumidor, o valor da compensação e o respectivo mês de pagamento;
10.3.2.1 Os dados de que tratam as alíneas magnético ou ótico, por período mínimo e consulta dos consumidores. “g” e “h” de 5 (cinc deverão o) anos, p estar disponibilizados, ara fins de fiscalização em meio da ANEEL
10.3.3 Procedimentos para regularização
10.3.3.1 Caso as medições de tensão indiquem valor de DRP superior ao DRPlimite, ou valor de DRC superior ao DRClimite, estabelecidos no item 2.6 desta Seção, a distribuidora deve regularizar a tensão de atendimento, sem prejuízo do pagamento de compensação de que trata o item 2.7 e das sanções cabíveis pela fiscalização da ANEEL.
10.3.3.2 A regularização do nível de tensão para o caso de medição permanente será comprovada quando os valores de DRP e DRC mensais de que trata o item 2.5.1.6 forem inferiores aos valores de DRPlimite e DRClimite.
10.3.3.3 A regularização do nível de tensão, para os casos de medição eventual, deve ser comprovada por nova medição, obedecendo ao mesmo período de observação, e o resultado final comunicado, por escrito, ao acessante, no prazo de até 30 (trinta) dias após o término da nova medição.
10.3.3.4 Será considerado como mês da efetiva regularização do nível de tensão, para os casos de medição eventual, aquele correspondente ao término da nova medição e que apresente valores de DRP e DRC inferiores aos valores de DRPlimite e DRClimite.

[4] PRODIST Módulo 8, Seção 8.1, itens 10.3.1 a 10.3.1.1 (pp. 31-33)
Localização: Seção 8.1 – Qualidade do produto
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
10.3.1 Quando da reclamação de acessante que não possua medição permanente, associada à qualidade da tensão de regime permanente no ponto de conexão, a distribuidora deve observar o item 10.2 e:
g) caso o resultado da medição referenciada na alínea "d" apresente valores nas faixas de tensão precária ou crítica, instalar equipamento de medição no ponto de conexão, para averiguar o nível de tensão de atendimento, devendo apurar os indicadores DRP e DRC, conforme definido no item 2.5.1 e prestar as informações conforme estabelece a alínea “h”;
h) informar ao acessante, com antecedência mínima de 48 horas da realização da medição pelo período mínimo de 168 horas, a data e o horário da medição de tensão, seu direito de acompanhar a instalação do equipamento de medição, a faixa de valores adequados para aquela unidade consumidora, o direito do consumidor de receber uma compensação caso haja violação dos limites de DRP e DRC e o prazo de entrega do laudo técnico do resultado da medição, o qual deve ser de 30 (trinta) dias a partir da reclamação, devendo fornecer os resultados completos das medições obtidas;
i) o prazo de 48 horas mencionado na alínea “h” poderá ser reduzido, desde que haja a concordância expressa do acessante;
j) organizar registros, em arquivos individualizados, das reclamações sobre não-conformidade de tensão, incluindo número de protocolo, datas da reclamação do acessante e aviso da distribuidora ao reclamante sobre a realização da medição de tensão, data e horário das medições instantâneas e os valores registrados, período da medição de 168 horas e valores máximo e mínimo das tensões de leitura;
k) deverão ser registrados também o conjunto das leituras efetuadas, inclusive com os intervalos expurgados, os valores apurados de DRP e DRC, o valor do serviço pago pelo acessante, as providências para a regularização e data de conclusão, o período da nova medição, a data de comunicação ao acessante do resultado da apuração, o memorial de cálculo da estimativa de queda de tensão quando da medição fora do ponto de conexão e, no caso de consumidor, o valor da compensação e o respectivo mês de pagamento.
10.3.1.1 Os dados de que tratam as alíneas j e k deverão estar disponibilizados, em meio magnético ou ótico, por período mínimo de 5 (cinco) anos, para fins de fiscalização da ANEEL e consulta dos consumidores.

[5] REN ANEEL nº 1.000/2021, Art. 438 (p. 117)
Localização: Título I – Parte geral › Capítulo XV – Da qualidade do serviço › Seção II – Da Conformidade da Tensão
Art. 438. Ocorrendo problemas relacionados à qualidade da energia elétrica em sua unidade consumidora, o consumidor deve registrar reclamação junto à distribuidora, devendo fornecer, no mínimo, os seguintes elementos:
I - dias da semana e horários prováveis em que o problema foi verificado; e
II - descrição do problema verificado.
§ 1º Nos casos de reclamação efetuada sobre a tensão em regime permanente, a distribuidora, observadas as disposições do Módulo 8 do PRODIST, tem os seguintes prazos, contados da data da reclamação:
I - até 15 dias: para realizar a inspeção técnica no ponto de conexão do consumidor, a medição instantânea do valor eficaz de duas leituras, avaliar a leitura da eventual medição permanente associada à qualidade e:
a) comunicar o resultado ao consumidor, em caso de reclamação improcedente; ou b) regularizar o problema e informar as providências de regularização; ou c) quando existir medição permanente associada à qualidade e a reclamação for procedente, sem possibilidade de regularização durante a inspeção, informar as providências e os prazos para a regularização;
II - até 30 dias: para realizar a medição pelo período de 168 horas e entregar ao consumidor o laudo técnico do resultado, caso não exista medição permanente associada à qualidade e o problema não tenha sido regularizado ou o consumidor solicite a medição.
§ 2º Caso não exista medição permanente associada à qualidade e a distribuidora concluir pela improcedência da reclamação após a inspeção técnica ou regularizar o problema no prazo do inciso I do § 1º, o consumidor deve ser informado que:
I - dispõe do prazo de até 5 dias para solicitar a realização de medição de 168 horas; e
II - a medição do inciso I será cobrada caso o resultado não apresente valores nas faixas de tensão precária ou crítica.
§ 3º O consumidor tem o direito de acompanhar a instalação do equipamento para a medição de tensão, devendo ser informado pela distribuidora da data e horário com antecedência de pelo menos 48 horas, ou em prazo menor se houver concordância expressa.
§ 4º Caso a medição confirme que a tensão não está adequada, a distribuidora deve adotar as providências corretivas necessárias e compensar o consumidor até a regularização.

[6] PRODIST Módulo 8, Seção 8.1, itens 10.3.3.5 a 10.4.1 (pp. 36-37)
Localização: Seção 8.1 – Qualidade do produto
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
10.3.3.5 Quando a regularização do nível de tensão ocorrer no mesmo mês em que foi constatada a violação, para os casos de medição eventual, o consumidor fará jus à compensação de que trata o item 2.7, referente a este mês, para a qual deverão ser considerados os indicadores DRP e DRC obtidos da medição que constatou a violação.
10.3.3.6 Caso as reclamações tenham a mesma abrangência geoelétrica, sejam reincidentes e não transgridam os limites, a distribuidora deve observar ao disposto no item 10.4.2 desta Seção e, em seguida, atuar de formar a solucionar ou mitigar a causa do problema.
10.4 Distorções harmônicas, desequilíbrios de tensão, flutuação de tensão e variações de tensão de curta duração.
10.4.1 Quando da reclamação do acessante, associada às distorções harmônicas e/ou ao desequilíbrio de tensão e/ou à flutuação de tensão e/ou VTCD no ponto de conexão, a distribuidora deve observar o item 10.2 e:
a) identificar as possíveis ocorrências no sistema elétrico que possam ter relação com o objeto da reclamação, analisando: i. a reclamação com base nas informações prestadas pelo acessante;
ii. as informações disponíveis do sistema de distribuição;
iii. os registros das medições, caso o acessante possua medição permanente; e iv. outras informações disponíveis;
b) caso não seja identificada relação de que trata a alínea “a”, continuar a investigação da causa que deu origem à reclamação de forma a avaliar se é interna às instalações do acessante, podendo realizar as seguintes análises:
i. inspeção da rede de distribuição e do ponto de conexão;
ii. verificação da conformidade da instalação do acessante com o parecer de acesso, estudos e projetos aprovados;
iii. visita ao acessante e reunião com os responsáveis;
c) caso seja identificada a relação de que trata a alínea “a” ou a causa interna de que trata a alínea “b”, continuar o processo conforme alíneas “e” e “f” e comunicar ao acessante o seu direito de solicitar medição conforme alínea “g” e o valor a ser cobrado pelo serviço;
d) caso não seja identificada a causa do problema, a distribuidora realizará instalação de equipamento de medição no ponto de conexão, conforme alínea “g”;

Pergunta (repetida): Depois de uma reclamação sobre o nível de tensão, em quanto tempo a distribuidora deve comunicar o resultado da medição ao consumidor?
Em termos da norma, a pergunta trata de: reclamação, nível de tensão, medição, prazo, comunicação do resultado ao consumidor

# q36

Pergunta: Com quantos dias de antecedência um consumidor do subgrupo A4 deve pedir a redução da demanda contratada?
Em termos da norma, a pergunta trata de: redução da demanda contratada, antecedência, subgrupo A4, solicitação

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 155 (p. 51)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção III – Das Alterações Contratuais
Art. 155. A distribuidora deve atender à solicitação de redução da demanda contratada, desde que formalizada com antecedência de pelo menos:
I - 90 dias: para o consumidor do subgrupo AS ou A4; ou
II - 180 dias: para os demais usuários.
§ 1º É vedada mais de uma redução de demanda em um período de 12 meses.
§ 2º O disposto neste artigo não se aplica no caso de implementação das medidas de eficiência energéticas dispostas nos art. 134 ao art. 137.
§ 3º A central geradora que se enquadrar no §6º do art. 149 poderá reduzir a demanda de injeção sem observar o limite de 5% a cada período de 12 meses na primeira solicitação de redução após a conexão do SAE colocalizado, não se aplicando neste caso as cobranças por encerramento contratual antecipado dispostas no art. 142. (Redação acrescida pela Resolução Normativa nº 1162/2026)

[2] REN ANEEL nº 1.000/2021, Art. 314 (p. 89)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção XI – Do Período de Testes e Ajustes
Art. 314. O consumidor pode solicitar:
I - durante o período de testes: novos acréscimos de demanda; e
II - ao final do período de testes: redução de até 50% da demanda adicional ou inicial contratada, desde que resulte, nos casos de acréscimo, em um montante maior que 105% da demanda contratada anteriormente.

[3] REN ANEEL nº 1.000/2021, Art. 149 (§§ 5º a 6º) (p. 50)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção II – Da Contratação
Art. 149. A demanda contratada por central geradora deve ser o valor por ela declarado de sua máxima potência injetável no sistema, a qual deve ter valor maior ou igual à diferença entre a potência instalada e a carga própria.
§ 5º O desconto de potência para fins de contratação de demanda de injeção em central geradora com SAE colocalizado, de que trata o inciso I do §4º, deve ser limitado a 30% da máxima potência injetável no sistema pela central geradora, considerada a configuração sem o sistema de armazenamento, nos termos do caput deste artigo.(Redação acrescida pela Resolução Normativa nº 1162/2026)
§ 6º Caso o desconto de potência para fins de contratação de demanda de injeção em central geradora com SAE colocalizado, de que trata o inciso I do §4º, passe a ser aplicado em central geradora com CUSD existente, a redução da demanda contratada de injeção deve ser limitada a 5% da máxima potência injetável no sistema pela central geradora, considerada a configuração sem o sistema de armazenamento, a cada período de 12 meses, sem prejuízo da observância cumulativa do limite estabelecido no §5º, e respeitado o prazo de antecedência bem como as regras previstas no art. 155. (Redação acrescida pela Resolução Normativa nº 1162/2026)

[4] REN ANEEL nº 1.000/2021, Art. 142 (caput a § 1º) (p. 46)
Localização: Título I – Parte geral › Capítulo III – Dos contratos - disposições gerais › Seção VII – Do Encerramento Contratual
Art. 142. O encerramento contratual antecipado implica cobrança dos seguintes valores:
I - no caso do CUSD:
a) o correspondente aos faturamentos da demanda contratada para os postos tarifários de ponta e fora de ponta subsequentes à data prevista para o encerramento, limitado a 3 meses para os subgrupos AS ou A4 e 6 meses para os demais; e b) o correspondente ao faturamento do montante mínimo disposto no art. 148 pelos meses que faltam para o término da vigência do contrato além do período cobrado na alínea "a" do inciso I, sendo que para a modalidade tarifária horária azul a cobrança deve ser realizada apenas para o posto tarifário fora de ponta;
II - no caso do CCER com vigência por prazo determinado, o valor correspondente ao faturamento dos meses que faltam para o término da vigência do contrato, limitado a 12 meses, deve ser calculado considerando a tarifa de energia e a bandeira tarifária vigentes na data de solicitação do encerramento, e os seguintes valores:
a) montantes médios contratados, para o consumidor livre e especial;
b) média dos consumos de energia elétrica disponíveis anteriores ao encerramento, limitada aos 12 últimos ciclos, para os demais consumidores. (Redação dada pela Resolução Normativa nº 1081/2023)
III - no caso do CCER com vigência por prazo indeterminado, o valor correspondente ao faturamento de 6 meses deve ser calculado considerando a tarifa de energia e a bandeira tarifária vigentes na data de solicitação do encerramento, e os valores de que tratam as alíneas do inciso II. (Redação acrescida pela Resolução Normativa nº 1081/2023)
IV - no caso do CCER para fins de migração ao ACL, de que trata o art. 166:
a) nenhuma cobrança deve ser realizada no caso de migração na modalidade regular; e
b) em caso de migração na modalidade antecipada, o valor correspondente ao faturamento dos meses que faltam para o prazo regular de migração deve ser calculado considerando a média dos 12 últimos consumos de energia elétrica disponíveis anteriores ao encerramento e a tarifa de energia e a bandeira tarifária vigentes por ocasião da migração. (Redação acrescida pela Resolução Normativa nº 1174/2026)
§ 1º Para unidade consumidora do grupo A optante por tarifa do grupo B, a cobrança do inciso I é definida pelo faturamento dos meses que faltam para o término da vigência do contrato, devendo ser calculada considerando:

[5] REN ANEEL nº 1.000/2021, Art. 147 (p. 49)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção I – Das Cláusulas Gerais
Art. 147. O CUSD deve conter disposição sobre a obrigação do consumidor ressarcir à distribuidora os investimentos realizados e não amortizados relativos ao cálculo do encargo de responsabilidade da distribuidora, observadas as seguintes disposições:
I - encerramento do contrato: a distribuidora deve aplicar o art. 143; ou
II - redução da demanda contratada: nos primeiros 5 anos da vigência ou da alteração do contrato, contados a partir dos investimentos realizados, a distribuidora deve calcular o ressarcimento conforme disposições a seguir:
a) devem ser utilizados os componentes homologados em vigor à época do cálculo inicial do encargo de responsabilidade da distribuidora;
b) no recálculo do encargo de responsabilidade da distribuidora deve ser feita a média ponderada, considerando o período de vida útil utilizado no cálculo original, das demandas efetivamente faturadas, incluindo as demandas complementares, e as novas demandas contratadas;
c) o valor a ser pago será a diferença, se positiva, da participação financeira recalculada e a participação financeira paga à época pelo consumidor, devendo o valor ser atualizado pelo Índice Nacional de Preços ao Consumidor Amplo - IPCA;
d) os ressarcimentos que já tenham sido pagos por outras reduções de demanda devem ser atualizados pelo IPCA e descontados do ressarcimento a ser pago; e
e) a cobrança do ressarcimento deve ser realizada em fatura subsequente à redução de demanda.
Parágrafo único. A distribuidora deve disponibilizar ao consumidor, juntamente com a fatura de cobrança, a memória de cálculo do ressarcimento cobrado.

[6] REN ANEEL nº 1.000/2021, Art. 2º (incisos XXIII a XXIX) (pp. 2-4)
Localização: Título I – Parte geral › Capítulo I – Das disposições gerais › Seção II – Das Definições
Art. 2º Para os fins e efeitos desta Resolução , são adotadas as seguintes definições:
XXIII - grupo A: grupamento composto de unidades consumidoras com conexão em tensão maior ou igual a 2,3 kV, ou atendidas a partir de sistema subterrâneo de distribuição em tensão menor que 2,3 kV, e subdividido nos seguintes subgrupos:
a) subgrupo A1: tensão de conexão maior ou igual a 230 kV;
b) subgrupo A2: tensão de conexão maior ou igual a 88 kV e menor ou igual a 138 kV;
c) subgrupo A3: tensão de conexão igual a 69 kV;
d) subgrupo A3a: tensão de conexão maior ou igual a 30 kV e menor ou igual a 44 kV;
e) subgrupo A4: tensão de conexão maior ou igual a 2,3 kV e menor ou igual a 25 kV; e
f) subgrupo AS: tensão de conexão menor que 2,3 kV, a partir de sistema subterrâneo de distribuição;
XXIV - grupo B: grupamento composto de unidades consumidoras com conexão em tensão menor que 2,3 kV e subdividido nos seguintes subgrupos:
a) subgrupo B1: residencial;
b) subgrupo B2: rural;
c) subgrupo B3: demais classes; e
d) subgrupo B4: Iluminação Pública;
XXV - importador: agente titular de autorização federal para importar energia elétrica;
XXVI - infraestrutura local: infraestrutura necessária à administração e operação da central geradora ou SAE autônomo, tais como sistemas e edificações diversos (almoxarifado, oficinas, iluminação externa etc.), não incluindo serviços auxiliares; (Redação dada pela Resolução Normativa nº 1162/2026)
XXVII - inspeção: fiscalização posterior à conexão para verificar a adequação aos padrões técnicos e de segurança da distribuidora, o funcionamento do sistema de medição e a confirmação dos dados cadastrais;
XXVIII - instalações de interesse restrito: instalações de armazenador autônomo, central geradora, exportador ou importador de energia, que tenham a finalidade de interligação até o ponto de conexão, podendo ser denominadas de instalações de uso exclusivo; (Redação dada pela Resolução Normativa nº 1162/2026)
XXIX - medição: processo realizado por equipamento que possibilite a quantificação e o registro de grandezas elétricas associadas ao consumo ou injeção de energia elétrica e à potência ativa ou reativa, caso aplicável; (Redação dada pela Resolução Normativa nº 1162/2026)

Pergunta (repetida): Com quantos dias de antecedência um consumidor do subgrupo A4 deve pedir a redução da demanda contratada?
Em termos da norma, a pergunta trata de: redução da demanda contratada, antecedência, subgrupo A4, solicitação

# q37

Pergunta: Qual a antecedência mínima para um consumidor ligado em 69 kV pedir redução da demanda contratada?
Em termos da norma, a pergunta trata de: redução da demanda contratada, antecedência, demais usuários, tensão de conexão

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 155 (p. 51)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção III – Das Alterações Contratuais
Art. 155. A distribuidora deve atender à solicitação de redução da demanda contratada, desde que formalizada com antecedência de pelo menos:
I - 90 dias: para o consumidor do subgrupo AS ou A4; ou
II - 180 dias: para os demais usuários.
§ 1º É vedada mais de uma redução de demanda em um período de 12 meses.
§ 2º O disposto neste artigo não se aplica no caso de implementação das medidas de eficiência energéticas dispostas nos art. 134 ao art. 137.
§ 3º A central geradora que se enquadrar no §6º do art. 149 poderá reduzir a demanda de injeção sem observar o limite de 5% a cada período de 12 meses na primeira solicitação de redução após a conexão do SAE colocalizado, não se aplicando neste caso as cobranças por encerramento contratual antecipado dispostas no art. 142. (Redação acrescida pela Resolução Normativa nº 1162/2026)

[2] PRODIST Módulo 8, Seção 8.2, itens 5.6.3.5.3 a 5.7.1 (p. 57)
Localização: Seção 8.2 – Qualidade do serviço
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
5.6.3.5.3 Admite-se diferença entre os valores registrados pela medição permanente e os valores dos indicadores efetivamente apurados se ocorrer uma das situações previstas no item 5.6.3.1. A razão da divergência deve ser justificada ao consumidor no momento da apresentação da apuração.
5.6.3.6 Nas unidades consumidoras em que não houver sistema de medição permanente, os registros de início e término da interrupção devem corresponder às informações mais precisas dentre todas aquelas disponíveis na distribuidora, considerando, inclusive, as medições permanentes de outras unidades consumidoras.
5.7 Aviso de interrupções.
5.7.1 A distribuidora deverá avisar a todos os consumidores e centrais geradoras da respectiva área de concessão ou permissão sobre as interrupções programadas, informando a data da interrupção e o horário de início e término, observando os seguintes procedimentos:
a) unidades consumidoras e centrais geradoras atendidas em tensão superior a 1 kV e inferior a 230 kV, com demanda contratada igual ou superior a 500 kW: os consumidores e centrais geradoras deverão receber o aviso por meio de documento escrito e personalizado, com antecedência mínima de 5 (cinco) dias úteis em relação à data da interrupção;
b) unidades consumidoras atendidas em tensão inferior a 69kV que prestem serviço essencial: os consumidores deverão receber o aviso por meio de documento escrito e personalizado, com antecedência mínima de 5 (cinco) dias úteis em relação à data da interrupção;
c) unidades consumidoras atendidas em tensão superior a 1 kV e inferior a 230 kV com demanda contratada inferior a 500 kW e unidades consumidoras atendidas em tensão igual ou inferior a 1 kV e que exerçam atividade comercial ou industrial: os consumidores deverão receber o aviso por meio de documento escrito e personalizado, com antecedência mínima de 3 (três) dias úteis em relação à data da interrupção, desde que providenciem o cadastro na distribuidora para receberem esse tipo de serviço;
d) outras unidades consumidoras e centrais geradoras: deverão ser avisados por meios eficazes de comunicação de massa, informando a abrangência geográfica ou, a critério da distribuidora, por meio de documento escrito e personalizado, com antecedência mínima de 72 (setenta e duas) horas em relação ao horário de início da interrupção.

[3] REN ANEEL nº 1.000/2021, Art. 91 (p. 31)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção XIV – Da Vistoria e Instalação da Medição
Art. 91. A distribuidora deve realizar a vistoria e a instalação dos equipamentos de medição nas instalações do consumidor e demais usuários nos seguintes prazos:
I - em até 5 dias úteis: para conexão em tensão menor que 2,3 kV;
II - em até 10 dias úteis: para conexão em tensão maior ou igual a 2,3 kV e menor que 69 kV; e
III - em até 15 dias úteis: para conexão em tensão maior ou igual a 69 kV.
Parágrafo único. A contagem dos prazos dispostos nos incisos do caput inicia automaticamente no primeiro dia útil subsequente a partir da:
I - conclusão da análise pela distribuidora que a conexão, sem microgeração ou minigeração distribuída, pode ser atendida em tensão menor que 2,3 kV e apenas com a instalação de ramal de conexão, conforme §1º do art. 64;
II - no caso de não serem necessárias obras para realização da conexão e não se enquadrar no inciso I:
a) aprovação do orçamento de conexão, se não há contratos e/ou documentos para serem assinados ou devolvidos; ou b) devolução dos contratos e/ou demais documentos assinados;
III - conclusão da obra pela distribuidora para atendimento ao pedido de conexão, conforme art. 88, ou do comissionamento da obra executada pelo consumidor e demais usuários, conforme art. 112; ou
IV - nova solicitação da vistoria em caso de reprovação de vistoria anterior;
V - solicitação da vistoria em caso de opção na solicitação de conexão, conforme art. 68. (Redação acrescida pela Resolução Normativa nº 1059/2023)

[4] REN ANEEL nº 1.000/2021, Art. 23 (caput a § 2º) (p. 11)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção II – Da Tensão de Conexão
Art. 23. A distribuidora deve definir o grupo e o nível de tensão de conexão ao sistema elétrico, observados os critérios a seguir:
I - para unidade consumidora:
a) Grupo B, com tensão menor que 2,3 kV em rede aérea: se a carga e a potência de geração instalada na unidade consumidora forem iguais ou menores que 75 kW;
b) Grupo B, com tensão menor que 2,3 kV em sistema subterrâneo: até o limite de potência instalada, conforme padrão de atendimento da distribuidora, observado o direito de opção para o subgrupo AS do Grupo A disposto no § 3º;
c) Grupo A, com tensão maior ou igual a 2,3 kV e menor que 69 kV: se a carga ou a potência instalada de geração na unidade consumidora forem maiores que 75 kW e a maior demanda a ser contratada for menor ou igual a 2.500 kW; e
d) Grupo A, com tensão maior ou igual a 69 kV: se a maior demanda a ser contratada for maior que 2.500 kW;
II - para central geradora, preservada a confiabilidade e a segurança operativa do sistema elétrico, devem ser observadas as seguintes faixas de tensão de conexão:
a) potência instalada menor ou igual a 75 kW: tensão menor que 2,3 kV;
b) potência instalada maior que 75 kW e menor ou igual a 500 kW: tensão menor que 2,3 kV ou tensão maior ou igual a 2,3 kV e menor que a 69 kV;
c) potência instalada maior que 500 kW e menor ou igual a 30 MW: tensão maior ou igual a 2,3 kV; e
d) potência instalada maior que 30 MW: tensão maior ou igual a 69 kV;
III - para demais usuários: definido a partir do estudo realizado pela distribuidora, considerando as características técnicas da rede e a disponibilidade necessária.
§ 1º Unidade consumidora com carga e/ou geração maior que 50 kW e menor ou igual a 75 kW pode ser enquadrada no Grupo A, desde que tenha potencial de prejudicar a prestação do serviço a outros consumidores e demais usuários, e seja justificado no estudo da distribuidora. (Redação dada pela Resolução Normativa nº 1059/2023)
§ 2º Instalações de uso coletivo em edificações de múltiplas unidades consumidoras e que possuam carga maior que 75 kW podem ser enquadradas no Grupo B, desde que satisfeitas as seguintes condições:
I - mais que 50% das unidades da edificação se enquadrem no Grupo B;

[5] REN ANEEL nº 1.000/2021, Art. 149 (§§ 5º a 6º) (p. 50)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção II – Da Contratação
Art. 149. A demanda contratada por central geradora deve ser o valor por ela declarado de sua máxima potência injetável no sistema, a qual deve ter valor maior ou igual à diferença entre a potência instalada e a carga própria.
§ 5º O desconto de potência para fins de contratação de demanda de injeção em central geradora com SAE colocalizado, de que trata o inciso I do §4º, deve ser limitado a 30% da máxima potência injetável no sistema pela central geradora, considerada a configuração sem o sistema de armazenamento, nos termos do caput deste artigo.(Redação acrescida pela Resolução Normativa nº 1162/2026)
§ 6º Caso o desconto de potência para fins de contratação de demanda de injeção em central geradora com SAE colocalizado, de que trata o inciso I do §4º, passe a ser aplicado em central geradora com CUSD existente, a redução da demanda contratada de injeção deve ser limitada a 5% da máxima potência injetável no sistema pela central geradora, considerada a configuração sem o sistema de armazenamento, a cada período de 12 meses, sem prejuízo da observância cumulativa do limite estabelecido no §5º, e respeitado o prazo de antecedência bem como as regras previstas no art. 155. (Redação acrescida pela Resolução Normativa nº 1162/2026)

[6] PRODIST Módulo 8, Seção 8.1, itens 2.3 a 2.3.2.3 (pp. 7-8)
Localização: Seção 8.1 – Qualidade do produto › 2 Tensão em regime permanente › 2.3 Caracterização dos fenômenos e parâmetros
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
2.3 Caracterização dos fenômenos e parâmetros
2.3.1 Com relação aos valores de referência:
a) os valores de tensão obtidos por medições devem ser comparados à tensão de referência, a qual deve ser a tensão nominal ou a contratada, de acordo com o nível de tensão do ponto de conexão;
b) os valores nominais devem ser fixados em função dos níveis de planejamento do sistema de distribuição de modo que haja compatibilidade com os níveis de projeto dos equipamentos elétricos de uso final;
c) para cada tensão de referência, as leituras a ela associadas classificam-se em três categorias: adequadas, precárias ou críticas, baseando-se no afastamento do valor da tensão de leitura em relação à tensão de referência.
2.3.2 Com relação à regulação das tensões contratadas:
2.3.2.1 Com relação às tensões contratadas pelos acessantes da Rede Básica, devem ser obedecidos os Procedimentos de Rede.
2.3.2.2 Com relação às tensões contratadas entre distribuidoras:
a) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação igual ou superior a 230 kV deverá ser a tensão nominal de operação do sistema no ponto de conexão;
b) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação inferior a 230 kV deverá situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão.
2.3.2.3 Com relação às tensões contratadas junto à distribuidora:
a) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão nominal de operação superior a 1 kV deve situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão e, ainda, coincidir com a tensão nominal de um dos terminais de derivação previamente exigido ou recomendado para o transformador da unidade consumidora;
b) no que se refere ao disposto na alínea “a”, poderá ser contratada tensão intermediária entre os terminais de derivação padronizados, desde que em comum acordo entre as partes;
c) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão igual ou inferior a 1 kV deve ser a tensão nominal do sistema.

Pergunta (repetida): Qual a antecedência mínima para um consumidor ligado em 69 kV pedir redução da demanda contratada?
Em termos da norma, a pergunta trata de: redução da demanda contratada, antecedência, demais usuários, tensão de conexão

# q38

Pergunta: Posso reduzir a demanda contratada duas vezes no mesmo ano?
Em termos da norma, a pergunta trata de: redução da demanda contratada, período de 12 meses, vedação

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 155 (p. 51)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção III – Das Alterações Contratuais
Art. 155. A distribuidora deve atender à solicitação de redução da demanda contratada, desde que formalizada com antecedência de pelo menos:
I - 90 dias: para o consumidor do subgrupo AS ou A4; ou
II - 180 dias: para os demais usuários.
§ 1º É vedada mais de uma redução de demanda em um período de 12 meses.
§ 2º O disposto neste artigo não se aplica no caso de implementação das medidas de eficiência energéticas dispostas nos art. 134 ao art. 137.
§ 3º A central geradora que se enquadrar no §6º do art. 149 poderá reduzir a demanda de injeção sem observar o limite de 5% a cada período de 12 meses na primeira solicitação de redução após a conexão do SAE colocalizado, não se aplicando neste caso as cobranças por encerramento contratual antecipado dispostas no art. 142. (Redação acrescida pela Resolução Normativa nº 1162/2026)

[2] REN ANEEL nº 1.000/2021, Art. 314 (p. 89)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção XI – Do Período de Testes e Ajustes
Art. 314. O consumidor pode solicitar:
I - durante o período de testes: novos acréscimos de demanda; e
II - ao final do período de testes: redução de até 50% da demanda adicional ou inicial contratada, desde que resulte, nos casos de acréscimo, em um montante maior que 105% da demanda contratada anteriormente.

[3] REN ANEEL nº 1.000/2021, Art. 149 (§§ 5º a 6º) (p. 50)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção II – Da Contratação
Art. 149. A demanda contratada por central geradora deve ser o valor por ela declarado de sua máxima potência injetável no sistema, a qual deve ter valor maior ou igual à diferença entre a potência instalada e a carga própria.
§ 5º O desconto de potência para fins de contratação de demanda de injeção em central geradora com SAE colocalizado, de que trata o inciso I do §4º, deve ser limitado a 30% da máxima potência injetável no sistema pela central geradora, considerada a configuração sem o sistema de armazenamento, nos termos do caput deste artigo.(Redação acrescida pela Resolução Normativa nº 1162/2026)
§ 6º Caso o desconto de potência para fins de contratação de demanda de injeção em central geradora com SAE colocalizado, de que trata o inciso I do §4º, passe a ser aplicado em central geradora com CUSD existente, a redução da demanda contratada de injeção deve ser limitada a 5% da máxima potência injetável no sistema pela central geradora, considerada a configuração sem o sistema de armazenamento, a cada período de 12 meses, sem prejuízo da observância cumulativa do limite estabelecido no §5º, e respeitado o prazo de antecedência bem como as regras previstas no art. 155. (Redação acrescida pela Resolução Normativa nº 1162/2026)

[4] REN ANEEL nº 1.000/2021, Art. 147 (p. 49)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção I – Das Cláusulas Gerais
Art. 147. O CUSD deve conter disposição sobre a obrigação do consumidor ressarcir à distribuidora os investimentos realizados e não amortizados relativos ao cálculo do encargo de responsabilidade da distribuidora, observadas as seguintes disposições:
I - encerramento do contrato: a distribuidora deve aplicar o art. 143; ou
II - redução da demanda contratada: nos primeiros 5 anos da vigência ou da alteração do contrato, contados a partir dos investimentos realizados, a distribuidora deve calcular o ressarcimento conforme disposições a seguir:
a) devem ser utilizados os componentes homologados em vigor à época do cálculo inicial do encargo de responsabilidade da distribuidora;
b) no recálculo do encargo de responsabilidade da distribuidora deve ser feita a média ponderada, considerando o período de vida útil utilizado no cálculo original, das demandas efetivamente faturadas, incluindo as demandas complementares, e as novas demandas contratadas;
c) o valor a ser pago será a diferença, se positiva, da participação financeira recalculada e a participação financeira paga à época pelo consumidor, devendo o valor ser atualizado pelo Índice Nacional de Preços ao Consumidor Amplo - IPCA;
d) os ressarcimentos que já tenham sido pagos por outras reduções de demanda devem ser atualizados pelo IPCA e descontados do ressarcimento a ser pago; e
e) a cobrança do ressarcimento deve ser realizada em fatura subsequente à redução de demanda.
Parágrafo único. A distribuidora deve disponibilizar ao consumidor, juntamente com a fatura de cobrança, a memória de cálculo do ressarcimento cobrado.

[5] REN ANEEL nº 1.000/2021, Art. 142 (caput a § 1º) (p. 46)
Localização: Título I – Parte geral › Capítulo III – Dos contratos - disposições gerais › Seção VII – Do Encerramento Contratual
Art. 142. O encerramento contratual antecipado implica cobrança dos seguintes valores:
I - no caso do CUSD:
a) o correspondente aos faturamentos da demanda contratada para os postos tarifários de ponta e fora de ponta subsequentes à data prevista para o encerramento, limitado a 3 meses para os subgrupos AS ou A4 e 6 meses para os demais; e b) o correspondente ao faturamento do montante mínimo disposto no art. 148 pelos meses que faltam para o término da vigência do contrato além do período cobrado na alínea "a" do inciso I, sendo que para a modalidade tarifária horária azul a cobrança deve ser realizada apenas para o posto tarifário fora de ponta;
II - no caso do CCER com vigência por prazo determinado, o valor correspondente ao faturamento dos meses que faltam para o término da vigência do contrato, limitado a 12 meses, deve ser calculado considerando a tarifa de energia e a bandeira tarifária vigentes na data de solicitação do encerramento, e os seguintes valores:
a) montantes médios contratados, para o consumidor livre e especial;
b) média dos consumos de energia elétrica disponíveis anteriores ao encerramento, limitada aos 12 últimos ciclos, para os demais consumidores. (Redação dada pela Resolução Normativa nº 1081/2023)
III - no caso do CCER com vigência por prazo indeterminado, o valor correspondente ao faturamento de 6 meses deve ser calculado considerando a tarifa de energia e a bandeira tarifária vigentes na data de solicitação do encerramento, e os valores de que tratam as alíneas do inciso II. (Redação acrescida pela Resolução Normativa nº 1081/2023)
IV - no caso do CCER para fins de migração ao ACL, de que trata o art. 166:
a) nenhuma cobrança deve ser realizada no caso de migração na modalidade regular; e
b) em caso de migração na modalidade antecipada, o valor correspondente ao faturamento dos meses que faltam para o prazo regular de migração deve ser calculado considerando a média dos 12 últimos consumos de energia elétrica disponíveis anteriores ao encerramento e a tarifa de energia e a bandeira tarifária vigentes por ocasião da migração. (Redação acrescida pela Resolução Normativa nº 1174/2026)
§ 1º Para unidade consumidora do grupo A optante por tarifa do grupo B, a cobrança do inciso I é definida pelo faturamento dos meses que faltam para o término da vigência do contrato, devendo ser calculada considerando:

[6] REN ANEEL nº 1.000/2021, Art. 148 (pp. 49-50)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção II – Da Contratação
Art. 148. A contratação da demanda por consumidor deve observar, em pelo menos um dos postos tarifários, os seguintes valores mínimos:
I - (Revogado pela Resolução Normativa nº 1174/2026)
II - para consumidor especial: 500 kW; e
III - para os demais consumidores do grupo A, inclusive cada unidade consumidora que integre comunhão de interesses de fato ou de direito de consumidores especiais e outros usuários: 30 kW.
§ 1º A contratação de demanda não se aplica à unidade consumidora do grupo A que opta pela aplicação de tarifas do grupo B.
§ 2º Para unidade consumidora com microgeração ou minigeração distribuída, deve ser observado o disposto no Capítulo XI do Título II. (Redação dada pela Resolução Normativa nº 1059/2023)
§ 3º No caso de unidade consumidora com SAE colocalizado, sem microgeração e minigeração distribuída, não é permitida a injeção de potência na rede, devendo a demanda contratada de injeção ser definida como zero. (Redação acrescida pela Resolução Normativa nº
1162/2026)

Pergunta (repetida): Posso reduzir a demanda contratada duas vezes no mesmo ano?
Em termos da norma, a pergunta trata de: redução da demanda contratada, período de 12 meses, vedação

# q39

Pergunta: A partir de quantos por cento acima da demanda contratada o consumidor paga ultrapassagem?
Em termos da norma, a pergunta trata de: ultrapassagem, demanda medida, demanda contratada, percentual

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 301 (§§ 4º a 7º) (p. 86)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VII – Da Ultrapassagem
Art. 301. A distribuidora deve adicionar ao faturamento regular a cobrança pela ultrapassagem se a demanda medida exceder os seguintes valores em relação à contratada:
§ 4º Além da cobrança prevista neste artigo, caso a ultrapassagem possa causar distúrbios e/ou danos ao sistema elétrico de distribuição, a distribuidora pode aplicar o art. 44, exigindo a instalação de sistemas que impossibilitem esta ultrapassagem, como o Sistema Elétrico de Proteção - SEP. (Redação acrescida pela Resolução Normativa nº 1162/2026)
§ 5º Em caso de ultrapassagem da demanda de injeção em central geradora com armazenamento colocalizado que esteja sujeita a despachos centralizados de potência pelo ONS ou pela distribuidora, decorrente do atendimento a uma ordem de despacho do operador, não caberá aplicação de excludente de responsabilidade sobre a parcela de ultrapassagem ocorrida na faixa de potência relacionada ao desconto da potência de carga do SAE colocalizado para fins de contratação de demanda de injeção, de que trata o inciso I do §4º do art. 149. (Redação acrescida pela Resolução Normativa nº 1162/2026)
§ 6º Para fins de avaliação da ultrapassagem, deve ser considerado valor zero para a demanda contratada de consumo ou injeção, caso não haja demanda contratada pelo usuário no respectivo sentido de uso. (Redação acrescida pela Resolução Normativa nº 1162/2026)
§ 7º A ultrapassagem da demanda de consumo para o SAE autônomo que se submeta, voluntariamente, a despacho integral de potência pelo Operador Nacional do Sistema Elétrico - ONS, nos termos do previsto no parágrafo único do art. 149-A equivale à parcela de demanda de consumo que ocorra em desacordo com o estabelecido no despacho do ONS. (Redação acrescida pela Resolução Normativa nº 1162/2026)

[2] REN ANEEL nº 1.000/2021, Art. 301 (caput a § 3º) (p. 86)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VII – Da Ultrapassagem
Art. 301. A distribuidora deve adicionar ao faturamento regular a cobrança pela ultrapassagem se a demanda medida exceder os seguintes valores em relação à contratada:
I - 1%: para armazenador autônomo, exportador ou importador e para demanda contratada de injeção de consumidor e de gerador; (Redação dada pela Resolução Normativa nº 1162/2026)
II - 5%: para demanda contratada de consumo de consumidor e de gerador; e (Redação dada pela Resolução Normativa nº 1059/2023)
III - 10%: para outra distribuidora conectada.
§ 1º A cobrança pela ultrapassagem deve ser calculada por:
em que:
CULTRAPASSAGEM(p) = valor correspondente à cobrança pela demanda excedente, por posto tarifário "p", caso aplicável, em Reais (R$); DAM (p) = demanda de potência ativa medida, em cada posto tarifário "p" no período de faturamento, caso aplicável, em quilowatt (kW); DAC (p) = demanda de potência ativa contratada, por posto tarifário "p" no período de faturamento, caso aplicável, em quilowatt (kW); VRDULT (p) = valor de referência de ultrapassagem, equivalente às tarifas de demanda de potência aplicáveis aos subgrupos do grupo A ou as TUSD-Consumidores-Livres; e p = posto tarifário ponta ou fora de ponta para as modalidades tarifárias horárias.
§ 2º Não se aplica a cobrança pela ultrapassagem à unidade consumidora da subclasse tração elétrica, de responsabilidade de um mesmo consumidor e que opere eletricamente interligada, quando da indisponibilidade no fornecimento de energia elétrica por razões não atribuíveis ao consumidor, observado que:
I - restringe-se ao período de duração da indisponibilidade, acrescido de tolerância a ser definida em acordo operativo para o período que anteceder e pelo que suceder a indisponibilidade; e
II - é restrita ao montante de demanda declarado à distribuidora, conforme estabelecido no art. 122.
§ 3º No caso de contratação simultânea de conexão em caráter permanente para atendimento à unidade consumidora conectada à central geradora e de reserva de capacidade, a cobrança por ultrapassagem deve considerar simultaneamente a demanda contratada em caráter permanente e a demanda de reserva de capacidade.

[3] REN ANEEL nº 1.000/2021, Art. 313 (p. 89)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção XI – Do Período de Testes e Ajustes
Art. 313. A distribuidora deve faturar a demanda medida durante o período de testes, exceto na situação de acréscimo de demanda, em que a distribuidora deve considerar o maior valor entre a demanda medida e a demanda contratada anteriormente à solicitação de acréscimo.
§ 1º A distribuidora deve faturar o valor mínimo disposto no caput do art. 148 em ao menos um dos postos tarifários.
§ 2º A distribuidora deve adicionar ao faturamento regular a cobrança pela ultrapassagem se a demanda medida no período de testes exceder:
I - no caso de início do fornecimento: em mais de 35% a demanda inicial contratada; e
II - nas demais situações: o somatório de:
a) a nova demanda contratada;
b) 5% da demanda anterior; e
c) 30% da demanda adicional.
§ 3º Não se aplica à unidade consumidora da classe rural e àquela com sazonalidade reconhecida o disposto nos §§ 1º e 2º, as quais devem ser faturadas conforme o art. 294.
§ 4º A tolerância estabelecida sobre a demanda adicional ou inicial do § 2º se refere exclusivamente à cobrança de ultrapassagem, não garantindo a disponibilidade de acréscimo de demanda do valor correspondente.

[4] REN ANEEL nº 1.000/2021, Art. 514 (p. 136)
Localização: Título II – Parte especial › Capítulo III – Da conexão temporária › Seção VI – Da Reserva de Capacidade
Art. 514. Na contratação simultânea de conexão em caráter permanente para atendimento à unidade consumidora conectada à central geradora e de reserva de capacidade, considera-se que houve acionamento do contrato de reserva de capacidade somente quando, em qualquer posto tarifário:
I - ocorrer a situação disposta no § 1º do art. 509; e
II - a maior demanda medida for maior que 105% da demanda contratada em caráter permanente relativa à unidade consumidora.
§ 1º Na utilização do contrato de reserva de capacidade em determinado ciclo de faturamento, deve-se observar as seguintes disposições:
I - o encargo de uso da conexão permanente deve ser calculado considerando a demanda contratada em caráter permanente; e
II - o encargo de uso da reserva de capacidade deve ser calculado pelo maior valor entre a demanda contratada de reserva de capacidade e a parcela da demanda medida superior à demanda contratada em caráter permanente.
§ 2º Na cobrança por ultrapassagem da demanda em determinado ciclo de faturamento para o caso previsto no caput , devem ser observados os procedimentos aplicáveis para o consumidor livre ou especial, observadas as seguintes disposições:
I - para fins de demanda contratada deve ser considerada a soma dos valores contratados em caráter permanente e para reserva de capacidade;
II - não deve ser aplicada a proporcionalidade de número de dias de utilização disposta no inciso II do art. 512; e
III - a TUSD aplicável na verificação da ultrapassagem deve ser a aplicável na conexão permanente, independentemente do número acumulado de dias em que houve uso da reserva de capacidade.

[5] REN ANEEL nº 1.000/2021, Art. 513 (p. 136)
Localização: Título II – Parte especial › Capítulo III – Da conexão temporária › Seção VI – Da Reserva de Capacidade
Art. 513. Na cobrança por ultrapassagem de demanda contratada de reserva de capacidade em determinado ciclo de faturamento, devem ser observados os procedimentos aplicáveis ao consumidor livre ou especial e as seguintes disposições:
I - não deve ser aplicada a proporcionalidade de número de dias de utilização disposta no inciso II do caput do art. 512; e
II - a TUSD aplicável na verificação da ultrapassagem deve ser a aplicável na conexão permanente de consumidor livre ou especial de acordo com o nível de tensão de conexão da central geradora contratante, independentemente do número acumulado de dias em que houve uso da reserva de capacidade.

[6] REN ANEEL nº 1.000/2021, Art. 294 (inciso II a § 3º) (pp. 84-85)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção IV – Do Faturamento do Grupo a e Demais Usuários
Art. 294. A distribuidora deve faturar a demanda da unidade consumidora do grupo A e das instalações dos demais usuários, exceto nos casos de opção de faturamento pelo grupo B, observando as modalidades contratadas e as seguintes disposições:
§ 1º Para o faturamento da demanda de central geradora devem ser observadas as seguintes disposições adicionais:
II - o faturamento de central geradora que faça uso do mesmo ponto de conexão para consumir e injetar energia, incluindo da central geradora com SAE colocalizado, ou de SAE autônomo deve contemplar cumulativamente parcela associada ao consumo e parcela associada à injeção das instalações, de acordo com as seguintes regras: (Redação dada pela Resolução Normativa nº 1162/2026)
b) o faturamento da parcela associada à injeção da central geradora ou do SAE autônomo deve ser realizado observando a diferença entre a demanda contratada de injeção constante do CUSD e a maior demanda, entre os horários de ponta e fora de ponta, que foi efetivamente utilizada na parcela do faturamento de consumo; (Redação dada pela Resolução Normativa nº 1162/2026) c) caso a diferença verificada no item anterior não seja positiva, a parcela de faturamento associada à demanda de injeção deve ser nula; (Redação dada pela Resolução Normativa nº 1162/2026) d) o faturamento da parcela associada injeção da central geradora ou do SAE autônomo deve considerar os descontos e benefícios a que o usuário tem direito; e (Redação dada pela Resolução Normativa nº 1162/2026) e) em qualquer hipótese, o usuário está sujeito às obrigações de pagamento em caso de ultrapassagem da demanda contratada de consumo ou de injeção, conforme previsto no art. 301. (Redação dada pela Resolução Normativa nº 1162/2026)
§ 2º O faturamento do encargo de uso de importador ou exportador deve iniciar a partir da data de entrada em operação da primeira etapa de importação ou exportação, de acordo com as demandas contratadas segundo o cronograma informado e em base mensal, observadas as seguintes disposições:
I - a TUSD utilizada deve ser de valor igual a duas vezes a TUSD aplicável à central geradora ou à unidade consumidora, de acordo com o nível de tensão de conexão do agente importador ou exportador;
II - o encargo é devido apenas pelo período de uso, devendo ser calculado proporcionalmente ao número de dias de utilização a cada
período de faturamento; e
III - no caso de agente autorizado de importação e exportação simultaneamente, o faturamento da demanda deve ser cumulativo, contemplando os dois valores estabelecidos no CUSD.
§ 3º O disposto no inciso II do § 1º não se aplica ao atendimento do sistema auxiliar de central geradora e aos casos de conexão temporária de reserva de capacidade.

Pergunta (repetida): A partir de quantos por cento acima da demanda contratada o consumidor paga ultrapassagem?
Em termos da norma, a pergunta trata de: ultrapassagem, demanda medida, demanda contratada, percentual

# q40

Pergunta: Qual o fator de potência de referência usado na cobrança de reativo excedente?
Em termos da norma, a pergunta trata de: fator de potência de referência, energia reativa excedente, demanda reativa excedente

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 304 (caput a inciso I) (p. 87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 304. A distribuidora deve cobrar o montante de energia elétrica e demanda de potência reativas excedentes da unidade consumidora do grupo A, incluindo a que optar pelo faturamento com a aplicação da tarifa do grupo B, conforme as seguintes equações:
em que:
ERE = valor correspondente à energia elétrica reativa excedente à quantidade permitida pelo fator de potência de referência "fR", no período de faturamento, em Reais (R$); EEAM = montante de energia elétrica ativa medida em cada intervalo "T" de uma hora, durante o período de faturamento, em megawatt-T hora (MWh); f = fator de potência de referência igual a 0,92;R f = fator de potência da unidade consumidora, calculado em cada intervalo "T" de uma hora, durante o período de faturamento, observadasT as definições dispostas nos incisos I e II do § 1º; VRERE = valor de referência equivalente à tarifa de energia "TE" da bandeira verde aplicável ao subgrupo B1, em Reais por megawatt-hora (R$/MWh);
DRE(p) = valor, por posto tarifário "p", correspondente à demanda de potência reativa excedente à quantidade permitida pelo fator de potência de referência "fR" no período de faturamento, em Reais (R$); DAM = demanda de potência ativa medida no intervalo de integralização de uma hora "T", durante o período de faturamento, em quilowattT (kW);
DAF(p) = demanda de potência ativa faturável, em cada posto tarifário "p" no período de faturamento, em quilowatt (kW);
VRDRE = valor de referência, em Reais por quilowatt (R$/kW), equivalente às tarifas de demanda de potência - para o posto tarifário fora de ponta - das tarifas aplicáveis aos subgrupos do grupo A para a modalidade tarifária horária azul; MAX = função que identifica o valor máximo da equação, dentro dos parênteses correspondentes, em cada posto tarifário "p"; T = intervalo de uma hora, no período de faturamento;
p = posto tarifário ponta ou fora de ponta para as modalidades tarifárias horárias;
n = número de intervalos de integralização "T", por posto tarifário "p", no período de faturamento.
§ 1º Para a apuração do ERE e DRE(p), deve-se considerar:
I - no período de 6 horas consecutivas, definido pela distribuidora entre as 23h30 e 6h30: apenas os fatores de potência "fT" menores que 0,92 capacitivo, verificados em cada intervalo de uma hora "T"; e

[2] REN ANEEL nº 1.000/2021, Art. 302 (pp. 86-87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 302. O fator de potência de referência "fR", indutivo ou capacitivo, tem como limite mínimo permitido o valor de 0,92 para a unidade
consumidora do grupo A.

[3] REN ANEEL nº 1.000/2021, Art. 303 (p. 87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 303. A distribuidora não pode cobrar a unidade consumidora do grupo B, que não tem fator de potência de referência, pelo consumo de energia elétrica reativa excedente.

[4] REN ANEEL nº 1.000/2021, Art. 304 (inciso II a § 3º) (p. 87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 304. A distribuidora deve cobrar o montante de energia elétrica e demanda de potência reativas excedentes da unidade consumidora do grupo A, incluindo a que optar pelo faturamento com a aplicação da tarifa do grupo B, conforme as seguintes equações:
§ 1º Para a apuração do ERE e DRE(p), deve-se considerar:
II - no período diário complementar ao definido no inciso I: apenas os fatores de potência "fT" menores que 0,92 indutivo, verificados em cada intervalo de uma hora "T".
§ 2º A distribuidora deve informar ao consumidor o período de 6 horas definido no inciso I do § 1º com antecedência de pelo menos um ciclo completo de faturamento.
§ 3º Na cobrança da demanda de potência reativa excedente, quando o VRDRE for nulo, a distribuidora deve utilizar valor correspondente ao nível de tensão imediatamente inferior.

[5] PRODIST Módulo 8, Seção 8.1, itens 3 a 3.2.3 (p. 13)
Localização: Seção 8.1 – Qualidade do produto › 3 Fator de potência
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
3 FATOR DE POTÊNCIA
3.1 Caracterização do fenômeno e parâmetros
3.1.1 O valor do fator de potência deve ser calculado a partir dos valores registrados das potências ativa e reativa (P, Q) ou das respectivas energias (EA, ER), utilizando-se as seguintes fórmulas:
P EA fp = ou P 2 + Q 2 EA 2 + ER 2
3.1.2 O controle do fator de potência deve ser efetuado por medição permanente e obrigatória no caso de unidades consumidoras atendidas pelo SDMT e SDAT e nas conexões entre distribuidoras, ou por medição individual permanente e facultativa nos casos de unidades consumidoras do Grupo B com instalações conectadas pelo SDBT, observando do disposto em regulamentação.
3.1.3 O resultado das medições deve ser mantido, por período mínimo de 5 (cinco) anos, em arquivo na distribuidora.
3.2 Valores de referência
3.2.1 Para unidade consumidora ou conexão entre distribuidoras com tensão inferior a 230 kV, o fator de potência no ponto de conexão deve estar compreendido entre 0,92 (noventa e dois centésimos) e 1,00 (um) indutivo ou 1,00 (um) e 0,92 (noventa e dois centésimos) capacitivo, de acordo com regulamentação vigente.
3.2.2 Para unidade consumidora acessante da Rede Básica os padrões deverão seguir o determinado no Procedimento de Rede.
3.2.3 Para central geradora, o fator de potência deve estar compreendido entre os valores estabelecidos nos Procedimentos de Rede.

[6] PRODIST Módulo 8, Seção 8.1, itens 3.3 a 3.3.1 (p. 13)
Localização: Seção 8.1 – Qualidade do produto › 3 Fator de potência › 3.3 Definição de excedentes reativos
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
3.3 Definição de excedentes reativos
3.3.1 O excedente reativo deve ser calculado com o auxílio de equações definidas em regulamento específico da ANEEL.

Pergunta (repetida): Qual o fator de potência de referência usado na cobrança de reativo excedente?
Em termos da norma, a pergunta trata de: fator de potência de referência, energia reativa excedente, demanda reativa excedente

# q41

Pergunta: Uma unidade consumidora conectada em 138 kV pode escolher a modalidade horária verde?
Em termos da norma, a pergunta trata de: modalidade tarifária horária azul, tensão de conexão maior ou igual a 69 kV, enquadramento

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 220 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 220. A unidade consumidora do grupo A deve ser enquadrada nas seguintes modalidades tarifárias:
I - no caso de tensão de conexão maior ou igual a 69 kV: horária azul; e
II - no caso de tensão de conexão menor que 69 kV: horária azul ou verde, de acordo com a opção do consumidor.
§ 1º Para unidade consumidora do grupo A com opção de faturamento no grupo B aplicam-se as disposições do art. 219.
§ 2º A distribuidora deve enquadrar a unidade consumidora da subclasse cooperativa de eletrificação rural na modalidade tarifária horária azul ou verde mediante opção do consumidor.

[2] REN ANEEL nº 1.000/2021, Art. 23 (caput a § 2º) (p. 11)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção II – Da Tensão de Conexão
Art. 23. A distribuidora deve definir o grupo e o nível de tensão de conexão ao sistema elétrico, observados os critérios a seguir:
I - para unidade consumidora:
a) Grupo B, com tensão menor que 2,3 kV em rede aérea: se a carga e a potência de geração instalada na unidade consumidora forem iguais ou menores que 75 kW;
b) Grupo B, com tensão menor que 2,3 kV em sistema subterrâneo: até o limite de potência instalada, conforme padrão de atendimento da distribuidora, observado o direito de opção para o subgrupo AS do Grupo A disposto no § 3º;
c) Grupo A, com tensão maior ou igual a 2,3 kV e menor que 69 kV: se a carga ou a potência instalada de geração na unidade consumidora forem maiores que 75 kW e a maior demanda a ser contratada for menor ou igual a 2.500 kW; e
d) Grupo A, com tensão maior ou igual a 69 kV: se a maior demanda a ser contratada for maior que 2.500 kW;
II - para central geradora, preservada a confiabilidade e a segurança operativa do sistema elétrico, devem ser observadas as seguintes faixas de tensão de conexão:
a) potência instalada menor ou igual a 75 kW: tensão menor que 2,3 kV;
b) potência instalada maior que 75 kW e menor ou igual a 500 kW: tensão menor que 2,3 kV ou tensão maior ou igual a 2,3 kV e menor que a 69 kV;
c) potência instalada maior que 500 kW e menor ou igual a 30 MW: tensão maior ou igual a 2,3 kV; e
d) potência instalada maior que 30 MW: tensão maior ou igual a 69 kV;
III - para demais usuários: definido a partir do estudo realizado pela distribuidora, considerando as características técnicas da rede e a disponibilidade necessária.
§ 1º Unidade consumidora com carga e/ou geração maior que 50 kW e menor ou igual a 75 kW pode ser enquadrada no Grupo A, desde que tenha potencial de prejudicar a prestação do serviço a outros consumidores e demais usuários, e seja justificado no estudo da distribuidora. (Redação dada pela Resolução Normativa nº 1059/2023)
§ 2º Instalações de uso coletivo em edificações de múltiplas unidades consumidoras e que possuam carga maior que 75 kW podem ser enquadradas no Grupo B, desde que satisfeitas as seguintes condições:
I - mais que 50% das unidades da edificação se enquadrem no Grupo B;

[3] REN ANEEL nº 1.000/2021, Art. 213 (p. 71)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção II – Das Modalidades Tarifárias Horárias
Art. 213. A modalidade tarifária horária verde é caracterizada por:
I - uma tarifa para a demanda, sem segmentação horária;
II - uma tarifa para o consumo de energia elétrica para o posto tarifário ponta; e
III - uma tarifa para o consumo de energia elétrica para o posto tarifário fora de ponta.

[4] REN ANEEL nº 1.000/2021, Art. 2º (incisos XXIII a XXIX) (pp. 2-4)
Localização: Título I – Parte geral › Capítulo I – Das disposições gerais › Seção II – Das Definições
Art. 2º Para os fins e efeitos desta Resolução , são adotadas as seguintes definições:
XXIII - grupo A: grupamento composto de unidades consumidoras com conexão em tensão maior ou igual a 2,3 kV, ou atendidas a partir de sistema subterrâneo de distribuição em tensão menor que 2,3 kV, e subdividido nos seguintes subgrupos:
a) subgrupo A1: tensão de conexão maior ou igual a 230 kV;
b) subgrupo A2: tensão de conexão maior ou igual a 88 kV e menor ou igual a 138 kV;
c) subgrupo A3: tensão de conexão igual a 69 kV;
d) subgrupo A3a: tensão de conexão maior ou igual a 30 kV e menor ou igual a 44 kV;
e) subgrupo A4: tensão de conexão maior ou igual a 2,3 kV e menor ou igual a 25 kV; e
f) subgrupo AS: tensão de conexão menor que 2,3 kV, a partir de sistema subterrâneo de distribuição;
XXIV - grupo B: grupamento composto de unidades consumidoras com conexão em tensão menor que 2,3 kV e subdividido nos seguintes subgrupos:
a) subgrupo B1: residencial;
b) subgrupo B2: rural;
c) subgrupo B3: demais classes; e
d) subgrupo B4: Iluminação Pública;
XXV - importador: agente titular de autorização federal para importar energia elétrica;
XXVI - infraestrutura local: infraestrutura necessária à administração e operação da central geradora ou SAE autônomo, tais como sistemas e edificações diversos (almoxarifado, oficinas, iluminação externa etc.), não incluindo serviços auxiliares; (Redação dada pela Resolução Normativa nº 1162/2026)
XXVII - inspeção: fiscalização posterior à conexão para verificar a adequação aos padrões técnicos e de segurança da distribuidora, o funcionamento do sistema de medição e a confirmação dos dados cadastrais;
XXVIII - instalações de interesse restrito: instalações de armazenador autônomo, central geradora, exportador ou importador de energia, que tenham a finalidade de interligação até o ponto de conexão, podendo ser denominadas de instalações de uso exclusivo; (Redação dada pela Resolução Normativa nº 1162/2026)
XXIX - medição: processo realizado por equipamento que possibilite a quantificação e o registro de grandezas elétricas associadas ao consumo ou injeção de energia elétrica e à potência ativa ou reativa, caso aplicável; (Redação dada pela Resolução Normativa nº 1162/2026)

[5] REN ANEEL nº 1.000/2021, Art. 214 (pp. 71-72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção II – Das Modalidades Tarifárias Horárias
Art. 214. A modalidade tarifária horária azul é caracterizada por:
I - uma tarifa para a demanda para o posto tarifário ponta;
II - uma tarifa para a demanda para o posto tarifário fora de ponta;
III - uma tarifa para o consumo de energia elétrica para o posto tarifário ponta; e
IV - uma tarifa para o consumo de energia elétrica para o posto tarifário fora de ponta.

[6] REN ANEEL nº 1.000/2021, Art. 311 (p. 89)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção XI – Do Período de Testes e Ajustes
Art. 311. A distribuidora deve aplicar o período de testes para unidade consumidora para permitir a adequação da demanda contratada de consumo e a escolha da modalidade tarifária, nas seguintes situações: (Redação dada pela Resolução Normativa nº 1059/2023)
I - início do fornecimento de energia elétrica;
II - mudança para faturamento aplicável à unidade consumidora do grupo A, cuja opção anterior tenha sido por faturamento do grupo B;
III - enquadramento na modalidade tarifária horária azul; e
IV - acréscimo de demanda, quando maior que 5% da contratada.
Parágrafo único. Quando do enquadramento na modalidade tarifária horária azul, o período de testes abrangerá exclusivamente o montante contratado para o posto tarifário ponta.

Pergunta (repetida): Uma unidade consumidora conectada em 138 kV pode escolher a modalidade horária verde?
Em termos da norma, a pergunta trata de: modalidade tarifária horária azul, tensão de conexão maior ou igual a 69 kV, enquadramento

# q42

Pergunta: Uma indústria ligada em 13,8 kV pode escolher entre a tarifa verde e a azul?
Em termos da norma, a pergunta trata de: modalidade tarifária horária verde, horária azul, opção do consumidor, tensão menor que 69 kV

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 220 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 220. A unidade consumidora do grupo A deve ser enquadrada nas seguintes modalidades tarifárias:
I - no caso de tensão de conexão maior ou igual a 69 kV: horária azul; e
II - no caso de tensão de conexão menor que 69 kV: horária azul ou verde, de acordo com a opção do consumidor.
§ 1º Para unidade consumidora do grupo A com opção de faturamento no grupo B aplicam-se as disposições do art. 219.
§ 2º A distribuidora deve enquadrar a unidade consumidora da subclasse cooperativa de eletrificação rural na modalidade tarifária horária azul ou verde mediante opção do consumidor.

[2] REN ANEEL nº 1.000/2021, Art. 213 (p. 71)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção II – Das Modalidades Tarifárias Horárias
Art. 213. A modalidade tarifária horária verde é caracterizada por:
I - uma tarifa para a demanda, sem segmentação horária;
II - uma tarifa para o consumo de energia elétrica para o posto tarifário ponta; e
III - uma tarifa para o consumo de energia elétrica para o posto tarifário fora de ponta.

[3] REN ANEEL nº 1.000/2021, Art. 214 (pp. 71-72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção II – Das Modalidades Tarifárias Horárias
Art. 214. A modalidade tarifária horária azul é caracterizada por:
I - uma tarifa para a demanda para o posto tarifário ponta;
II - uma tarifa para a demanda para o posto tarifário fora de ponta;
III - uma tarifa para o consumo de energia elétrica para o posto tarifário ponta; e
IV - uma tarifa para o consumo de energia elétrica para o posto tarifário fora de ponta.

[4] REN ANEEL nº 1.000/2021, Art. 311 (p. 89)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção XI – Do Período de Testes e Ajustes
Art. 311. A distribuidora deve aplicar o período de testes para unidade consumidora para permitir a adequação da demanda contratada de consumo e a escolha da modalidade tarifária, nas seguintes situações: (Redação dada pela Resolução Normativa nº 1059/2023)
I - início do fornecimento de energia elétrica;
II - mudança para faturamento aplicável à unidade consumidora do grupo A, cuja opção anterior tenha sido por faturamento do grupo B;
III - enquadramento na modalidade tarifária horária azul; e
IV - acréscimo de demanda, quando maior que 5% da contratada.
Parágrafo único. Quando do enquadramento na modalidade tarifária horária azul, o período de testes abrangerá exclusivamente o montante contratado para o posto tarifário ponta.

[5] REN ANEEL nº 1.000/2021, Art. 23 (caput a § 2º) (p. 11)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção II – Da Tensão de Conexão
Art. 23. A distribuidora deve definir o grupo e o nível de tensão de conexão ao sistema elétrico, observados os critérios a seguir:
I - para unidade consumidora:
a) Grupo B, com tensão menor que 2,3 kV em rede aérea: se a carga e a potência de geração instalada na unidade consumidora forem iguais ou menores que 75 kW;
b) Grupo B, com tensão menor que 2,3 kV em sistema subterrâneo: até o limite de potência instalada, conforme padrão de atendimento da distribuidora, observado o direito de opção para o subgrupo AS do Grupo A disposto no § 3º;
c) Grupo A, com tensão maior ou igual a 2,3 kV e menor que 69 kV: se a carga ou a potência instalada de geração na unidade consumidora forem maiores que 75 kW e a maior demanda a ser contratada for menor ou igual a 2.500 kW; e
d) Grupo A, com tensão maior ou igual a 69 kV: se a maior demanda a ser contratada for maior que 2.500 kW;
II - para central geradora, preservada a confiabilidade e a segurança operativa do sistema elétrico, devem ser observadas as seguintes faixas de tensão de conexão:
a) potência instalada menor ou igual a 75 kW: tensão menor que 2,3 kV;
b) potência instalada maior que 75 kW e menor ou igual a 500 kW: tensão menor que 2,3 kV ou tensão maior ou igual a 2,3 kV e menor que a 69 kV;
c) potência instalada maior que 500 kW e menor ou igual a 30 MW: tensão maior ou igual a 2,3 kV; e
d) potência instalada maior que 30 MW: tensão maior ou igual a 69 kV;
III - para demais usuários: definido a partir do estudo realizado pela distribuidora, considerando as características técnicas da rede e a disponibilidade necessária.
§ 1º Unidade consumidora com carga e/ou geração maior que 50 kW e menor ou igual a 75 kW pode ser enquadrada no Grupo A, desde que tenha potencial de prejudicar a prestação do serviço a outros consumidores e demais usuários, e seja justificado no estudo da distribuidora. (Redação dada pela Resolução Normativa nº 1059/2023)
§ 2º Instalações de uso coletivo em edificações de múltiplas unidades consumidoras e que possuam carga maior que 75 kW podem ser enquadradas no Grupo B, desde que satisfeitas as seguintes condições:
I - mais que 50% das unidades da edificação se enquadrem no Grupo B;

[6] REN ANEEL nº 1.000/2021, Art. 174 (pp. 60-61)
Localização: Título I – Parte geral › Capítulo VI – Das tarifas, classes e dos benefícios tarifários › Seção I – Das Tarifas de Aplicação
Art. 174. A distribuidora deve classificar a unidade consumidora para fins de aplicação tarifária de acordo com a atividade comprovadamente exercida, a finalidade de utilização da energia elétrica e o atendimento aos critérios dispostos neste Capítulo e na legislação, em uma das seguintes classes tarifárias:
I - residencial;
II - industrial;
III - comércio, serviços e outras atividades;
IV - rural;
V - poder público;
VI - iluminação pública;
VII - serviço público; e
VIII - consumo próprio.
Parágrafo único. Quando houver mais de uma atividade na unidade consumidora, sua classificação deve corresponder àquela que apresentar a maior parcela da carga instalada, observada a separação de cargas estabelecida para as classes:
I - iluminação pública, de que trata o § 2º do art. 189; e
II - serviço público, de que trata o parágrafo único do art. 191.

Pergunta (repetida): Uma indústria ligada em 13,8 kV pode escolher entre a tarifa verde e a azul?
Em termos da norma, a pergunta trata de: modalidade tarifária horária verde, horária azul, opção do consumidor, tensão menor que 69 kV

# q43

Pergunta: Um cliente residencial baixa renda pode aderir à tarifa branca?
Em termos da norma, a pergunta trata de: modalidade tarifária horária branca, vedação, subclasse residencial baixa renda

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 219 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 219. A unidade consumidora do grupo B deve ser enquadrada nas seguintes modalidades tarifárias:
I - convencional: de forma compulsória e automática para todas as unidades consumidoras; e
II - horária branca: de acordo com a opção do consumidor, sendo vedada a aplicação para unidade consumidora:
a) das subclasses baixa renda e desconto social da classe residencial; (Redação dada pela Resolução Normativa nº 1147/2025) b) da classe iluminação pública; e c) faturada pela modalidade de pré-pagamento.

[2] REN ANEEL nº 1.000/2021, Art. 176 (pp. 61-62)
Localização: Título I – Parte geral › Capítulo VI – Das tarifas, classes e dos benefícios tarifários › Seção III – Da Classe Residencial e da Tarifa Social de Energia Elétrica
Art. 176. Deve ser classificada na classe residencial a unidade consumidora em imóvel utilizado para fins de moradia, considerando-se as seguintes subclasses: (Redação dada pela Resolução Normativa nº 1147/2025)
I - residencial;
II - residencial baixa renda;
III - residencial baixa renda indígena;
IV - residencial baixa renda quilombola;
V - residencial baixa renda benefício de prestação continuada da assistência social; e
VI - residencial baixa renda multifamiliar.
VII - residencial desconto social. (Redação acrescida pela Resolução Normativa nº 1147/2025)
Parágrafo único. Unidade consumidora da subclasse residencial rural da classe rural pode ser reclassificada nas subclasses residencial baixa renda e na subclasse residencial desconto social, desde que atendidos os critérios de enquadramento, observados os arts. 201 e seguintes. (Redação acrescida pela Resolução Normativa nº 1147/2025)

[3] REN ANEEL nº 1.000/2021, Art. 177 (inciso III a § 8º) (pp. 62-63)
Localização: Título I – Parte geral › Capítulo VI – Das tarifas, classes e dos benefícios tarifários › Seção III – Da Classe Residencial e da Tarifa Social de Energia Elétrica
Art. 177. Para a classificação nas subclasses residencial baixa renda, com fundamento na Lei nº 12.212, de 20 de janeiro de 2010, a unidade consumidora deve ser utilizada por:
§ 3º Cada família terá direito ao benefício da tarifa social em apenas uma unidade consumidora e, caso seja detectada duplicidade no pedido ou no recebimento, a distribuidora deve aplicar o benefício de acordo com um dos seguintes critérios de priorização, avaliados de forma sucessiva:
III - o endereço constante do CadÚnico ou do BPC coincide com o endereço da unidade consumidora no cadastro da distribuidora, observado o §5º; ou (Redação dada pela Resolução Normativa nº 1147/2025)
IV - a data de conexão ou de alteração de titularidade seja mais recente.
§ 4º Somente pode ser classificada nas subclasses residencial baixa renda a unidade consumidora com titularidade:
I - de uma das pessoas da família relacionada aos incisos I ou III do caput , ou
II - de pessoa que se enquadre ou more com pessoa que se enquadre no inciso II do caput . (Redação dada pela Resolução Normativa nº 1147/2025)
§ 5º O endereço constante do CadÚnico ou do cadastro do BPC deve coincidir com o endereço da unidade consumidora no cadastro da distribuidora, devendo, em caso de divergência, existir, no mínimo, correspondência do código do Instituto Brasileiro de Geografia e Estatística - IBGE do município em ambos os cadastros. (Redação dada pela Resolução Normativa nº 1147/2025)
§ 6º A família deve informar à distribuidora o seu novo endereço quando deixar de utilizar a unidade consumidora, para que sejam feitas as alterações cadastrais.
§ 7º Na subclasse residencial baixa renda multifamiliar uma das famílias deve atender o disposto no § 4º. (Redação acrescida pela
Resolução Normativa nº 1147/2025)
§ 8º A classificação nas subclasses residencial baixa renda deve ser realizada de forma automática e independentemente da solicitação, observado o art. 200, sendo obrigatória visita técnica à unidade consumidora prevista no art. 203 nas seguintes situações:
I - classificação na subclasse residencial baixa renda multifamiliar, inclusive no caso de inclusão de nova família; e
II - a classificação automática do art. 200 não se aplica ou não teve êxito. (Redação acrescida pela Resolução Normativa nº 1147/2025)

[4] REN ANEEL nº 1.000/2021, Art. 179 (p. 64)
Localização: Título I – Parte geral › Capítulo VI – Das tarifas, classes e dos benefícios tarifários › Seção III – Da Classe Residencial e da Tarifa Social de Energia Elétrica
Art. 179. Para a classe residencial aplicam-se as tarifas do subgrupo B1. (Redação dada pela Resolução Normativa nº 1147/2025)
§ 1º A unidade consumidora classificada em uma das subclasses residencial baixa renda tem direito, com fundamento na Lei nº 10.438, de 2002 e na Lei nº 12.212, de 2010, à aplicação da tarifa B1 subclasse baixa renda, com a seguinte redução: (Redação dada pela Resolução Normativa nº 1147/2025)
I - para a parcela do consumo de energia elétrica menor ou igual a 80 kWh/mês: redução de 100%; (Redação dada pela Resolução Normativa nº 1147/2025)
II - para a parcela do consumo maior que 80 kWh/mês: redução de 0%; (Redação dada pela Resolução Normativa nº 1147/2025)
III - (Revogado pela Resolução Normativa nº 1147/2025)
IV - (Revogado pela Resolução Normativa nº 1147/2025)
IV - (Revogado pela Resolução Normativa nº 1147/2025)
§ 3º Em habitações multifamiliares, caracterizadas pela existência de um único medidor de energia e mais de uma família, a redução tarifária deve ser aplicada multiplicando-se cada limite das parcelas de consumo dos incisos do § 1º ou, quando for o caso, do § 2º, pelo número de famílias que atendam aos critérios de classificação.
§ 4º A unidade consumidora classificada na subclasse residencial desconto social tem direito, com fundamento na Lei nº 10.438, de 2002, à aplicação das seguintes tarifas:
I - para a parcela do consumo de energia elétrica menor ou igual a 120 kWh/mês: aplicação da tarifa B1 subclasse desconto social; e
II - para a parcela do consumo maior que 120 kWh/mês: tarifas do subgrupo B1 residencial. (Redação acrescida pela Resolução Normativa nº 1147/2025)
§ 5º Os benefícios tarifários dispostos neste artigo não se aplicam a unidade consumidora livre ou especial. (Redação acrescida pela Resolução Normativa nº 1174/2026)

[5] REN ANEEL nº 1.000/2021, Art. 200 (inciso II) (p. 69)
Localização: Título I – Parte geral › Capítulo VI – Das tarifas, classes e dos benefícios tarifários › Seção XIII – Da Classificação, Concessão e Manutenção Dos Benefícios Tarifários
Art. 200. A distribuidora deve classificar a unidade consumidora em uma das subclasses residencial baixa renda, de forma automática e independentemente da solicitação, após verificar o atendimento aos critérios do art. 177 e seguintes, na ocorrência de:
§ 6º Os procedimentos dispostos neste artigo devem ser aplicados pela distribuidora:
II - na reclassificação entre a subclasse residencial desconto social e as subclasses residencial baixa renda. (Redação acrescida pela Resolução Normativa nº 1147/2025)

[6] REN ANEEL nº 1.000/2021, Art. 177 (caput a § 3º) (p. 62)
Localização: Título I – Parte geral › Capítulo VI – Das tarifas, classes e dos benefícios tarifários › Seção III – Da Classe Residencial e da Tarifa Social de Energia Elétrica
Art. 177. Para a classificação nas subclasses residencial baixa renda, com fundamento na Lei nº 12.212, de 20 de janeiro de 2010, a unidade consumidora deve ser utilizada por:
I - família inscrita no Cadastro Único para Programas Sociais do Governo Federal - CadÚnico com renda familiar mensal por pessoa menor ou igual a meio salário-mínimo nacional;
II - idosos com 65 anos ou mais ou pessoas com deficiência, que recebam o Benefício de Prestação Continuada da Assistência Social - BPC, nos termos dos arts. 20 e 21 da Lei nº 8.742, de 7 de dezembro de 1993; ou
III - família inscrita no CadÚnico que possua:
a) renda mensal menor ou igual a três salários-mínimos; e
b) portador de doença ou deficiência (física, motora, auditiva, visual, intelectual e múltipla) cujo tratamento, procedimento médico ou terapêutico requeira o uso continuado de aparelhos, equipamentos ou instrumentos que, para o seu funcionamento, demandem consumo de energia elétrica.
§ 1º A classificação nas subclasses residencial baixa renda indígena e quilombola somente deve ser realizada se houver o atendimento ao disposto nos incisos I ou II do caput e a condição de indígena e quilombola da família estiver cadastrada no CadÚnico ou no benefício de prestação continuada.
§ 2º A data da última atualização cadastral no CadÚnico deve ser de até 2 anos, a ser verificada no ato de concessão do benefício.
§ 3º Cada família terá direito ao benefício da tarifa social em apenas uma unidade consumidora e, caso seja detectada duplicidade no pedido ou no recebimento, a distribuidora deve aplicar o benefício de acordo com um dos seguintes critérios de priorização, avaliados de forma sucessiva:
I - o responsável pela unidade familiar no CadÚnico é o titular da unidade consumidora; (Redação dada pela Resolução Normativa nº 1147/2025)
II - o titular da unidade consumidora pertence à família; (Redação dada pela Resolução Normativa nº 1147/2025)

Pergunta (repetida): Um cliente residencial baixa renda pode aderir à tarifa branca?
Em termos da norma, a pergunta trata de: modalidade tarifária horária branca, vedação, subclasse residencial baixa renda

# q44

Pergunta: Em quanto tempo a distribuidora deve atender o pedido de tarifa branca de uma unidade consumidora já ligada?
Em termos da norma, a pergunta trata de: enquadramento na modalidade tarifária horária branca, prazo, unidade consumidora atendida

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 222 (pp. 72-73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 222. A distribuidora deve atender as solicitações de enquadramento na modalidade tarifária horária branca, observando:
I - o prazo de até 30 dias, no caso de unidade consumidora atendida; ou
II - os prazos e procedimentos para conexão dispostos no Capítulo II, no caso de novas solicitações de conexão.
§ 1º As solicitações da modalidade tarifária horária branca devem ser formalizadas por meio que possa ser comprovado.
§ 2º A adesão à tarifa branca de unidade consumidora do grupo A com opção de faturamento pelo grupo B deve ser feita por meio de aditivo contratual.

[2] REN ANEEL nº 1.000/2021, Art. 223 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 223. O consumidor que aderiu à modalidade tarifária horária branca pode solicitar o retorno à modalidade tarifária convencional a qualquer tempo, devendo a distribuidora providenciá-lo em até 30 dias.
Parágrafo único. Exercido o direito disposto no caput , nova adesão à tarifa branca só pode ocorrer após o prazo de 180 dias ou, a critério da distribuidora, em prazo menor.

[3] REN ANEEL nº 1.000/2021, Art. 221 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 221. A distribuidora deve alterar a modalidade tarifária nos seguintes casos:
I - a pedido do consumidor, desde que:
a) nos 12 últimos ciclos de faturamento não tenha ocorrido alteração;
b) o pedido seja apresentado em até 3 ciclos completos de faturamento posteriores à revisão tarifária da distribuidora; ou c) enquadramento na modalidade tarifária horária branca, observadas as disposições dos arts. 222 e 223.
II - caso ocorra alteração na demanda contratada, na tensão de conexão ou na opção de faturamento que impliquem novo enquadramento.

[4] REN ANEEL nº 1.000/2021, Art. 224 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 224. A distribuidora deve informar as modalidades tarifárias disponíveis para faturamento quando da solicitação de conexão, mudança de grupo tarifário ou sempre que solicitado, cabendo ao consumidor formalizar sua opção.
Parágrafo único. A distribuidora deve orientar o consumidor sobre os possíveis impactos da opção pela tarifa branca, alertando nos casos em que o consumo medido for menor que os valores do custo de disponibilidade.

[5] REN ANEEL nº 1.000/2021, Art. 219 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 219. A unidade consumidora do grupo B deve ser enquadrada nas seguintes modalidades tarifárias:
I - convencional: de forma compulsória e automática para todas as unidades consumidoras; e
II - horária branca: de acordo com a opção do consumidor, sendo vedada a aplicação para unidade consumidora:
a) das subclasses baixa renda e desconto social da classe residencial; (Redação dada pela Resolução Normativa nº 1147/2025) b) da classe iluminação pública; e c) faturada pela modalidade de pré-pagamento.

[6] REN ANEEL nº 1.000/2021, Art. 212 (p. 71)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção II – Das Modalidades Tarifárias Horárias
Art. 212. A modalidade tarifária horária branca é caracterizada por tarifas diferenciadas de consumo de energia elétrica de acordo com as horas de utilização do dia, sendo segmentada em três postos tarifários:
I - uma tarifa para o posto tarifário ponta;
II - uma tarifa para o posto tarifário intermediário; e
III - uma tarifa para o posto tarifário fora de ponta.

Pergunta (repetida): Em quanto tempo a distribuidora deve atender o pedido de tarifa branca de uma unidade consumidora já ligada?
Em termos da norma, a pergunta trata de: enquadramento na modalidade tarifária horária branca, prazo, unidade consumidora atendida

# q45

Pergunta: Mudei para a tarifa branca e me arrependi. Depois de voltar para a convencional, quanto tempo preciso esperar para aderir de novo?
Em termos da norma, a pergunta trata de: retorno à modalidade tarifária convencional, nova adesão à tarifa branca, prazo

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 223 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 223. O consumidor que aderiu à modalidade tarifária horária branca pode solicitar o retorno à modalidade tarifária convencional a qualquer tempo, devendo a distribuidora providenciá-lo em até 30 dias.
Parágrafo único. Exercido o direito disposto no caput , nova adesão à tarifa branca só pode ocorrer após o prazo de 180 dias ou, a critério da distribuidora, em prazo menor.

[2] REN ANEEL nº 1.000/2021, Art. 222 (pp. 72-73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 222. A distribuidora deve atender as solicitações de enquadramento na modalidade tarifária horária branca, observando:
I - o prazo de até 30 dias, no caso de unidade consumidora atendida; ou
II - os prazos e procedimentos para conexão dispostos no Capítulo II, no caso de novas solicitações de conexão.
§ 1º As solicitações da modalidade tarifária horária branca devem ser formalizadas por meio que possa ser comprovado.
§ 2º A adesão à tarifa branca de unidade consumidora do grupo A com opção de faturamento pelo grupo B deve ser feita por meio de aditivo contratual.

[3] REN ANEEL nº 1.000/2021, Art. 219 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 219. A unidade consumidora do grupo B deve ser enquadrada nas seguintes modalidades tarifárias:
I - convencional: de forma compulsória e automática para todas as unidades consumidoras; e
II - horária branca: de acordo com a opção do consumidor, sendo vedada a aplicação para unidade consumidora:
a) das subclasses baixa renda e desconto social da classe residencial; (Redação dada pela Resolução Normativa nº 1147/2025) b) da classe iluminação pública; e c) faturada pela modalidade de pré-pagamento.

[4] REN ANEEL nº 1.000/2021, Art. 565 (p. 143)
Localização: Título II – Parte especial › Capítulo VI – Do pré-pagamento e pós-pagamento eletrônico de energia elétrica › Seção II – Da Adesão
Art. 565. O consumidor pode solicitar, a qualquer tempo e sem custos, o retorno à modalidade de faturamento convencional, devendo a distribuidora providenciar a alteração em até 30 dias, contados a partir da solicitação.
§ 1º A distribuidora deve incluir os créditos e débitos do consumidor de forma discriminada no faturamento posterior à mudança da modalidade.
§ 2º Caso o crédito seja maior que o valor da fatura, a diferença deve ser incluída de forma discriminada nos ciclos de faturamento subsequentes.

[5] REN ANEEL nº 1.000/2021, Art. 221 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 221. A distribuidora deve alterar a modalidade tarifária nos seguintes casos:
I - a pedido do consumidor, desde que:
a) nos 12 últimos ciclos de faturamento não tenha ocorrido alteração;
b) o pedido seja apresentado em até 3 ciclos completos de faturamento posteriores à revisão tarifária da distribuidora; ou c) enquadramento na modalidade tarifária horária branca, observadas as disposições dos arts. 222 e 223.
II - caso ocorra alteração na demanda contratada, na tensão de conexão ou na opção de faturamento que impliquem novo enquadramento.

[6] REN ANEEL nº 1.000/2021, Anexo I, Cláusula segunda (pp. 184-185)
Localização: Anexo I – Contrato de adesão - grupo b
CLÁUSULA SEGUNDA: DA VIGÊNCIA
4.1.3. receber compensação monetária se houver descumprimento da DISTRIBUIDORA, dos padrões de qualidade estabelecidos pela ANEEL;
4.1.4. ter gratuidade para o aumento de carga, desde que a carga instalada não ultrapasse 50 kW;
4.1.4.1. a gratuidade não se aplica para iluminação pública, obras com acréscimo de fases de rede em tensão maior ou igual a 2,3 kV e atendimento por sistemas isolados, que devem observar a regulação da ANEEL;
4.1.5. alterar a modalidade tarifária, desde que previsto na regulação da ANEEL, no prazo de até 30 dias;
4.1.6. solicitar a inspeção do sistema de medição de faturamento, para verificação do correto funcionamento dos equipamentos;
4.1.7. responder apenas por débitos relativos à unidade consumidora de sua titularidade ou vinculados à sua pessoa, não sendo obrigado a assinar termo relacionado à débitos de terceiros;
4.1.8. não ser cobrado pelo consumo de energia elétrica reativa excedente;
4.1.9. ter a devolução em dobro dos pagamentos de valores cobrados indevidamente, acrescidos de atualização monetária e juros, salvo hipótese de erro atribuível ao CONSUMIDOR e fato de terceiro;
4.1.10. escolher a data para o vencimento da fatura, dentre as seis datas, no mínimo, disponibilizadas pela DISTRIBUIDORA, exceto na modalidade de pré-pagamento;
4.1.11. receber, até o mês de maio do ano corrente, declaração de quitação anual de débitos do ano anterior.
4.2. São direitos do CONSUMIDOR na modalidade tarifária convencional e branca:
4.2.1. receber a fatura com periodicidade mensal, considerando as leituras do sistema de medição ou, caso aplicável, o valor por estimativa;
- 4.2.1.1. A fatura deve ser entregue, conforme opção do CONSUMIDOR, em versão impressa ou eletrônica, com antecedência do vencimento de pelo menos:
- 10 dias úteis, para classe poder público, Iluminação Pública e Serviço Público;
- 5 dias úteis, para demais classes.
- 4.2.2. receber gratuitamente o código de pagamento ou outro meio que viabilize o pagamento da fatura, de forma alternativa à emissão da segunda via; e
4.2.3. ser informado, na fatura, sobre a existência de faturas não pagas;
4.3. São direitos do CONSUMIDOR na modalidade tarifária de pré-pagamento:
4.3.1. ser informado dos locais para aquisição de créditos e horários de funcionamento;
4.3.2. receber comprovante no ato da compra de créditos;

Pergunta (repetida): Mudei para a tarifa branca e me arrependi. Depois de voltar para a convencional, quanto tempo preciso esperar para aderir de novo?
Em termos da norma, a pergunta trata de: retorno à modalidade tarifária convencional, nova adesão à tarifa branca, prazo

# q46

Pergunta: Em que condições o consumidor pode pedir a troca de modalidade tarifária?
Em termos da norma, a pergunta trata de: alteração da modalidade tarifária, pedido do consumidor, ciclos de faturamento, revisão tarifária

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 221 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 221. A distribuidora deve alterar a modalidade tarifária nos seguintes casos:
I - a pedido do consumidor, desde que:
a) nos 12 últimos ciclos de faturamento não tenha ocorrido alteração;
b) o pedido seja apresentado em até 3 ciclos completos de faturamento posteriores à revisão tarifária da distribuidora; ou c) enquadramento na modalidade tarifária horária branca, observadas as disposições dos arts. 222 e 223.
II - caso ocorra alteração na demanda contratada, na tensão de conexão ou na opção de faturamento que impliquem novo enquadramento.

[2] REN ANEEL nº 1.000/2021, Art. 565 (p. 143)
Localização: Título II – Parte especial › Capítulo VI – Do pré-pagamento e pós-pagamento eletrônico de energia elétrica › Seção II – Da Adesão
Art. 565. O consumidor pode solicitar, a qualquer tempo e sem custos, o retorno à modalidade de faturamento convencional, devendo a distribuidora providenciar a alteração em até 30 dias, contados a partir da solicitação.
§ 1º A distribuidora deve incluir os créditos e débitos do consumidor de forma discriminada no faturamento posterior à mudança da modalidade.
§ 2º Caso o crédito seja maior que o valor da fatura, a diferença deve ser incluída de forma discriminada nos ciclos de faturamento subsequentes.

[3] REN ANEEL nº 1.000/2021, Art. 223 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 223. O consumidor que aderiu à modalidade tarifária horária branca pode solicitar o retorno à modalidade tarifária convencional a qualquer tempo, devendo a distribuidora providenciá-lo em até 30 dias.
Parágrafo único. Exercido o direito disposto no caput , nova adesão à tarifa branca só pode ocorrer após o prazo de 180 dias ou, a critério da distribuidora, em prazo menor.

[4] REN ANEEL nº 1.000/2021, Art. 224 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 224. A distribuidora deve informar as modalidades tarifárias disponíveis para faturamento quando da solicitação de conexão, mudança de grupo tarifário ou sempre que solicitado, cabendo ao consumidor formalizar sua opção.
Parágrafo único. A distribuidora deve orientar o consumidor sobre os possíveis impactos da opção pela tarifa branca, alertando nos casos em que o consumo medido for menor que os valores do custo de disponibilidade.

[5] REN ANEEL nº 1.000/2021, Art. 215 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção III – Das Demais Modalidades
Art. 215. A modalidade tarifária pré-pagamento é aplicada no faturamento da unidade consumidora do consumidor que aderir ao sistema de faturamento pré-pago, observado o Capítulo VI do Título II.

[6] REN ANEEL nº 1.000/2021, Art. 199 (p. 69)
Localização: Título I – Parte geral › Capítulo VI – Das tarifas, classes e dos benefícios tarifários › Seção XIII – Da Classificação, Concessão e Manutenção Dos Benefícios Tarifários
Art. 199. A classificação ou reclassificação da unidade consumidora deve ocorrer:
I - a pedido do consumidor, desde que atendidos os critérios para classificação;
II - pela verificação da distribuidora que a unidade consumidora atende aos requisitos para classificação mais benéfica, independentemente de solicitação, devendo ocorrer de forma automática e obrigatória para as subclasses residencial baixa renda, conforme art. 200; e
III - pela perda das condições para a classificação vigente.

Pergunta (repetida): Em que condições o consumidor pode pedir a troca de modalidade tarifária?
Em termos da norma, a pergunta trata de: alteração da modalidade tarifária, pedido do consumidor, ciclos de faturamento, revisão tarifária

# q47

Pergunta: Até que potência de transformação uma unidade do grupo A pode optar pelo faturamento com tarifa do grupo B?
Em termos da norma, a pergunta trata de: opção de faturamento com tarifa do grupo B, potência nominal dos transformadores, kVA

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 292 (p. 83)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção III – Da Opção de Faturamento no Grupo b
Art. 292. O consumidor pode optar por faturamento com aplicação da tarifa do grupo B para sua unidade consumidora do grupo A, desde que atendido um dos seguintes critérios:
I - a soma das potências nominais dos transformadores da unidade consumidora for menor ou igual a 112,5 kVA;
II - a soma das potências nominais dos transformadores da unidade consumidora for menor ou igual a 1.125 kVA, se classificada na subclasse cooperativa de eletrificação rural;
III - a atividade desenvolvida na unidade consumidora for a exploração de serviços de hotelaria ou pousada e estiver localizada em área de veraneio ou turismo, independentemente da potência nominal total dos transformadores; ou
IV - a carga instalada dos refletores utilizados na iluminação for maior ou igual a 2/3 da carga instalada total em instalações permanentes para a prática de atividades esportivas ou parques de exposições agropecuárias.
§ 1º Considera-se área de veraneio ou turismo aquela oficialmente reconhecida como estância balneária, hidromineral, climática ou turística.
§ 2º A aplicação da tarifa do grupo B ou o retorno ao faturamento com aplicação de tarifa do grupo A devem ser realizados até o segundo ciclo de faturamento subsequente à formalização da opção de faturamento.
§ 3º Para unidade consumidora participante do SCEE, a opção de que trata o caput pode ser efetuada desde que atendidos, de forma conjunta, os seguintes critérios:
I - possuir microgeração ou minigeração distribuída na unidade consumidora;
II - a soma das potências nominais dos transformadores da unidade consumidora for menor ou igual a 112,5 kVA; e
III - não haver alocação ou recebimento de excedentes de energia em unidade consumidora distinta de onde ocorreu a geração de energia elétrica. (Redação dada pela Resolução Normativa nº 1059/2023)

[2] REN ANEEL nº 1.000/2021, Art. 304 (caput a inciso I) (p. 87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 304. A distribuidora deve cobrar o montante de energia elétrica e demanda de potência reativas excedentes da unidade consumidora do grupo A, incluindo a que optar pelo faturamento com a aplicação da tarifa do grupo B, conforme as seguintes equações:
em que:
ERE = valor correspondente à energia elétrica reativa excedente à quantidade permitida pelo fator de potência de referência "fR", no período de faturamento, em Reais (R$); EEAM = montante de energia elétrica ativa medida em cada intervalo "T" de uma hora, durante o período de faturamento, em megawatt-T hora (MWh); f = fator de potência de referência igual a 0,92;R f = fator de potência da unidade consumidora, calculado em cada intervalo "T" de uma hora, durante o período de faturamento, observadasT as definições dispostas nos incisos I e II do § 1º; VRERE = valor de referência equivalente à tarifa de energia "TE" da bandeira verde aplicável ao subgrupo B1, em Reais por megawatt-hora (R$/MWh);
DRE(p) = valor, por posto tarifário "p", correspondente à demanda de potência reativa excedente à quantidade permitida pelo fator de potência de referência "fR" no período de faturamento, em Reais (R$); DAM = demanda de potência ativa medida no intervalo de integralização de uma hora "T", durante o período de faturamento, em quilowattT (kW);
DAF(p) = demanda de potência ativa faturável, em cada posto tarifário "p" no período de faturamento, em quilowatt (kW);
VRDRE = valor de referência, em Reais por quilowatt (R$/kW), equivalente às tarifas de demanda de potência - para o posto tarifário fora de ponta - das tarifas aplicáveis aos subgrupos do grupo A para a modalidade tarifária horária azul; MAX = função que identifica o valor máximo da equação, dentro dos parênteses correspondentes, em cada posto tarifário "p"; T = intervalo de uma hora, no período de faturamento;
p = posto tarifário ponta ou fora de ponta para as modalidades tarifárias horárias;
n = número de intervalos de integralização "T", por posto tarifário "p", no período de faturamento.
§ 1º Para a apuração do ERE e DRE(p), deve-se considerar:
I - no período de 6 horas consecutivas, definido pela distribuidora entre as 23h30 e 6h30: apenas os fatores de potência "fT" menores que 0,92 capacitivo, verificados em cada intervalo de uma hora "T"; e

[3] REN ANEEL nº 1.000/2021, Art. 220 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 220. A unidade consumidora do grupo A deve ser enquadrada nas seguintes modalidades tarifárias:
I - no caso de tensão de conexão maior ou igual a 69 kV: horária azul; e
II - no caso de tensão de conexão menor que 69 kV: horária azul ou verde, de acordo com a opção do consumidor.
§ 1º Para unidade consumidora do grupo A com opção de faturamento no grupo B aplicam-se as disposições do art. 219.
§ 2º A distribuidora deve enquadrar a unidade consumidora da subclasse cooperativa de eletrificação rural na modalidade tarifária horária azul ou verde mediante opção do consumidor.

[4] REN ANEEL nº 1.000/2021, Art. 293 (pp. 83-84)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção IV – Do Faturamento do Grupo a e Demais Usuários
Art. 293. A distribuidora deve faturar o consumo de energia elétrica ativa da unidade consumidora do grupo A, e, caso aplicável, das instalações dos demais usuários, exceto nos casos de opção de faturamento pelo grupo B, pela seguinte fórmula:
§ 1º Para consumidor livre ou especial, quando o montante de energia elétrica ativa medida for maior que o produto do número de horas do ciclo pelo limite estabelecido para a energia elétrica ativa contratada, fixado em MWmédio, a distribuidora deve faturar a energia elétrica ativa por:
em que:
FEA(p) = faturamento da energia elétrica ativa, por posto tarifário "p", em Reais (R$); MWmédioCONTRATADO = limite estabelecido para a energia elétrica ativa contratada, fixado em MWmédio para cada ciclo de faturamento; e EEAM(p) = montante de energia elétrica ativa medido em cada posto tarifário "p" do ciclo de faturamento, em megawatt-hora (MWh); EEAMCICLO = montante de energia elétrica ativa medido no ciclo de faturamento, em megawatt-hora (MWh); TECOMP(p) = para o consumidor livre ou especial com CCER celebrado, tarifa de energia "TE", por posto tarifário "p", aplicáveis aos subgrupos
do grupo A, em Reais por megawatt-hora (R$/MWh) ou, para as demais unidades consumidoras, a tarifa final de energia elétrica ativa homologada por posto tarifário "p";
p = posto tarifário, ponta ou fora de ponta, para as modalidades tarifárias horárias.
§ 2º Para fins de faturamento, na impossibilidade de avaliação do consumo nos postos tarifários ponta e fora de ponta, esta segmentação deve ser efetuada proporcionalmente ao número de horas de cada segmento.
§ 3º (Revogado pela Resolução Normativa nº 1174/2026)
§ 4º Para unidade consumidora participante do SCEE e faturada no grupo A, para aplicação da regra estabelecida no caput , a energia compensada no ciclo de faturamento deve ser:
I - faturada conforme os arts. 655-G a 655-S; e
II - deduzida dos montantes de energia elétrica ativa medidos em cada posto horário. (Redação acrescida pela Resolução Normativa nº 1059/2023)

[5] REN ANEEL nº 1.000/2021, Art. 304 (inciso II a § 3º) (p. 87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 304. A distribuidora deve cobrar o montante de energia elétrica e demanda de potência reativas excedentes da unidade consumidora do grupo A, incluindo a que optar pelo faturamento com a aplicação da tarifa do grupo B, conforme as seguintes equações:
§ 1º Para a apuração do ERE e DRE(p), deve-se considerar:
II - no período diário complementar ao definido no inciso I: apenas os fatores de potência "fT" menores que 0,92 indutivo, verificados em cada intervalo de uma hora "T".
§ 2º A distribuidora deve informar ao consumidor o período de 6 horas definido no inciso I do § 1º com antecedência de pelo menos um ciclo completo de faturamento.
§ 3º Na cobrança da demanda de potência reativa excedente, quando o VRDRE for nulo, a distribuidora deve utilizar valor correspondente ao nível de tensão imediatamente inferior.

[6] REN ANEEL nº 1.000/2021, Art. 23 (caput a § 2º) (p. 11)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção II – Da Tensão de Conexão
Art. 23. A distribuidora deve definir o grupo e o nível de tensão de conexão ao sistema elétrico, observados os critérios a seguir:
I - para unidade consumidora:
a) Grupo B, com tensão menor que 2,3 kV em rede aérea: se a carga e a potência de geração instalada na unidade consumidora forem iguais ou menores que 75 kW;
b) Grupo B, com tensão menor que 2,3 kV em sistema subterrâneo: até o limite de potência instalada, conforme padrão de atendimento da distribuidora, observado o direito de opção para o subgrupo AS do Grupo A disposto no § 3º;
c) Grupo A, com tensão maior ou igual a 2,3 kV e menor que 69 kV: se a carga ou a potência instalada de geração na unidade consumidora forem maiores que 75 kW e a maior demanda a ser contratada for menor ou igual a 2.500 kW; e
d) Grupo A, com tensão maior ou igual a 69 kV: se a maior demanda a ser contratada for maior que 2.500 kW;
II - para central geradora, preservada a confiabilidade e a segurança operativa do sistema elétrico, devem ser observadas as seguintes faixas de tensão de conexão:
a) potência instalada menor ou igual a 75 kW: tensão menor que 2,3 kV;
b) potência instalada maior que 75 kW e menor ou igual a 500 kW: tensão menor que 2,3 kV ou tensão maior ou igual a 2,3 kV e menor que a 69 kV;
c) potência instalada maior que 500 kW e menor ou igual a 30 MW: tensão maior ou igual a 2,3 kV; e
d) potência instalada maior que 30 MW: tensão maior ou igual a 69 kV;
III - para demais usuários: definido a partir do estudo realizado pela distribuidora, considerando as características técnicas da rede e a disponibilidade necessária.
§ 1º Unidade consumidora com carga e/ou geração maior que 50 kW e menor ou igual a 75 kW pode ser enquadrada no Grupo A, desde que tenha potencial de prejudicar a prestação do serviço a outros consumidores e demais usuários, e seja justificado no estudo da distribuidora. (Redação dada pela Resolução Normativa nº 1059/2023)
§ 2º Instalações de uso coletivo em edificações de múltiplas unidades consumidoras e que possuam carga maior que 75 kW podem ser enquadradas no Grupo B, desde que satisfeitas as seguintes condições:
I - mais que 50% das unidades da edificação se enquadrem no Grupo B;

Pergunta (repetida): Até que potência de transformação uma unidade do grupo A pode optar pelo faturamento com tarifa do grupo B?
Em termos da norma, a pergunta trata de: opção de faturamento com tarifa do grupo B, potência nominal dos transformadores, kVA

# q48

Pergunta: Tenho um sítio com transformador de 75 kVA ligado em média tensão. Posso pagar tarifa de baixa tensão?
Em termos da norma, a pergunta trata de: opção de faturamento com tarifa do grupo B, unidade consumidora do grupo A, potência dos transformadores

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 292 (p. 83)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção III – Da Opção de Faturamento no Grupo b
Art. 292. O consumidor pode optar por faturamento com aplicação da tarifa do grupo B para sua unidade consumidora do grupo A, desde que atendido um dos seguintes critérios:
I - a soma das potências nominais dos transformadores da unidade consumidora for menor ou igual a 112,5 kVA;
II - a soma das potências nominais dos transformadores da unidade consumidora for menor ou igual a 1.125 kVA, se classificada na subclasse cooperativa de eletrificação rural;
III - a atividade desenvolvida na unidade consumidora for a exploração de serviços de hotelaria ou pousada e estiver localizada em área de veraneio ou turismo, independentemente da potência nominal total dos transformadores; ou
IV - a carga instalada dos refletores utilizados na iluminação for maior ou igual a 2/3 da carga instalada total em instalações permanentes para a prática de atividades esportivas ou parques de exposições agropecuárias.
§ 1º Considera-se área de veraneio ou turismo aquela oficialmente reconhecida como estância balneária, hidromineral, climática ou turística.
§ 2º A aplicação da tarifa do grupo B ou o retorno ao faturamento com aplicação de tarifa do grupo A devem ser realizados até o segundo ciclo de faturamento subsequente à formalização da opção de faturamento.
§ 3º Para unidade consumidora participante do SCEE, a opção de que trata o caput pode ser efetuada desde que atendidos, de forma conjunta, os seguintes critérios:
I - possuir microgeração ou minigeração distribuída na unidade consumidora;
II - a soma das potências nominais dos transformadores da unidade consumidora for menor ou igual a 112,5 kVA; e
III - não haver alocação ou recebimento de excedentes de energia em unidade consumidora distinta de onde ocorreu a geração de energia elétrica. (Redação dada pela Resolução Normativa nº 1059/2023)

[2] REN ANEEL nº 1.000/2021, Art. 23 (caput a § 2º) (p. 11)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção II – Da Tensão de Conexão
Art. 23. A distribuidora deve definir o grupo e o nível de tensão de conexão ao sistema elétrico, observados os critérios a seguir:
I - para unidade consumidora:
a) Grupo B, com tensão menor que 2,3 kV em rede aérea: se a carga e a potência de geração instalada na unidade consumidora forem iguais ou menores que 75 kW;
b) Grupo B, com tensão menor que 2,3 kV em sistema subterrâneo: até o limite de potência instalada, conforme padrão de atendimento da distribuidora, observado o direito de opção para o subgrupo AS do Grupo A disposto no § 3º;
c) Grupo A, com tensão maior ou igual a 2,3 kV e menor que 69 kV: se a carga ou a potência instalada de geração na unidade consumidora forem maiores que 75 kW e a maior demanda a ser contratada for menor ou igual a 2.500 kW; e
d) Grupo A, com tensão maior ou igual a 69 kV: se a maior demanda a ser contratada for maior que 2.500 kW;
II - para central geradora, preservada a confiabilidade e a segurança operativa do sistema elétrico, devem ser observadas as seguintes faixas de tensão de conexão:
a) potência instalada menor ou igual a 75 kW: tensão menor que 2,3 kV;
b) potência instalada maior que 75 kW e menor ou igual a 500 kW: tensão menor que 2,3 kV ou tensão maior ou igual a 2,3 kV e menor que a 69 kV;
c) potência instalada maior que 500 kW e menor ou igual a 30 MW: tensão maior ou igual a 2,3 kV; e
d) potência instalada maior que 30 MW: tensão maior ou igual a 69 kV;
III - para demais usuários: definido a partir do estudo realizado pela distribuidora, considerando as características técnicas da rede e a disponibilidade necessária.
§ 1º Unidade consumidora com carga e/ou geração maior que 50 kW e menor ou igual a 75 kW pode ser enquadrada no Grupo A, desde que tenha potencial de prejudicar a prestação do serviço a outros consumidores e demais usuários, e seja justificado no estudo da distribuidora. (Redação dada pela Resolução Normativa nº 1059/2023)
§ 2º Instalações de uso coletivo em edificações de múltiplas unidades consumidoras e que possuam carga maior que 75 kW podem ser enquadradas no Grupo B, desde que satisfeitas as seguintes condições:
I - mais que 50% das unidades da edificação se enquadrem no Grupo B;

[3] REN ANEEL nº 1.000/2021, Art. 220 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 220. A unidade consumidora do grupo A deve ser enquadrada nas seguintes modalidades tarifárias:
I - no caso de tensão de conexão maior ou igual a 69 kV: horária azul; e
II - no caso de tensão de conexão menor que 69 kV: horária azul ou verde, de acordo com a opção do consumidor.
§ 1º Para unidade consumidora do grupo A com opção de faturamento no grupo B aplicam-se as disposições do art. 219.
§ 2º A distribuidora deve enquadrar a unidade consumidora da subclasse cooperativa de eletrificação rural na modalidade tarifária horária azul ou verde mediante opção do consumidor.

[4] REN ANEEL nº 1.000/2021, Art. 23 (inciso II a § 6º) (p. 11)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção II – Da Tensão de Conexão
Art. 23. A distribuidora deve definir o grupo e o nível de tensão de conexão ao sistema elétrico, observados os critérios a seguir:
§ 2º Instalações de uso coletivo em edificações de múltiplas unidades consumidoras e que possuam carga maior que 75 kW podem ser enquadradas no Grupo B, desde que satisfeitas as seguintes condições:
II - existência de solicitação ou concordância do consumidor; e
III - a distribuidora avalie a viabilidade por meio de realização de estudo.
§ 3º O consumidor pode optar pela mudança para o subgrupo AS do grupo A, caso a unidade consumidora tiver carga instalada maior que 75 kW e for atendida por sistema subterrâneo de distribuição em tensão menor que 2,3 kV.
§ 4º O consumidor e demais usuários podem solicitar conexão em tensão diferente das estabelecidas neste artigo, que será objeto de estudo de viabilidade e de custos pela distribuidora.
§ 5º Na conexão de unidade consumidora, a distribuidora somente pode definir tensão de conexão diferente da disposta neste artigo por indicação do estudo realizado e após concordância do consumidor.
§ 6º Unidade consumidora com minigeração distribuída deve ser enquadrada no Grupo A, observadas as disposições do inciso I do caput . (Redação acrescida pela Resolução Normativa nº 1059/2023)

[5] REN ANEEL nº 1.000/2021, Art. 2º (incisos XLVI a LI) (pp. 2-7)
Localização: Título I – Parte geral › Capítulo I – Das disposições gerais › Seção II – Das Definições
Art. 2º Para os fins e efeitos desta Resolução , são adotadas as seguintes definições:
XLVI - sistema de medição para faturamento: sistema composto por medidor principal, demais equipamentos necessários para a realização da medição para faturamento e, caso existentes, medidor de retaguarda, transformadores para instrumentos (transformadores de potencial e de corrente), canais de comunicação e sistemas de coleta de dados;
XLVII - sistema individual de geração de energia elétrica com fonte intermitente - SIGFI: sistema de geração de energia elétrica exclusivamente por meio de fonte de energia renovável intermitente, utilizado para o atendimento de uma unidade consumidora;
XLVIII - subestação: parte do sistema de potência que compreende os dispositivos de manobra, controle, proteção, transformação e demais equipamentos, condutores e acessórios, abrangendo as obras civis e estruturas de montagem;
XLIX - tarifa: valor monetário estabelecido pela ANEEL, fixado em R$ (Reais) por unidade de energia elétrica ou de demanda de potência, sendo:
a) tarifa de energia - TE: valor monetário unitário determinado pela ANEEL, em R$/MWh (reais por megawatt-hora), utilizado para o faturamento mensal do consumo de energia; e
b) tarifa de uso do sistema de distribuição - TUSD: valor monetário unitário determinado pela ANEEL, em R$/MWh (reais por megawatt-hora) ou em R$/kW (reais por quilowatt), utilizado para o faturamento mensal do consumidor e demais usuários do sistema de distribuição de energia elétrica pelo uso do sistema;
L - unidade consumidora: conjunto composto por instalações, ramal de entrada, equipamentos elétricos, condutores, acessórios e, no caso de conexão em tensão maior ou igual a 2,3 kV, a subestação, sendo caracterizado por:
a) recebimento de energia elétrica em apenas um ponto de conexão;
b) medição individualizada;
c) pertencente a um único consumidor; e
d) localizado em um mesmo imóvel ou em imóveis contíguos;
LI - usuário: pessoa física ou jurídica que se beneficia ou utiliza, efetiva ou potencialmente, do serviço público de distribuição de energia elétrica, a exemplo de consumidor, gerador, produtor independente, autoprodutor, armazenador autônomo, outra distribuidora e agente
importador ou exportador. (Redação dada pela Resolução Normativa nº 1162/2026)

[6] REN ANEEL nº 1.000/2021, Art. 293 (pp. 83-84)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção IV – Do Faturamento do Grupo a e Demais Usuários
Art. 293. A distribuidora deve faturar o consumo de energia elétrica ativa da unidade consumidora do grupo A, e, caso aplicável, das instalações dos demais usuários, exceto nos casos de opção de faturamento pelo grupo B, pela seguinte fórmula:
§ 1º Para consumidor livre ou especial, quando o montante de energia elétrica ativa medida for maior que o produto do número de horas do ciclo pelo limite estabelecido para a energia elétrica ativa contratada, fixado em MWmédio, a distribuidora deve faturar a energia elétrica ativa por:
em que:
FEA(p) = faturamento da energia elétrica ativa, por posto tarifário "p", em Reais (R$); MWmédioCONTRATADO = limite estabelecido para a energia elétrica ativa contratada, fixado em MWmédio para cada ciclo de faturamento; e EEAM(p) = montante de energia elétrica ativa medido em cada posto tarifário "p" do ciclo de faturamento, em megawatt-hora (MWh); EEAMCICLO = montante de energia elétrica ativa medido no ciclo de faturamento, em megawatt-hora (MWh); TECOMP(p) = para o consumidor livre ou especial com CCER celebrado, tarifa de energia "TE", por posto tarifário "p", aplicáveis aos subgrupos
do grupo A, em Reais por megawatt-hora (R$/MWh) ou, para as demais unidades consumidoras, a tarifa final de energia elétrica ativa homologada por posto tarifário "p";
p = posto tarifário, ponta ou fora de ponta, para as modalidades tarifárias horárias.
§ 2º Para fins de faturamento, na impossibilidade de avaliação do consumo nos postos tarifários ponta e fora de ponta, esta segmentação deve ser efetuada proporcionalmente ao número de horas de cada segmento.
§ 3º (Revogado pela Resolução Normativa nº 1174/2026)
§ 4º Para unidade consumidora participante do SCEE e faturada no grupo A, para aplicação da regra estabelecida no caput , a energia compensada no ciclo de faturamento deve ser:
I - faturada conforme os arts. 655-G a 655-S; e
II - deduzida dos montantes de energia elétrica ativa medidos em cada posto horário. (Redação acrescida pela Resolução Normativa nº 1059/2023)

Pergunta (repetida): Tenho um sítio com transformador de 75 kVA ligado em média tensão. Posso pagar tarifa de baixa tensão?
Em termos da norma, a pergunta trata de: opção de faturamento com tarifa do grupo B, unidade consumidora do grupo A, potência dos transformadores

# q49

Pergunta: Qual a demanda mínima que um consumidor do grupo A precisa contratar?
Em termos da norma, a pergunta trata de: demanda contratada, valor mínimo, grupo A, kW

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 148 (pp. 49-50)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção II – Da Contratação
Art. 148. A contratação da demanda por consumidor deve observar, em pelo menos um dos postos tarifários, os seguintes valores mínimos:
I - (Revogado pela Resolução Normativa nº 1174/2026)
II - para consumidor especial: 500 kW; e
III - para os demais consumidores do grupo A, inclusive cada unidade consumidora que integre comunhão de interesses de fato ou de direito de consumidores especiais e outros usuários: 30 kW.
§ 1º A contratação de demanda não se aplica à unidade consumidora do grupo A que opta pela aplicação de tarifas do grupo B.
§ 2º Para unidade consumidora com microgeração ou minigeração distribuída, deve ser observado o disposto no Capítulo XI do Título II. (Redação dada pela Resolução Normativa nº 1059/2023)
§ 3º No caso de unidade consumidora com SAE colocalizado, sem microgeração e minigeração distribuída, não é permitida a injeção de potência na rede, devendo a demanda contratada de injeção ser definida como zero. (Redação acrescida pela Resolução Normativa nº
1162/2026)

[2] REN ANEEL nº 1.000/2021, Art. 23 (caput a § 2º) (p. 11)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção II – Da Tensão de Conexão
Art. 23. A distribuidora deve definir o grupo e o nível de tensão de conexão ao sistema elétrico, observados os critérios a seguir:
I - para unidade consumidora:
a) Grupo B, com tensão menor que 2,3 kV em rede aérea: se a carga e a potência de geração instalada na unidade consumidora forem iguais ou menores que 75 kW;
b) Grupo B, com tensão menor que 2,3 kV em sistema subterrâneo: até o limite de potência instalada, conforme padrão de atendimento da distribuidora, observado o direito de opção para o subgrupo AS do Grupo A disposto no § 3º;
c) Grupo A, com tensão maior ou igual a 2,3 kV e menor que 69 kV: se a carga ou a potência instalada de geração na unidade consumidora forem maiores que 75 kW e a maior demanda a ser contratada for menor ou igual a 2.500 kW; e
d) Grupo A, com tensão maior ou igual a 69 kV: se a maior demanda a ser contratada for maior que 2.500 kW;
II - para central geradora, preservada a confiabilidade e a segurança operativa do sistema elétrico, devem ser observadas as seguintes faixas de tensão de conexão:
a) potência instalada menor ou igual a 75 kW: tensão menor que 2,3 kV;
b) potência instalada maior que 75 kW e menor ou igual a 500 kW: tensão menor que 2,3 kV ou tensão maior ou igual a 2,3 kV e menor que a 69 kV;
c) potência instalada maior que 500 kW e menor ou igual a 30 MW: tensão maior ou igual a 2,3 kV; e
d) potência instalada maior que 30 MW: tensão maior ou igual a 69 kV;
III - para demais usuários: definido a partir do estudo realizado pela distribuidora, considerando as características técnicas da rede e a disponibilidade necessária.
§ 1º Unidade consumidora com carga e/ou geração maior que 50 kW e menor ou igual a 75 kW pode ser enquadrada no Grupo A, desde que tenha potencial de prejudicar a prestação do serviço a outros consumidores e demais usuários, e seja justificado no estudo da distribuidora. (Redação dada pela Resolução Normativa nº 1059/2023)
§ 2º Instalações de uso coletivo em edificações de múltiplas unidades consumidoras e que possuam carga maior que 75 kW podem ser enquadradas no Grupo B, desde que satisfeitas as seguintes condições:
I - mais que 50% das unidades da edificação se enquadrem no Grupo B;

[3] REN ANEEL nº 1.000/2021, Art. 149-A (p. 50)
Localização: Título I – Parte geral › Capítulo IV – Do contrato de uso do sistema de distribuição › Seção II – Da Contratação
Art. 149-A A demanda contratada para SAE autônomo deve ser:
I - a demanda contratada de consumo das instalações, observada a modalidade tarifária aplicável; e
II - a demanda contratada de injeção, que deve ser o valor de sua potência máxima de descarga, medida em kW, a qual deve ter valor maior ou igual à diferença entre a potência máxima de descarga do sistema de armazenamento, em corrente alternada, e a carga própria.
Parágrafo único. Para o SAE autônomo que se submeta, voluntariamente, a despacho integral pelo Operador Nacional do Sistema Elétrico - ONS, tanto no consumo quanto na injeção, conforme disposto nas Regras de Transmissão, a demanda contratada de consumo deverá ser definida como zero (Redação acrescida pela Resolução Normativa nº 1162/2026)

[4] REN ANEEL nº 1.000/2021, Art. 23 (inciso II a § 6º) (p. 11)
Localização: Título I – Parte geral › Capítulo II – Da conexão › Seção II – Da Tensão de Conexão
Art. 23. A distribuidora deve definir o grupo e o nível de tensão de conexão ao sistema elétrico, observados os critérios a seguir:
§ 2º Instalações de uso coletivo em edificações de múltiplas unidades consumidoras e que possuam carga maior que 75 kW podem ser enquadradas no Grupo B, desde que satisfeitas as seguintes condições:
II - existência de solicitação ou concordância do consumidor; e
III - a distribuidora avalie a viabilidade por meio de realização de estudo.
§ 3º O consumidor pode optar pela mudança para o subgrupo AS do grupo A, caso a unidade consumidora tiver carga instalada maior que 75 kW e for atendida por sistema subterrâneo de distribuição em tensão menor que 2,3 kV.
§ 4º O consumidor e demais usuários podem solicitar conexão em tensão diferente das estabelecidas neste artigo, que será objeto de estudo de viabilidade e de custos pela distribuidora.
§ 5º Na conexão de unidade consumidora, a distribuidora somente pode definir tensão de conexão diferente da disposta neste artigo por indicação do estudo realizado e após concordância do consumidor.
§ 6º Unidade consumidora com minigeração distribuída deve ser enquadrada no Grupo A, observadas as disposições do inciso I do caput . (Redação acrescida pela Resolução Normativa nº 1059/2023)

[5] REN ANEEL nº 1.000/2021, Art. 127 (§§ 6º a 7º) (pp. 41-42)
Localização: Título I – Parte geral › Capítulo III – Dos contratos - disposições gerais › Seção II – Dos Contratos do Grupo a e Dos Demais Usuários
Art. 127. A distribuidora deve celebrar com o consumidor responsável por unidade consumidora do grupo A e demais usuários, com exceção das unidades consumidoras do Grupo B, os seguintes contratos:
I-Contrato de Uso do Sistema de Distribuição - CUSD; e
II-Contrato de Compra de Energia Regulada - CCER, caso aplicável.
§ 6º No caso de conexão de central geradora, de SAE autônomo, de instalações de conexão de outra distribuidora, de instalações de agente importador ou exportador e de unidade consumidora com minigeração distribuída, deve ser celebrado o acordo operativo disposto no Módulo 3 do PRODIST. (Redação dada pela Resolução Normativa nº 1162/2026)
§ 7º No caso de unidade consumidora com microgeração distribuída deve ser entregue o "Relacionamento Operacional" disposto no Módulo 3 do PRODIST.

[6] REN ANEEL nº 1.000/2021, Art. 300 (pp. 85-86)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VI – Do Faturamento da Demanda Complementar
Art. 300. A unidade consumidora do grupo A da classe rural e a reconhecida como sazonal devem pagar demandas complementares se não registrarem por posto tarifário, a cada 12 ciclos de faturamento, no mínimo três demandas faturadas maiores ou iguais às contratadas, observadas as seguintes condições:
I - a distribuidora deve verificar o disposto no caput a cada 12 ciclos, a partir do início da vigência dos contratos ou do reconhecimento da sazonalidade;
II - as demandas complementares devem ser cobradas, por posto tarifário, em número igual ao de ciclos em que não tenha sido verificado o mínimo de três demandas disposto no caput ;
III - as demandas complementares devem ser obtidas pelas maiores diferenças entre as demandas contratadas e as demandas faturadas no período analisado, por posto tarifário, excluindo os ciclos em que o critério foi satisfeito;
IV - a cobrança deve ser adicionada ao faturamento regular; e
V - devem ser consideradas as demandas efetivamente contratadas a cada ciclo, por posto tarifário, ainda que tenha ocorrido a alteração
das demandas contratadas no decorrer do período avaliado.

Pergunta (repetida): Qual a demanda mínima que um consumidor do grupo A precisa contratar?
Em termos da norma, a pergunta trata de: demanda contratada, valor mínimo, grupo A, kW

# q50

Pergunta: Quantos postos tarifários tem a tarifa branca?
Em termos da norma, a pergunta trata de: modalidade tarifária horária branca, postos tarifários, ponta, intermediário, fora de ponta

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 212 (p. 71)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção II – Das Modalidades Tarifárias Horárias
Art. 212. A modalidade tarifária horária branca é caracterizada por tarifas diferenciadas de consumo de energia elétrica de acordo com as horas de utilização do dia, sendo segmentada em três postos tarifários:
I - uma tarifa para o posto tarifário ponta;
II - uma tarifa para o posto tarifário intermediário; e
III - uma tarifa para o posto tarifário fora de ponta.

[2] REN ANEEL nº 1.000/2021, Art. 226 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção V – Dos Postos Tarifários Horários
Art. 226. A distribuidora pode aplicar mais de um posto tarifário de ponta, intermediário e fora de ponta em sua área de atuação em decorrência:
I - das características operacionais de cada subsistema elétrico; ou
II - da necessidade de estimular a mudança do perfil de carga de unidades consumidoras.
§ 1º A distribuidora deve observar as seguintes condições:
I - a definição de um posto tarifário ponta diferenciado para cada subsistema elétrico, com adesão compulsória do consumidor atendido pela modalidade tarifária horária; e
II - a definição de um posto tarifário ponta específico para determinadas unidades consumidoras, desde que aceito pelos consumidores.
§ 2º A aplicação do disposto neste artigo depende de aprovação prévia da ANEEL.

[3] REN ANEEL nº 1.000/2021, Art. 214 (pp. 71-72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção II – Das Modalidades Tarifárias Horárias
Art. 214. A modalidade tarifária horária azul é caracterizada por:
I - uma tarifa para a demanda para o posto tarifário ponta;
II - uma tarifa para a demanda para o posto tarifário fora de ponta;
III - uma tarifa para o consumo de energia elétrica para o posto tarifário ponta; e
IV - uma tarifa para o consumo de energia elétrica para o posto tarifário fora de ponta.

[4] REN ANEEL nº 1.000/2021, Art. 227 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção V – Dos Postos Tarifários Horários
Art. 227. A distribuidora pode definir postos tarifários ponta e fora de ponta de forma dinâmica, em horários e dias da semana distintos dos homologados pela ANEEL, desde que satisfeitos os seguintes requisitos:
I - existência de acordo com o consumidor;
II - aprovação prévia da ANEEL para cada unidade consumidora, desde que os benefícios sistêmicos sejam evidenciados em estudos elaborados pela distribuidora; e
III - o posto tarifário ponta deve ter duração de 3 horas consecutivas e ser aplicado em 5 dias da semana.

[5] REN ANEEL nº 1.000/2021, Art. 225 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção V – Dos Postos Tarifários Horários
Art. 225. A distribuidora deve aplicar os postos tarifários ponta, intermediário e fora de ponta homologados pela ANEEL em sua revisão tarifária periódica.

[6] REN ANEEL nº 1.000/2021, Art. 222 (pp. 72-73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 222. A distribuidora deve atender as solicitações de enquadramento na modalidade tarifária horária branca, observando:
I - o prazo de até 30 dias, no caso de unidade consumidora atendida; ou
II - os prazos e procedimentos para conexão dispostos no Capítulo II, no caso de novas solicitações de conexão.
§ 1º As solicitações da modalidade tarifária horária branca devem ser formalizadas por meio que possa ser comprovado.
§ 2º A adesão à tarifa branca de unidade consumidora do grupo A com opção de faturamento pelo grupo B deve ser feita por meio de aditivo contratual.

Pergunta (repetida): Quantos postos tarifários tem a tarifa branca?
Em termos da norma, a pergunta trata de: modalidade tarifária horária branca, postos tarifários, ponta, intermediário, fora de ponta

# q51

Pergunta: Em que horário a distribuidora apura o reativo capacitivo excedente?
Em termos da norma, a pergunta trata de: energia reativa excedente, fator de potência capacitivo, período de 6 horas, 23h30, 6h30

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 304 (caput a inciso I) (p. 87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 304. A distribuidora deve cobrar o montante de energia elétrica e demanda de potência reativas excedentes da unidade consumidora do grupo A, incluindo a que optar pelo faturamento com a aplicação da tarifa do grupo B, conforme as seguintes equações:
em que:
ERE = valor correspondente à energia elétrica reativa excedente à quantidade permitida pelo fator de potência de referência "fR", no período de faturamento, em Reais (R$); EEAM = montante de energia elétrica ativa medida em cada intervalo "T" de uma hora, durante o período de faturamento, em megawatt-T hora (MWh); f = fator de potência de referência igual a 0,92;R f = fator de potência da unidade consumidora, calculado em cada intervalo "T" de uma hora, durante o período de faturamento, observadasT as definições dispostas nos incisos I e II do § 1º; VRERE = valor de referência equivalente à tarifa de energia "TE" da bandeira verde aplicável ao subgrupo B1, em Reais por megawatt-hora (R$/MWh);
DRE(p) = valor, por posto tarifário "p", correspondente à demanda de potência reativa excedente à quantidade permitida pelo fator de potência de referência "fR" no período de faturamento, em Reais (R$); DAM = demanda de potência ativa medida no intervalo de integralização de uma hora "T", durante o período de faturamento, em quilowattT (kW);
DAF(p) = demanda de potência ativa faturável, em cada posto tarifário "p" no período de faturamento, em quilowatt (kW);
VRDRE = valor de referência, em Reais por quilowatt (R$/kW), equivalente às tarifas de demanda de potência - para o posto tarifário fora de ponta - das tarifas aplicáveis aos subgrupos do grupo A para a modalidade tarifária horária azul; MAX = função que identifica o valor máximo da equação, dentro dos parênteses correspondentes, em cada posto tarifário "p"; T = intervalo de uma hora, no período de faturamento;
p = posto tarifário ponta ou fora de ponta para as modalidades tarifárias horárias;
n = número de intervalos de integralização "T", por posto tarifário "p", no período de faturamento.
§ 1º Para a apuração do ERE e DRE(p), deve-se considerar:
I - no período de 6 horas consecutivas, definido pela distribuidora entre as 23h30 e 6h30: apenas os fatores de potência "fT" menores que 0,92 capacitivo, verificados em cada intervalo de uma hora "T"; e

[2] REN ANEEL nº 1.000/2021, Art. 304 (inciso II a § 3º) (p. 87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 304. A distribuidora deve cobrar o montante de energia elétrica e demanda de potência reativas excedentes da unidade consumidora do grupo A, incluindo a que optar pelo faturamento com a aplicação da tarifa do grupo B, conforme as seguintes equações:
§ 1º Para a apuração do ERE e DRE(p), deve-se considerar:
II - no período diário complementar ao definido no inciso I: apenas os fatores de potência "fT" menores que 0,92 indutivo, verificados em cada intervalo de uma hora "T".
§ 2º A distribuidora deve informar ao consumidor o período de 6 horas definido no inciso I do § 1º com antecedência de pelo menos um ciclo completo de faturamento.
§ 3º Na cobrança da demanda de potência reativa excedente, quando o VRDRE for nulo, a distribuidora deve utilizar valor correspondente ao nível de tensão imediatamente inferior.

[3] REN ANEEL nº 1.000/2021, Art. 303 (p. 87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 303. A distribuidora não pode cobrar a unidade consumidora do grupo B, que não tem fator de potência de referência, pelo consumo de energia elétrica reativa excedente.

[4] REN ANEEL nº 1.000/2021, Art. 302 (pp. 86-87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção VIII – Do Fator de Potência e do Reativo Excedente
Art. 302. O fator de potência de referência "fR", indutivo ou capacitivo, tem como limite mínimo permitido o valor de 0,92 para a unidade
consumidora do grupo A.

[5] PRODIST Módulo 8, Seção 8.1, itens 3.3 a 3.3.1 (p. 13)
Localização: Seção 8.1 – Qualidade do produto › 3 Fator de potência › 3.3 Definição de excedentes reativos
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
3.3 Definição de excedentes reativos
3.3.1 O excedente reativo deve ser calculado com o auxílio de equações definidas em regulamento específico da ANEEL.

[6] PRODIST Módulo 8, Seção 8.1, itens 3 a 3.2.3 (p. 13)
Localização: Seção 8.1 – Qualidade do produto › 3 Fator de potência
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
3 FATOR DE POTÊNCIA
3.1 Caracterização do fenômeno e parâmetros
3.1.1 O valor do fator de potência deve ser calculado a partir dos valores registrados das potências ativa e reativa (P, Q) ou das respectivas energias (EA, ER), utilizando-se as seguintes fórmulas:
P EA fp = ou P 2 + Q 2 EA 2 + ER 2
3.1.2 O controle do fator de potência deve ser efetuado por medição permanente e obrigatória no caso de unidades consumidoras atendidas pelo SDMT e SDAT e nas conexões entre distribuidoras, ou por medição individual permanente e facultativa nos casos de unidades consumidoras do Grupo B com instalações conectadas pelo SDBT, observando do disposto em regulamentação.
3.1.3 O resultado das medições deve ser mantido, por período mínimo de 5 (cinco) anos, em arquivo na distribuidora.
3.2 Valores de referência
3.2.1 Para unidade consumidora ou conexão entre distribuidoras com tensão inferior a 230 kV, o fator de potência no ponto de conexão deve estar compreendido entre 0,92 (noventa e dois centésimos) e 1,00 (um) indutivo ou 1,00 (um) e 0,92 (noventa e dois centésimos) capacitivo, de acordo com regulamentação vigente.
3.2.2 Para unidade consumidora acessante da Rede Básica os padrões deverão seguir o determinado no Procedimento de Rede.
3.2.3 Para central geradora, o fator de potência deve estar compreendido entre os valores estabelecidos nos Procedimentos de Rede.

Pergunta (repetida): Em que horário a distribuidora apura o reativo capacitivo excedente?
Em termos da norma, a pergunta trata de: energia reativa excedente, fator de potência capacitivo, período de 6 horas, 23h30, 6h30

# q52

Pergunta: Se a minha demanda contratada mudar, a distribuidora pode mudar minha modalidade tarifária?
Em termos da norma, a pergunta trata de: alteração da modalidade tarifária, alteração na demanda contratada, novo enquadramento

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 221 (p. 72)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 221. A distribuidora deve alterar a modalidade tarifária nos seguintes casos:
I - a pedido do consumidor, desde que:
a) nos 12 últimos ciclos de faturamento não tenha ocorrido alteração;
b) o pedido seja apresentado em até 3 ciclos completos de faturamento posteriores à revisão tarifária da distribuidora; ou c) enquadramento na modalidade tarifária horária branca, observadas as disposições dos arts. 222 e 223.
II - caso ocorra alteração na demanda contratada, na tensão de conexão ou na opção de faturamento que impliquem novo enquadramento.

[2] REN ANEEL nº 1.000/2021, Art. 224 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 224. A distribuidora deve informar as modalidades tarifárias disponíveis para faturamento quando da solicitação de conexão, mudança de grupo tarifário ou sempre que solicitado, cabendo ao consumidor formalizar sua opção.
Parágrafo único. A distribuidora deve orientar o consumidor sobre os possíveis impactos da opção pela tarifa branca, alertando nos casos em que o consumo medido for menor que os valores do custo de disponibilidade.

[3] REN ANEEL nº 1.000/2021, Art. 223 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 223. O consumidor que aderiu à modalidade tarifária horária branca pode solicitar o retorno à modalidade tarifária convencional a qualquer tempo, devendo a distribuidora providenciá-lo em até 30 dias.
Parágrafo único. Exercido o direito disposto no caput , nova adesão à tarifa branca só pode ocorrer após o prazo de 180 dias ou, a critério da distribuidora, em prazo menor.

[4] REN ANEEL nº 1.000/2021, Art. 311 (p. 89)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção XI – Do Período de Testes e Ajustes
Art. 311. A distribuidora deve aplicar o período de testes para unidade consumidora para permitir a adequação da demanda contratada de consumo e a escolha da modalidade tarifária, nas seguintes situações: (Redação dada pela Resolução Normativa nº 1059/2023)
I - início do fornecimento de energia elétrica;
II - mudança para faturamento aplicável à unidade consumidora do grupo A, cuja opção anterior tenha sido por faturamento do grupo B;
III - enquadramento na modalidade tarifária horária azul; e
IV - acréscimo de demanda, quando maior que 5% da contratada.
Parágrafo único. Quando do enquadramento na modalidade tarifária horária azul, o período de testes abrangerá exclusivamente o montante contratado para o posto tarifário ponta.

[5] REN ANEEL nº 1.000/2021, Art. 204 (p. 70)
Localização: Título I – Parte geral › Capítulo VI – Das tarifas, classes e dos benefícios tarifários › Seção XIII – Da Classificação, Concessão e Manutenção Dos Benefícios Tarifários
Art. 204. Caso a classificação da unidade consumidora implique alteração da tarifa aplicável, a distribuidora deve:
I - informar a alteração por meio de mensagem na fatura de energia elétrica em que se efetivar a nova classificação; e
II - alterar o contrato, caso necessário.

[6] REN ANEEL nº 1.000/2021, Art. 222 (pp. 72-73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 222. A distribuidora deve atender as solicitações de enquadramento na modalidade tarifária horária branca, observando:
I - o prazo de até 30 dias, no caso de unidade consumidora atendida; ou
II - os prazos e procedimentos para conexão dispostos no Capítulo II, no caso de novas solicitações de conexão.
§ 1º As solicitações da modalidade tarifária horária branca devem ser formalizadas por meio que possa ser comprovado.
§ 2º A adesão à tarifa branca de unidade consumidora do grupo A com opção de faturamento pelo grupo B deve ser feita por meio de aditivo contratual.

Pergunta (repetida): Se a minha demanda contratada mudar, a distribuidora pode mudar minha modalidade tarifária?
Em termos da norma, a pergunta trata de: alteração da modalidade tarifária, alteração na demanda contratada, novo enquadramento

# q53

Pergunta: A distribuidora é obrigada a avisar o consumidor sobre os riscos da tarifa branca?
Em termos da norma, a pergunta trata de: orientação ao consumidor, impactos da tarifa branca, custo de disponibilidade

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 224 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 224. A distribuidora deve informar as modalidades tarifárias disponíveis para faturamento quando da solicitação de conexão, mudança de grupo tarifário ou sempre que solicitado, cabendo ao consumidor formalizar sua opção.
Parágrafo único. A distribuidora deve orientar o consumidor sobre os possíveis impactos da opção pela tarifa branca, alertando nos casos em que o consumo medido for menor que os valores do custo de disponibilidade.

[2] REN ANEEL nº 1.000/2021, Art. 223 (p. 73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 223. O consumidor que aderiu à modalidade tarifária horária branca pode solicitar o retorno à modalidade tarifária convencional a qualquer tempo, devendo a distribuidora providenciá-lo em até 30 dias.
Parágrafo único. Exercido o direito disposto no caput , nova adesão à tarifa branca só pode ocorrer após o prazo de 180 dias ou, a critério da distribuidora, em prazo menor.

[3] REN ANEEL nº 1.000/2021, Art. 222 (pp. 72-73)
Localização: Título I – Parte geral › Capítulo VII – Das modalidades tarifárias › Seção IV – Do Enquadramento
Art. 222. A distribuidora deve atender as solicitações de enquadramento na modalidade tarifária horária branca, observando:
I - o prazo de até 30 dias, no caso de unidade consumidora atendida; ou
II - os prazos e procedimentos para conexão dispostos no Capítulo II, no caso de novas solicitações de conexão.
§ 1º As solicitações da modalidade tarifária horária branca devem ser formalizadas por meio que possa ser comprovado.
§ 2º A adesão à tarifa branca de unidade consumidora do grupo A com opção de faturamento pelo grupo B deve ser feita por meio de aditivo contratual.

[4] REN ANEEL nº 1.000/2021, Art. 290 (p. 82)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção II – Do Faturamento do Grupo b
Art. 290. A distribuidora deve faturar a unidade consumidora do grupo B pelo maior valor obtido a partir do:
I - consumo de energia elétrica ativa; ou
II - custo de disponibilidade disposto no art. 291.
§ 1º Não se aplica o custo de disponibilidade no faturamento de unidades consumidoras:
I - da classe iluminação pública;
II - atendidas por meio de sistemas isolados do tipo SIGFI ou MIGDI; e
III - enquadradas na modalidade de pré-pagamento.
§ 2º A diferença resultante na aplicação do custo de disponibilidade não é passível de futura compensação.
§ 3º A distribuidora deve aplicar o benefício tarifário no custo de disponibilidade para unidade consumidora classificada nas subclasses residencial baixa renda.
§ 4º No caso da tarifa branca, o custo de disponibilidade deve ser calculado com a tarifa da modalidade tarifária convencional.
§ 5º Para unidade consumidora participante do SCEE e faturada no grupo B não se aplica o disposto no caput , devendo a distribuidora faturar conforme disposições dos arts. 655-G ao 655-S. (Redação acrescida pela Resolução Normativa nº 1059/2023)

[5] REN ANEEL nº 1.000/2021, Anexo I, Cláusula segunda (pp. 184-186)
Localização: Anexo I – Contrato de adesão - grupo b
CLÁUSULA SEGUNDA: DA VIGÊNCIA
4.3.3. ter a sua disposição as informações necessárias à realização da recarga de créditos no caso de perda ou extravio de comprovante de compra não utilizado;
4.3.4. ser informado sobre a quantidade de créditos disponíveis e avisado da proximidade dos créditos acabarem;
4.3.5. poder solicitar crédito de emergência, em qualquer dia da semana e horário;
4.3.6. receber, sempre que solicitado, demonstrativo de faturamento com informações consolidadas do valor total comprado, quantidade de créditos, datas e os valores das compras realizadas no mês de referência;
4.3.7. ter os créditos transferidos para outra unidade consumidora de sua titularidade ou a devolução desses créditos por meio de crédito em conta corrente ou ordem de pagamento nos casos de encerramento contratual.
4.4. O CONSUMIDOR na modalidade de PRÉ-PAGAMENTO e de PÓS-PAGAMENTO ELETRÔNICO deve:
4.4.1. ser orientado sobre a correta operação do sistema e da modalidade;
4.4.2. ter o medidor e demais equipamentos verificados e regularizados sem custos em casos de defeitos no prazo de até:
- 6 horas, no meio urbano;
- 24 horas, no meio rural; e
- 72 horas, no atendimento por sistema isolado SIGFI ou MIGDI.
CLÁUSULA QUINTA: DOS DEVERES DO CONSUMIDOR
5.1. São os principais deveres do CONSUMIDOR:
5.1.1. manter os dados cadastrais e de atividade exercida atualizados junto à DISTRIBUIDORA e solicitar as alterações quando necessário, em especial os dados de contato como telefone e endereço eletrônico;
5.1.2. informar à DISTRIBUIDORA sobre a existência de pessoa residente que use equipamentos elétricos indispensáveis à vida;
5.1.3. manter a adequação técnica e a segurança das instalações elétricas da unidade consumidora, de acordo com as normas oficiais brasileiras;
5.1.4. consultar a DISTRIBUIDORA quando o aumento de carga instalada da unidade consumidora exigir a elevação da potência disponibilizada;
5.1.5. responder pela guarda e integridade dos equipamentos de medição quando instalados no interior de seu imóvel;
5.1.6. manter livre à DISTRIBUIDORA, para fins de inspeção e leitura, o acesso às instalações da unidade consumidora relacionadas com a medição e proteção;
5.2. São deveres do CONSUMIDOR nas modalidades tarifárias convencional, branca e pós-pagamento eletrônico:

[6] REN ANEEL nº 1.000/2021, Art. 231 (p. 74)
Localização: Título I – Parte geral › Capítulo VIII – Da medição para faturamento › Seção I – Das Disposições Gerais
Art. 231. O consumidor pode optar pela instalação de sistema de medição com funcionalidades adicionais de qualidade, desde que se responsabilize financeiramente pela diferença de custo entre o sistema de medição com funcionalidades adicionais e o sistema de medição que possua os requisitos mínimos necessários ao faturamento da tarifa branca.

Pergunta (repetida): A distribuidora é obrigada a avisar o consumidor sobre os riscos da tarifa branca?
Em termos da norma, a pergunta trata de: orientação ao consumidor, impactos da tarifa branca, custo de disponibilidade

# q54

Pergunta: Qual o percentual de perdas acrescentado quando a medição de uma unidade em 13,8 kV fica no secundário do transformador?
Em termos da norma, a pergunta trata de: compensação de perdas, medição no secundário do transformador, tensão menor que 69 kV

Trechos:

[1] REN ANEEL nº 1.000/2021, Art. 305 (p. 87)
Localização: Título I – Parte geral › Capítulo X – Do faturamento › Seção IX – Da Compensação de Perdas Técnicas
Art. 305. A distribuidora deve adicionar aos valores medidos de energia e de demanda, ativas e reativas excedentes, a seguinte compensação de perdas para a unidade consumidora conectada do grupo A com equipamentos de medição instalados no secundário do transformador de responsabilidade do consumidor e demais usuários:
I - 1%: na conexão em tensão maior ou igual a 69 kV; ou
II - 2,5%: na conexão em tensão menor que 69 kV.

[2] PRODIST Módulo 8, Seção 8.2, itens 6.4 a 6.5.1 (pp. 73-74)
Localização: Seção 8.2 – Qualidade do serviço
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
6.4 Limites dos indicadores de continuidade.
6.4.1 Os limites dos indicadores de continuidade dos pontos de conexão estão definidos na Tabela 1, conforme a tensão contratada.
Tabela 1 – Limites dos indicadores de continuidade anuais, trimestrais e mensais por ponto de conexão e tensão contratada.
|||DIC (horas)||(int|FIC errupçõ|es)|DMIC (horas)|
|---|---|---|---|---|---|---|---|
||A|T|M|A|T|M|M|
|Categoria 1 TC≥230 kV|1,30|0,98|0,65|2,00|1,50|1,00|0,49|
|Categoria 2 230 kV>TC≥138 kV|2,62|1,97|1,31|2,66|2,00|1,33|1,08|
|Categoria 3 138 kV>TC≥69 kV|3,94|2,96|1,97|3,34|2,51|1,67|1,50|
|Categoria 4 69 kV>TC≥1 kV|5,24|3,93|2,62|4,00|3,00|2,00|2,28|
TC – Tensão contratada do ponto de conexão
A – Limites anuais
T – Limites trimestrais
M – Limites mensais
6.5 Compensação.
6.5.1 No caso de haver violação dos limites de continuidade dos pontos de conexão em relação ao período de apuração, o acessado deve calcular a compensação devida, e:
i. para o caso dos pontos de conexão em DIT, armazenar e enviar à ANEEL os valores calculados, conforme estabelecido no item 6.6.5, para fins de desconto na receita da transmissora; ou
ii. para o caso dos pontos de conexão entre distribuidoras, efetuar o pagamento à distribuidora acessante em até dois meses após o período de apuração, na fatura mensal devida pela distribuidora acessante, sendo que, em caso desta compensação
superar o valor da fatura mensal, esta poderá ser parcelada, limitada a 2 (duas) faturas subsequentes.

[3] PRODIST Módulo 8, Seção 8.1, itens 2.3 a 2.3.2.3 (pp. 7-8)
Localização: Seção 8.1 – Qualidade do produto › 2 Tensão em regime permanente › 2.3 Caracterização dos fenômenos e parâmetros
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
2.3 Caracterização dos fenômenos e parâmetros
2.3.1 Com relação aos valores de referência:
a) os valores de tensão obtidos por medições devem ser comparados à tensão de referência, a qual deve ser a tensão nominal ou a contratada, de acordo com o nível de tensão do ponto de conexão;
b) os valores nominais devem ser fixados em função dos níveis de planejamento do sistema de distribuição de modo que haja compatibilidade com os níveis de projeto dos equipamentos elétricos de uso final;
c) para cada tensão de referência, as leituras a ela associadas classificam-se em três categorias: adequadas, precárias ou críticas, baseando-se no afastamento do valor da tensão de leitura em relação à tensão de referência.
2.3.2 Com relação à regulação das tensões contratadas:
2.3.2.1 Com relação às tensões contratadas pelos acessantes da Rede Básica, devem ser obedecidos os Procedimentos de Rede.
2.3.2.2 Com relação às tensões contratadas entre distribuidoras:
a) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação igual ou superior a 230 kV deverá ser a tensão nominal de operação do sistema no ponto de conexão;
b) a tensão a ser contratada nos pontos de conexão com tensão nominal de operação inferior a 230 kV deverá situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão.
2.3.2.3 Com relação às tensões contratadas junto à distribuidora:
a) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão nominal de operação superior a 1 kV deve situar-se entre 95% (noventa e cinco por cento) e 105% (cento e cinco por cento) da tensão nominal de operação do sistema no ponto de conexão e, ainda, coincidir com a tensão nominal de um dos terminais de derivação previamente exigido ou recomendado para o transformador da unidade consumidora;
b) no que se refere ao disposto na alínea “a”, poderá ser contratada tensão intermediária entre os terminais de derivação padronizados, desde que em comum acordo entre as partes;
c) a tensão a ser contratada nos pontos de conexão pelos acessantes atendidos em tensão igual ou inferior a 1 kV deve ser a tensão nominal do sistema.

[4] PRODIST Módulo 8, Seção 8.1, Anexo I (pp. 41-42)
Localização: Seção 8.1 – Qualidade do produto › Anexo I – Faixas de Classificação de Tensões – Tensões de Regime Permanente
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
ANEXO I: Faixas de Classificação de Tensões – Tensões de Regime Permanente
Tabela 1 – Pontos de conexão em Tensão Nominal igual ou superior a 230 kV
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,95TR≤TL≤1,05TR|
|Precária|0,93TR≤TL<0,95TR ou 1,05TR<TL≤1,07TR|
|Crítica|TL<0,93TR ou TL>1,07TR|
|Tabela 2 –Pontos de conexão em Tensão N Tensão de Atendimento (TA)|ominal igual ou superior a 69 kV e inferior a 230 kV Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,95TR≤TL≤1,05TR|
|Precária|0,90TR≤TL<0,95TR ou 1,05TR<TL≤1,07TR|
|Crítica|TL<0,90TR ou TL>1,07TR|
Tabela 3 – Pontos de conexão em Tensão Nominal superior a 1 kV e inferior a 69 kV
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão de Referência (TR)|
|---|---|
|Adequada|0,93TR≤TL≤1,05TR|
|Precária|0,90TR≤TL<0,93TR|
|Crítica|TL<0,90TR ou TL>1,05TR|
Tabela 4 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (220/127)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(202≤TL≤231)/(117≤TL≤133)|
|Precária|(191≤TL<202 ou 231<TL≤233)/ (110≤TL<117 ou 133<TL≤135)|
|Crítica|(TL<191 ou TL>233)/(TL<110 ou TL>135)|
Tabela 5 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (380/220)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(350≤TL≤399)/(202≤TL≤231)|
|Precária|(331≤TL<350 ou 399<TL≤403)/ (191≤TL<202 ou 231<TL≤233)|
|Crítica|(TL<331 ou TL>403)/(TL<191 ou TL>233)|
|---|---|---|---|---|---|
Tabela 6 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (254/127)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(234≤TL≤267)/(117≤TL≤133)|
|Precária|(221≤TL<234 ou 267<TL≤269)/ (110≤TL<117 ou 133<TL≤135)|
|Crítica|(TL<221 ou TL>269)/(TL<110 ou TL>135)|
|Tabela 7 –Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (440/220)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(405≤TL≤462)/(202≤TL≤231)|

[5] PRODIST Módulo 8, Seção 8.1, itens 4.3 a 4.3.3 (pp. 15-16)
Localização: Seção 8.1 – Qualidade do produto › 4 Distorções harmônicas › 4.3 Limites para os indicadores
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
4.3 Limites para os indicadores
4.3.1 Os limites para as distorções harmônicas totais constam na Tabela 2.
Tabela 2 – Limites das distorções harmônicas totais (em % da tensão fundamental).
|Idid||Tensão nomina|l|
|---|---|---|---|
|ncaor|Vn≤ 1,0 kV|1,0 kV < Vn < 69 kV|69 kV≤ Vn < 230kV|
|DTT95%|10,0%|8,0%|5,0%|
|DTTP95%|2,5%|2,0%|1,0%|
|DTTI95%|7,5%|6,0%|4,0%|
|DTT395%|6,5%|5,0%|3,0%|
|---|---|---|---|---|
4.3.1.1 Os limites correspondem ao máximo valor desejável a ser observado no sistema de distribuição.
4.3.2 No caso de medições realizadas utilizando-se TPs com conexão do tipo V ou delta aberto, os limites permitidos para o indicador DTT395% deverão corresponder a 50% dos respectivos valores indicados na Tabela 2.
4.3.3 Os acessantes da Rede Básica deverão seguir o determinado nos Procedimentos de Rede ou em regulamentação específica.

[6] PRODIST Módulo 8, Seção 8.1, Anexo I (pp. 41-44)
Localização: Seção 8.1 – Qualidade do produto › Anexo I – Faixas de Classificação de Tensões – Tensões de Regime Permanente
EDIÇÃO DESATUALIZADA: Revisão 12, substituída por revisões posteriores.
ANEXO I: Faixas de Classificação de Tensões – Tensões de Regime Permanente
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Precária|(383≤TL<405 ou 462<TL≤466)/ (191≤TL<202 ou 231<TL≤233)|
|Crítica|(TL<383 ou TL>466)/(TL<191 ou TL>233)|
|Tabela 8 –Pontos de conexão em Ten Tensão de Atendimento (TA)|são Nominal igual ou inferior a 1 kV (208/120) Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(191≤TL≤218)/(110≤TL≤126)|
|Precária|(181≤TL<191 ou 218<TL≤220)/ (104≤TL<110 ou 126<TL≤127)|
|Crítica|(TL<181 ou TL>220)/(TL<104 ou TL>127)|
|Tabela 9–Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (230/115)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(212≤TL≤242)/(106≤TL≤121)|
|Precária|(200≤TL<212) ou (242<TL≤244)/ (100≤TL<106 ou 121<TL≤122)|
|Crítica|(TL<200 ou TL>244)/(TL<100 ou TL>122)|
|Tabela 10–Pontos de conexão em Ten|são Nominal igual ou inferior a 1 kV (240/120)|
|---|---|
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|Adequada|(221≤TL≤252)/(110≤TL≤126)|
|Precária|(209≤TL<221 ou 252<TL≤254)/ (104≤TL<110 ou 126<TL≤127)|
|Crítica|(TL<209 ou TL>254)/(TL<104 ou TL>127)|
|---|---|---|---|---|---|
Tabela 11 – Pontos de conexão em Tensão Nominal igual ou inferior a 1 kV (220/110)
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (Volts)|
|---|---|
|Adequada|(202≤TL≤231)/(101≤TL≤116)|
|Precária|(191≤TL<202 ou 231<TL≤233)/ (96≤TL<101 ou 116<TL≤117)|
|Crítica|(TL<191 ou TL>233)/(TL<96 ou TL>117)|
Tabela 12 – Faixas aplicadas às tensões nominais inferiores a 1 kV para formação das Tabelas 4 a 11
|Tensão de Atendimento (TA)|Faixa de Variação da Tensão de Leitura (TL) em Relação à Tensão Nominal(TN)|
|---|---|
|Adequada|0,92TN≤TL≤1,05TN|
|Precária|0,87TN≤TL<0,92TN ou 1,05TN<TL≤1,06TN|
|Crítica|TL<0,87TN ou TL>1,06TN|
|---|---|---|---|---|---|

Pergunta (repetida): Qual o percentual de perdas acrescentado quando a medição de uma unidade em 13,8 kV fica no secundário do transformador?
Em termos da norma, a pergunta trata de: compensação de perdas, medição no secundário do transformador, tensão menor que 69 kV
