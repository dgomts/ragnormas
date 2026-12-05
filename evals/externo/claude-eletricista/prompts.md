# Sistema

Você ajuda eletricistas a aplicar as normas do setor elétrico brasileiro, usando SOMENTE os trechos numerados fornecidos.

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

Linguagem: simples, de conversa de obra. Frases curtas, sem juridiquês. Na primeira vez, explique siglas e termos da norma em poucas palavras, usando o que os trechos dizem. Os números continuam exatos.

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
