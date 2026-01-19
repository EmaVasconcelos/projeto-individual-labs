# Relatório de Análise de Dados de Cancro (2018, 2019, 2020, 2021 e 2022)

Este relatório apresenta uma análise exploratória dos dados de cancro para os anos de 2018, 2019, 2020, 2021 e 2022. Foram utilizados dados de diferentes ficheiros CSV, combinados e processados para identificar tendências na incidência de cancro por topografia e faixa etária.

## 1. Preparação dos Dados

Os dados foram carregados de ficheiros CSV separados para cada ano e, em alguns casos, divididos em partes. Os passos de preparação incluíram:

* **Carregamento dos Datasets:** Leitura dos ficheiros `dadosCancro2018.csv`, `dadosCancro2018pt2.csv`,`dadosCancro2019.csv`, `dadosCancro2019pt2.csv`, `dadosCancro2020.csv`, `dadosCancro2020pt2.csv`,`dadosCancro2021.csv`, `dadosCancro2021pt2.csv` e `dadosCancro2022.csv` utilizando o pandas.
* **Combinação de Dados de 2018, 2019, 2020 e 2021:** Os ficheiros parciais de 2018, 2019, 2020 e 2021 foram concatenados para criar DataFrames consolidados para cada ano (`df_2018`, `df_2019`,`df_2020` e `df_2021`).
* **Adição de Sufixos de Ano:** As colunas dos DataFrames de 2018, 2019, 2020 e 2021 foram renomeadas com um sufixo indicando o ano para evitar conflitos após a concatenação.
* **Criação de um Ficheiro Combinado 2018-2020:** Os DataFrames `df_2018`, `df_2019`, `df_2020` e `df_2021` foram concatenados e guardados num novo ficheiro CSV chamado `dadosCancro2018_2019_2020_2021Combinados.csv`.
* **Limpeza dos Dados de 2022:** O DataFrame `cancro2022` foi carregado, as colunas 'Rank(new cases)' e 'Rank(deaths)' foram removidas (caso existissem), e os valores nulos foram preenchidos com 0. As alterações foram guardadas no ficheiro original `dadosCancro2022.csv`.

## 2. Análise dos Dados de Cancro em 2018 

### 2.1. Top 10 Casos de Cancro por Topografia (Gráfico Circular)

O seguinte gráfico circular apresenta os 10 tipos de cancro com maior número de novos casos em 2018, mostrando a percentagem de cada um no total dos 10 principais.

![Top 10 Casos de Cancro por Topografia (2018)](grafico_circular2018.png)

Em 2018, dentro do grupo dos 10 tipos de cancro com maior número de novos casos, o Cancro da Mama e o Cancro da Próstata foram os mais prevalentes, representando juntos uma parcela significativa (36.6%) do total destes casos. Os restantes oito tipos de cancro contribuem individualmente com percentagens menores, embora em conjunto representem uma parte considerável da incidência no topo da lista.

### 2.2. 10 Cancros Mais Comuns por Sexo (Gráficos de Barras)

Os gráficos de barras abaixo comparam os 10 tipos de cancro mais comuns em homens e mulheres em 2018, com base no número de novos casos reportados.

![10 Cancros Mais Comuns em Homens e Mulheres (2018)](grafico_barras2018.png)

Em 2018, a análise dos dez tipos de cancro mais comuns em Portugal revelou disparidades significativas entre homens e mulheres. No que concerne à população masculina, o Cancro da Próstata destacou-se como o mais prevalente, registrando um número substancialmente maior de novos casos, ultrapassando a marca dos cinco mil. Em segundo lugar, com uma incidência consideravelmente inferior, o Cancro da Traqueia, Brônquios e Pulmão apresentou pouco mais de três mil novos casos. Os restantes tipos de cancro que compõem o top dez masculino demonstraram uma incidência progressivamente menor, incluindo o Cancro do Cólon, a Bexiga, o Reto, o Estômago e a Pele (outros), todos com números de novos casos entre os mil e os três mil. A Leucemia Linfoide e o Linfoma não Hodgkin apresentaram uma incidência ligeiramente inferior a mil casos, enquanto o Cancro do Rim e, na décima posição, o Cancro do Pâncreas, registraram os menores números dentro deste grupo.

Por outro lado, o cenário dos cancros mais comuns entre as mulheres em 2018 foi dominado pelo Cancro da Mama, cuja prevalência superou notavelmente todos os outros tipos, com mais de sete mil novos casos. Em segundo lugar, com uma incidência bem menor, o Cancro do Cólon registrou pouco mais de dois mil casos. Os restantes cancros no top dez feminino incluíram o Cancro da Pele (outros) e o Cancro da Glândula Tiroideia, ambos com aproximadamente mil e trezentos novos casos, seguidos pelo Cancro da Traqueia, Brônquios e Pulmão e o Cancro do Estômago, ambos com uma incidência ligeiramente superior a mil casos. O Cancro do Corpo do Útero e o Linfoma não Hodgkin apresentaram uma incidência pouco abaixo de mil casos, enquanto o Cancro do Reto e, na décima posição, o Melanoma Maligno da Pele, registraram os menores números dentro do grupo dos dez mais comuns.

A análise comparativa entre os sexos em 2018 evidenciou uma distribuição distinta dos cancros mais prevalentes em Portugal. Enquanto o Cancro da Próstata liderou entre os homens, o Cancro da Mama demonstrou uma incidência muito maior entre as mulheres. Outros tipos de cancro, como o Cancro do Cólon e o Cancro da Traqueia, Brônquios e Pulmão, figuraram entre os mais comuns em ambos os sexos, embora com níveis de incidência diferenciados, reforçando a importância do sexo como um fator crucial na compreensão da epidemiologia do cancro.

### 2.3. Top 10 da Tipologia por Faixa Etária (Gráficos de Barras Horizontais)

A análise da incidência de cancro por faixa etária em 2018 revela os tipos de cancro mais prevalentes em diferentes grupos etários. Os gráficos abaixo mostram o top 10 das tipologias de cancro para cada faixa etária: Crianças, Adolescentes, Jovens Adultos, Adultos e Idosos.

![Top 10 da Tipologia por Faixa Etária](grafico_barras_faixas_2018.png)

A análise da incidência de cancro por faixa etária em Portugal no ano de 2018, focando no top 10 das tipologias mais prevalentes em cada grupo, revela um panorama diversificado e específico para cada etapa da vida. 

No grupo das **crianças**, observa-se uma maior incidência de Leucemia Linfoide (C91), Tumores Malignos do Encéfalo (C70-72) e SNC, e Linfoma não Hodgkin (C82-86+96), enquanto outros, como Cancro da Glândula Tiroideia (C73) e Outros mal definidos, apresentam uma menor ocorrência dentro do top 10.

Ao avançarmos para a faixa etária dos **adolescentes**, o perfil da incidência de cancro sofre algumas alterações. Os tipos mais comuns nesta fase da vida incluem Osteosarcoma e outras Neoplasias Malignas dos Ossos e Cartilagens Articulares (C40-41), Linfoma de Hodgkin (C81), e Tumores Malignos do Encéfalo (C70-72) e SNC, diferenciando-se do padrão observado nas crianças. Em contraste, Cancro da Glândula Tiroideia (C73) e Leucemia Mieloide (C92-94) apresentam uma menor frequência no top 10 adolescente.

Na população de **jovens adultos**, a incidência de cancro continua a evoluir, com Cancro da Mama (C50), Tumores Malignos do Encéfalo (C70-72) e SNC, e Linfoma não Hodgkin (C82-86+96) a liderarem em número de casos. É interessante notar a maior prevalência do Cancro da Mama neste grupo em comparação com as faixas etárias anteriores. Os tipos menos comuns no top 10 de jovens adultos incluem Leucemia Mieloide (C92-94) e Cancro do Colo do Útero (C53).

A análise do grupo dos **adultos** revela uma maior complexidade e um aumento geral no número de casos. Os tipos de cancro mais frequentemente diagnosticados nesta faixa etária incluem Cancro da Mama (C50), Cancro da Próstata (C61), e Cancro da Traqueia, Brônquios e Pulmão (C33-34), alguns dos quais podem já ter surgido em faixas etárias anteriores, mas com uma incidência crescente. Os tipos menos comuns no top 10 de adultos são Cancro do Rim (C64) e Cancro da Bexiga (C67).

Finalmente, na faixa etária dos **idosos**, a incidência de cancro atinge os seus níveis mais elevados, e o espectro dos tipos mais comuns volta a mudar. Cancro da Próstata (C61), Cancro da Traqueia, Brônquios e Pulmão (C33-34), e Cancro do Cólon (C18) destacam-se, refletindo as vulnerabilidades e os processos biológicos associados ao envelhecimento. Os tipos menos incidentes no top 10 de idosos incluem Cancro do Pâncreas (C25) e Linfoma não Hodgkin (C82-86+96).

### 2.4. Comparativo de Taxa Portugal / Europa / Mundial (2018)

Os gráficos seguintes comparam a taxa bruta de incidência de cancro em Portugal com as taxas padrão Europeia e Mundial para 2018, por topografia. O primeiro gráfico apresenta as taxas lado a lado, enquanto o segundo mostra a diferença entre a taxa de Portugal e as taxas padrão.

|![Comparativo de Taxa Portugal / Europa / Mundial](grafico_barras_europeia_mundial_2018.png)|![Diferença de incidência de cancro entre Portugal e Padrões](grafico_barras_europeia_2018.png)
|:----------------:|:----------------:|
O gráfico de barras agrupadas apresenta uma análise comparativa das **taxas de incidência de cancro em Portugal** relativamente às **taxas padrão Europeia e Mundial para o ano de 2018**, com a discriminação por tipo de cancro. A representação visual das barras azuis para Portugal, verdes para a Europa e vermelhas para o Mundo revela uma paisagem diversificada de incidências.

**Em Portugal**, destaca-se uma taxa particularmente elevada para o **Cancro da Próstata**, cuja barra azul sobressai significativamente acima das demais, ultrapassando o valor de 120. Em contraste, outros tipos de cancro em território português demonstram taxas mais modestas, como é o caso do Cancro da Glândula Tiroideia e de diversas outras topografias com barras azuis consideravelmente mais baixas.

Na comparação com a **taxa padrão Europeia**, observa-se que a incidência do Cancro da Próstata em Portugal é notavelmente superior à média europeia. Por outro lado, para o Cancro da Mama, a taxa de incidência em Portugal aparenta ser ligeiramente inferior à média do continente. Existem também casos em que as taxas entre Portugal e a Europa se mostram relativamente próximas, especialmente para alguns dos cancros com menor incidência geral.

A análise comparativa com a **taxa padrão Mundial** espelha um padrão semelhante. A taxa de incidência do Cancro da Próstata em Portugal é marcadamente mais alta do que a média mundial. Em contrapartida, para o Cancro da Mama, a taxa em Portugal parece ser um pouco inferior à média global. Para outras topografias, as taxas entre Portugal e o Mundo também apresentam valores relativamente próximos.

## 3. Análise dos Dados de Cancro em 2019

### 3.1. Top 10 Casos de Cancro por Topografia (Gráfico Circular)


O gráfico circular abaixo ilustra os 10 principais tipos de cancro em termos de novos casos reportados em 2019, com as respetivas percentagens.

![Top 10 Casos de Cancro por Topografia](grafico_circular2019.png)

Observando o gráfico, percebemos que o **cancro da mama (C50 Mama)** é o mais comum em Portugal, representando 20.6% dos casos entre os dez principais. Segue-se o **cancro da próstata (C61 Próstata)** com 16.6%.

O **cancro do cólon (C18 Cólon)** surge como o terceiro mais frequente, com 13.2%, e logo depois temos o **cancro da traqueia, brônquios e pulmão (C33-34)** a corresponder a 12.5% dos casos.

Os outros tipos de cancro presentes neste top 10 têm uma **representação menor**, variando entre os 4.9% e os 8.0%. Por ordem decrescente de frequência, encontramos o cancro da pele - outros (C44 Pele), o cancro do estômago (C16 Estômago), o cancro do reto (C19-20 Reto), o cancro da bexiga (C67 Bexiga), o linfoma não Hodgkin (C82-86 +96 Linfoma não Hodgkin) e, por fim, o cancro da glândula tiroideia (C73 Glândula Tiroideia).


### 3.2. Top 10 cancros mais comuns por gráfico 

Estes gráficos de barras apresentam os 10 tipos de cancro mais frequentemente diagnosticados em homens e mulheres no ano de 2019.

![Top 10 Cancros Mais Comuns por Sexo](grafico_barras2019.png)

No gráfico referente aos **homens**, o **cancro da próstata (C61 Próstata)** destaca-se como o mais frequente, com um número significativamente maior de novos casos (aproximadamente 7000). Em segundo lugar, com cerca de 3700 novos casos, surge o cancro da traqueia, brônquios e pulmão (C33-34 Traqueia Brônquios e Pulmão). O cancro do cólon (C18 Cólon) ocupa a terceira posição, com aproximadamente 3200 novos casos. Os restantes cancros na lista masculina apresentam uma incidência menor, variando entre os cerca de 700 e os 2000 novos casos, e incluem o cancro da bexiga (C67 Bexiga), estômago (C16 Estômago), pele - outros (C44 Pele - Outros), reto (C19-20 Reto), linfoma não Hodgkin (C82-96 Linfoma não Hodgkin), rim (C64 Rim) e testículos (C62 Testículos), este último com o menor número de novos casos entre os dez principais.

No gráfico relativo às **mulheres**, o panorama é diferente. O **cancro da mama (C50 Mama)** é de longe o mais comum, com um número muito elevado de novos casos (superior a 8000). Seguem-se, com uma incidência bem menor, o cancro do cólon (C18 Cólon) e o cancro da glândula tiroideia (C73 Glândula Tiroideia), ambos com cerca de 2300 e 1600 novos casos, respetivamente. O cancro da pele - outros (C44 Pele - Outros) e o cancro da traqueia, brônquios e pulmão (C33-34 Traqueia Brônquios e Pulmão) apresentam uma incidência semelhante, na ordem dos 1500 novos casos. Os restantes cancros mais comuns em mulheres, com números ainda mais baixos, são o cancro do estômago (C16 Estômago), do corpo do útero (C54 Corpo do Útero), o linfoma não Hodgkin (C82-96 Linfoma não Hodgkin), o cancro do reto (C19-20 Reto) e o melanoma maligno da pele (C43 Melanoma Maligno da Pele), este último com a menor incidência entre os dez principais cancros femininos.

### 3.3 Top 10 da Tipologia por Faixa Etária (Gráficos de Barras Horizontais)


A análise da incidência de cancro por faixa etária em 2019 permite identificar os tipos de cancro mais incidentes em diferentes grupos etários durante o ano da pandemia. Os gráficos seguintes detalham o top 10 por faixa etária.

![Top 10 da Tipologia por Faixa Etária](grafico_barras_faixas_2019.png)

No **grupo de crianças**, a predominância da **leucemia linfoide e dos tumores do sistema nervoso central** sublinha a natureza particular das doenças oncológicas nesta faixa etária, frequentemente ligadas a fatores de desenvolvimento e genéticos.

Nos **adolescentes**, a maior incidência do **linfoma não Hodgkin e do cancro da mama** já aponta para uma transição nos tipos de cancro mais comuns, com o surgimento de cancros que também afetam adultos mais jovens. A presença do cancro testicular também é uma característica relevante desta faixa etária masculina.

A faixa dos **jovens adultos** destaca-se pela liderança do **cancro da tiroide**, um padrão que tem sido observado em algumas populações e pode estar relacionado com fatores hormonais e ambientais. A significativa incidência do **cancro da mama** e do testículo reforça a importância da consciencialização e do rastreio nestes grupos.

Nos **adultos**, o panorama muda novamente, com o **cancro da mama** a liderar, seguido pelo cancro do pulmão e da próstata. Esta distribuição reflete a influência de fatores de risco como o tabagismo (no caso do cancro do pulmão) e hormonais (cancro da mama e próstata), que tendem a acumular-se com a idade.

Finalmente, nos **idosos**, o **cancro da próstata** assume a primeira posição, seguido pelo cancro do cólon e da mama. A menor incidência do cancro do pulmão neste grupo, em comparação com os adultos, pode refletir tanto o efeito de cessação tabágica em idades mais avançadas quanto a maior mortalidade por esta causa em idades mais jovens. A presença do cancro do pâncreas no top 10 dos idosos também é um dado relevante, dada a sua maior incidência nesta faixa etária.

### 3.4 Comparativo de Taxa Portugal / Europa / Mundial (2019)

Os gráficos seguintes comparam as taxas de incidência de cancro em Portugal com os padrões Europeu e Mundial para o ano de 2019, fornecendo uma perspetiva sobre as diferenças nas taxas.

|![Comparativo de Taxa Portugal / Europa / Mundial](grafico_barras_europeia_mundial_2019.png)|![Diferença de incidência de cancro entre Portugal e Padrões](grafico_barras_europeia_2019.png)
|:----------------:|:----------------:|

Este gráfico de barras lado a lado oferece uma perspetiva sobre como a **incidência de diferentes tipos de cancro em Portugal** se posiciona no **cenário europeu e global** para o ano de 2019. Cada trio de barras – azul para Portugal, verde para a Europa e vermelho para o mundo – representa um diferente tipo de cancro.

O que salta à vista é a notável proeminência do **cancro da próstata** em Portugal; a barra azul eleva-se consideravelmente acima das suas congéneres verde e vermelha, sugerindo uma incidência particularmente alta em território nacional. Um padrão semelhante, embora menos acentuado, pode ser observado no **cancro da mama**, indicando que também aqui Portugal regista taxas superiores às médias europeia e mundial.

**Contudo**, nem todos os cancros seguem esta tendência. Para o cancro do pulmão e o cancro do cólon, as barras portuguesas parecem mais modestas em comparação com as médias europeia e global, insinuando uma incidência relativamente menor em Portugal para estas doenças específicas.

Interessantemente, para outros tipos de cancro, como o do reto e o linfoma não Hodgkin, as alturas das barras para Portugal, Europa e mundo são **mais semelhantes**, sugerindo uma incidência mais alinhada com as médias continentais e globais.


## 4. Análise dos Dados de Cancro em 2020

### 4.1. Top 10 Casos de Cancro por Topografia (Gráfico Circular)

O gráfico circular abaixo ilustra os 10 principais tipos de cancro em termos de novos casos reportados em 2020, com as respetivas percentagens.

![Top 10 Casos de Cancro por Topografia](grafico_circular2020.png)

O gráfico circular apresentado mostra os **10 principais tipos de cancro por topografia**, com base nos novos casos reportados em 2020. A análise revela que o tipo de cancro mais prevalente foi o **cancro da mama (C50)**, representando 20,2% dos casos, o que destaca a sua significativa incidência, especialmente entre a população feminina.

Em segundo lugar surge o **cancro da próstata (C61)**, com 15,6% dos casos, seguido de perto pelo **cancro da traqueia, brônquios e pulmão (C33-34)**, com 12,8%, e pelo cancro do cólon (C18), com 12,6%. Estes quatro tipos de cancro representam juntos mais de 60% dos casos reportados, evidenciando a necessidade de políticas de prevenção, diagnóstico precoce e tratamento direcionado a estas áreas.

O cancro da pele (C44), excluindo melanoma, ocupa o quinto lugar com 9,8%, seguido pelo cancro do estômago (C16) com 7,1% e o cancro da bexiga (C67) com 6,9%. Já os cancros do reto (C19-20), do sistema linfático (linfoma não-Hodgkin – C82-86+96) e da glândula tiroideia (C73) apresentam percentagens menores, com 5,4%, 5,3% e 4,3%, respetivamente.

### 4.2. Top 10 Cancros Mais Comuns por Sexo (Gráficos de Barras)

Estes gráficos de barras apresentam os 10 tipos de cancro mais frequentemente diagnosticados em homens e mulheres no ano de 2020.

![Top 10 Cancros Mais Comuns por Sexo](grafico_barras2020.png)

Os gráficos de barras apresentados comparam os 10 tipos de cancro mais comuns diagnosticados em homens e mulheres em 2020, evidenciando importantes diferenças de prevalência por sexo.

Entre os **homens**, o **cancro da próstata (C61)** destaca-se de forma expressiva, com quase 6.000 novos casos, sendo claramente o tipo de cancro mais frequente no sexo masculino. Seguem-se o cancro da traqueia, brônquios e pulmão (C33-34), e o cancro do cólon (C18), ambos com números significativamente mais baixos, mas ainda relevantes. Outros tipos de cancro comuns entre os homens incluem o da bexiga (C67), da pele (C44), do estômago (C16), do reto (C19-20), linfoma não-Hodgkin (C82-86+96), rim (C64) e pâncreas (C25), indicando uma diversidade de localizações afetadas.

No caso das **mulheres**, o cenário é dominado pelo **cancro da mama (C50)**, com mais de 7.000 novos casos reportados em 2020 — valor que supera largamente os restantes tipos de cancro. O segundo tipo mais comum entre as mulheres é o cancro do cólon (C18), seguido pelo da pele (C44), da traqueia, brônquios e pulmão (C33-34), da glândula tiroideia (C73) e do estômago (C16). Também aparecem o linfoma não-Hodgkin (C82-86+96), o cancro do colo do útero (C53), do reto (C19-20) e o melanoma maligno da pele (C43).

A análise mostra que alguns tipos de cancro são **prevalentes em ambos os sexos** — como o do cólon, da pele, do estômago e os linfomas —, embora em diferentes proporções. Por outro lado, há **tipos** claramente **específicos** ou majoritariamente concentrados num dos sexos, como o cancro da próstata nos homens e o da mama nas mulheres, evidenciando a importância de estratégias de rastreio específicas para cada género.

### 4.3. Top 10 da Tipologia por Faixa Etária (Gráficos de Barras Horizontais)

A análise da incidência de cancro por faixa etária em 2020 permite identificar os tipos de cancro mais incidentes em diferentes grupos etários durante o ano da pandemia. Os gráficos seguintes detalham o top 10 por faixa etária.

![Top 10 da Tipologia por Faixa Etária](grafico_barras_faixas_2020.png)

Os gráficos apresentados detalham a **incidência dos 10 tipos de cancro mais comuns em 2020**, segmentados por faixa etária: crianças, adolescentes, jovens adultos, adultos e idosos. Esta abordagem permite compreender como diferentes tipos de cancro afetam distintos grupos etários, evidenciando padrões relevantes para estratégias de prevenção e diagnóstico precoce.

Entre as **crianças**, o tipo de cancro mais frequente foi o **cancro do cérebro e sistema nervoso central (C70-72)**, seguido pela leucemia linfóide (C91), que também se destaca em adolescentes. Outros tipos significativos incluem o linfoma não-Hodgkin (C82-86+96) e neoplasias ósseas (C40-41), demonstrando a prevalência de tumores hematológicos e do sistema nervoso central nesta faixa etária.

Nos **adolescentes**, observa-se uma maior diversidade, com destaque para o **cancro do testículo (C62)**, doença de Hodgkin (C81), e novamente a glândula tiroideia (C73) e leucemias. Este grupo apresenta características de transição entre os tipos mais comuns na infância e os que começam a aparecer com maior frequência na idade adulta.

Entre os **jovens adultos**, o **cancro da mama (C50)** passa a assumir uma posição de maior relevo, bem como o testículo (C62), a glândula tiroideia (C73) e o colo do útero (C53), refletindo uma crescente incidência de cancros ligados ao sistema reprodutor. O melanoma maligno da pele (C43) e os linfomas também mantêm presença significativa nesta faixa etária.

No grupo dos **adultos**, os **cancros** mais prevalentes são o **da mama (C50)** e da próstata (C61), seguidos por tipos como traqueia, brônquios e pulmão (C33-34), cólon (C18), glândula tiroideia (C73) e estômago (C16). Esta fase marca o aumento da incidência de cancros sólidos em órgãos vitais, o que pode estar relacionado com fatores ambientais, ocupacionais e de estilo de vida.

Finalmente, entre os **idosos**, o padrão é dominado pelo **cancro da próstata (C61)**, seguido de perto pelo da pele (C44) e da mama (C50). Cancros como os do pulmão, cólon, estômago e bexiga também se tornam mais comuns com o avançar da idade, o que reflete o impacto acumulado de fatores de risco ao longo da vida.

**De forma geral**, os dados demonstram que a incidência de cancro está fortemente associada à idade, sendo os tumores hematológicos e do sistema nervoso mais comuns em crianças e adolescentes, enquanto os cancros sólidos ganham predominância em adultos e idosos.

### 4.4. Comparativo de Taxa Portugal / Europa / Mundial (2020)

Os gráficos seguintes comparam as taxas de incidência de cancro em Portugal com os padrões Europeu e Mundial para o ano de 2020, fornecendo uma perspetiva sobre as diferenças nas taxas.

|![Comparativo de Taxa Portugal / Europa / Mundial](grafico_barras_europeia_mundial_2020.png)|![Diferença de incidência de cancro entre Portugal e Padrões](grafico_barras_europeias.png)
|:----------------:|:----------------:|

O gráfico de barras agrupadas apresenta uma análise comparativa das **taxas de incidência de cancro em Portugal** relativamente às **taxas padrão Europeia e Mundial** para o ano de 2020, com a discriminação por tipo de cancro. As barras azuis representam Portugal, as verdes a Europa e as vermelhas o Mundo. A análise visual revela uma distribuição diversificada das taxas de incidência entre as diferentes topografias e as três regiões comparadas.

Em **Portugal**, observa-se uma taxa de incidência particularmente elevada para o **Cancro da Próstata**, cuja barra azul se destaca significativamente acima das demais, ultrapassando o valor de 110. Outras topografias em Portugal apresentam taxas mais modestas, com algumas a exibirem valores relativamente baixos.

Na comparação com a **taxa padrão Europeia**, verifica-se que, para o Cancro da Próstata, a taxa de incidência em Portugal é consideravelmente superior à média europeia. Por outro lado, para o Cancro da Mama, a taxa de incidência em Portugal parece ser ligeiramente inferior à média europeia. Existem também casos em que as taxas entre Portugal e a Europa se mostram relativamente próximas para outras topografias.

A análise comparativa com a **taxa padrão Mundial** espelha um padrão semelhante. A taxa de incidência do Cancro da Próstata em Portugal é marcadamente mais alta do que a média mundial. Em contrapartida, para o Cancro da Mama, a taxa em Portugal parece ser um pouco inferior à média global. Para outras topografias, as taxas entre Portugal e o Mundo também apresentam valores relativamente próximas.

## 5. Análise dos Dados de Cancro em 2021

### 5.1. Top 10 Casos de Cancro por Topografia (Gráfico Circular)

O seguinte gráfico circular apresenta os 10 tipos de cancro com maior número de novos casos em 2021, mostrando a percentagem de cada um no total dos 10 principais.

![Top 10 Casos de Cancro por Topografia (2021)](grafico_circular2021.png)

O tipo de cancro mais prevalente é o **cancro da mama (C50)**, representando 20,4% dos casos, o que confirma a tendência observada em muitos países, onde este tipo de cancro é o mais diagnosticado, sobretudo entre as mulheres. Segue-se o **cancro da próstata (C61)**, com 16,5%, evidenciando a elevada incidência entre a população masculina.

Em terceiro lugar, aparece o **cancro da traqueia, brônquios e pulmão (C33-34)** com 12,9%, refletindo provavelmente o impacto continuado de fatores de risco como o tabagismo. Logo depois, o cancro do cólon (C18) ocupa 12,0%, uma percentagem também significativa, o que sublinha a importância dos rastreios e da prevenção através de hábitos alimentares saudáveis.

O cancro da pele (exceto melanoma - C44) representa 9,7%, sendo também uma das formas mais comuns de cancro, embora muitas vezes com bom prognóstico. O cancro do estômago (C16) contribui com 6,5%, seguido do cancro do reto (C19-20) com 5,3%, e do cancro da bexiga (C67) com 6,8%.Os dois tipos menos representativos nesta lista são o linfoma não Hodgkin (C82-86+96), com 5,2%, e o cancro da glândula tiroideia (C73), com 4,6%.

### 5.2. 10 Cancros Mais Comuns por Sexo (Gráficos de Barras)

Os gráficos de barras abaixo comparam os 10 tipos de cancro mais comuns em homens e mulheres em 2021, com base no número de novos casos reportados.

![10 Cancros Mais Comuns em Homens e Mulheres (2021)](grafico_barras2021.png)

No gráfico da esquerda, **referente aos homens**, o **cancro da próstata (C61)** é, de longe, o mais comum, com mais de 7.000 novos casos, destacando-se claramente das restantes topografias. Segue-se o cancro da traqueia, brônquios e pulmão (C33-34), com cerca de 4.000 casos, o que demonstra a forte influência de fatores de risco como o tabagismo neste grupo. O cancro do cólon (C18) surge em terceiro lugar, com perto de 3.000 casos, seguido por outros cancros igualmente relevantes como o da bexiga (C67), pele (C44) e estômago (C16). Os cancros do reto (C19-20), linfoma não Hodgkin (C82-86+96), rim (C64) e pâncreas (C25) completam a lista dos dez mais comuns entre os homens.

No gráfico da direita, que **representa as mulheres**, destaca-se claramente o **cancro da mama (C50)** como o mais prevalente, com cerca de 8.700 novos casos, o que representa uma proporção muito elevada face aos restantes. O cancro do cólon (C18) e o cancro da pele - outros (C44) aparecem em seguida, com cerca de 2.000 a 2.200 casos cada. Também presentes estão os cancros da traqueia, brônquios e pulmão (C33-34), glândula tiroideia (C73) e corpo do útero (C54), seguidos do estômago (C16), linfoma não Hodgkin (C82-86+96), reto (C19-20) e melanoma maligno da pele (C43).

### 5.3. Top 10 da Tipologia por Faixa Etária (Gráficos de Barras Horizontais)

A análise da incidência de cancro por faixa etária em 2021 revela os tipos de cancro mais prevalentes em diferentes grupos etários. Os gráficos abaixo mostram o top 10 das tipologias de cancro para cada faixa etária: Crianças, Adolescentes, Jovens Adultos, Adultos e Idosos.

![Top 10 da Tipologia por Faixa Etária](grafico_barras_faixas_2021.png)

No **grupo das crianças**, o cancro mais frequente foi o do **cérebro e sistema nervoso central (C70-72)**, seguido da leucemia linfóide (C91), linfoma não Hodgkin (C82-86+96) e tecidos moles e conjuntivos (C47+49). Estas patologias são típicas da infância, sendo muitas vezes de origem hematológica ou do sistema nervoso central, distinguindo-se claramente dos cancros mais comuns em adultos.

Entre os **adolescentes**, mantém-se uma prevalência de cancros hematológicos, com a **doença de Hodgkin (C81)** a surgir como a mais frequente, seguida dos tumores da tiroide (C73) e testículo (C62). O cancro do cérebro e sistema nervoso central, ossos e cartilagens, e o linfoma não Hodgkin continuam a ter presença significativa, o que reforça a continuidade de certos tipos de cancro entre a infância e adolescência.

Nos **jovens adultos**, observa-se uma transição em direção a tipos de cancro mais comuns na vida adulta. A glândula tiroideia (C73) e a mama (C50) são os dois mais frequentes, seguidos pelo testículo (C62), doença de Hodgkin (C81), linfoma não Hodgkin e cólon (C18). O cancro do colo do útero (C53) também se destaca, o que reflete o início da influência de fatores hormonais e reprodutivos nesta faixa etária.

Nos **adultos**, o cenário muda drasticamente. O **cancro da mama (C50)** lidera com grande destaque, ultrapassando os 4.000 casos. Em seguida, surgem os cancros da traqueia, brônquios e pulmão (C33-34), próstata (C61), cólon (C18) e tiroide (C73). Cancros como o do estômago, reto, bexiga e melanoma da pele também estão presentes, refletindo a influência crescente de fatores ambientais, alimentares e de estilo de vida.

Por fim, nos **idosos**, o **cancro da próstata (C61)** é o mais incidente, ultrapassando os 4.000 casos, seguido de perto pelo da mama (C50) e da pele (C44 - outros). Destacam-se também os cancros do cólon, pulmão, bexiga e estômago, além de patologias como o linfoma não Hodgkin e o cancro do pâncreas. Estes tipos refletem doenças mais associadas ao envelhecimento, com maior acumulação de mutações ao longo do tempo.


### 5.4. Comparativo de Taxa Portugal / Europa / Mundial (2018)

Os gráficos seguintes comparam a taxa bruta de incidência de cancro em Portugal com as taxas padrão Europeia e Mundial para 2021, por topografia. O primeiro gráfico apresenta as taxas lado a lado, enquanto o segundo mostra a diferença entre a taxa de Portugal e as taxas padrão.

|![Comparativo de Taxa Portugal / Europa / Mundial](grafico_barras_europeia_mundial_2021.png)|![Diferença de incidência de cancro entre Portugal e Padrões](grafico_barras_europeia_2021.png)
|:----------------:|:----------------:|

**De forma geral**, é evidente que alguns tipos de cancro apresentam taxas de incidência muito superiores a outros. Por exemplo, o **cancro da próstata (C61)** destaca-se pela elevada taxa de incidência, especialmente em Portugal, onde a barra azul é visivelmente mais alta, seguida pelos valores europeus e, em menor escala, pelos valores mundiais. Da mesma forma, o cancro do pulmão (C34) e o cancro da mama (C50) também exibem taxas consideráveis, embora existam variações regionais. O cancro do pulmão tem uma incidência notavelmente alta mundialmente, mas em Portugal e na Europa os números são mais baixos em comparação.

**Por outro lado**, para alguns tipos de cancro, como o **esófago (C15)** e o **estômago (C16)**, as taxas de incidência em Portugal são menores do que as médias europeias e mundiais. Estas diferenças regionais podem refletir variações em fatores de risco, hábitos de vida, políticas de saúde pública e acesso a diagnóstico precoce.


## 6. Análise dos Dados de Cancro em 2022

### 6.1. Top 10 Casos de Cancro por Topografia (Gráfico Circular)

O gráfico circular final mostra os 10 tipos de cancro com o maior número de novos casos em 2022, juntamente com a sua representação percentual.

![Top 10 Casos de Cancro por Topografia](grafico_circular2022.png)

O gráfico circular apresenta a distribuição dos **dez tipos de cancro com o maior número de novos casos em Portugal** durante o ano de 2022, indicando a percentagem que cada um representa dentro deste grupo restrito.

A análise revela que o **Cancro Colorretal (Colorectum)** lidera a incidência no top 10, correspondendo a 21.8% do total de casos. Em segundo lugar, com 18.3%, encontra-se o **Cancro da Mama (Breast)**, mantendo-se como um dos tipos de cancro mais prevalentes.

O **Cancro da Próstata (Prostate)** ocupa a terceira posição, representando 15.4% dos casos no top 10, seguido pelo Cancro do Pulmão (Lung), com 12.6%. Os restantes tipos de cancro no grupo dos dez mais comuns apresentam percentagens menores, mas ainda significativas. O Cancro do Estômago (Stomach) contribui com 7.5%, enquanto o Cancro da Bexiga (Bladder) representa 7.2%. O Linfoma não Hodgkin (NHL) corresponde a 5.0%, seguido pelo Cancro da Tiroide (Thyroid) com 4.6%. O Cancro do Pâncreas (Pancreas) representa 4.4%, e o Cancro do Fígado (Liver) contribui com 3.6% dos casos no top 10.





## 7. Conclusão

### 7.1 Comparação dos gráficos de casos totais dos três anos


| ![](grafico_circular2018.png) | ![](grafico_circular2019.png) | ![](grafico_circular2020.png) |
|:----------------:|:----------------:|:----------------:|
| ![](grafico_circular2021.png) | ![](grafico_circular2022.png) |  |

Os gráficos em questão apresentam a distribuição percentual dos **dez tipos de cancro** mais prevalentes entre os anos de **2018 e 2022**, possibilitando uma análise comparativa ao longo do tempo. Observa-se que os **cancros da mama (C50) e da próstata (C61)** mantêm uma posição predominante em todos os anos, refletindo as maiores percentagens de incidência em comparação com outros tipos de cancro. Este padrão sugere que estas duas condições continuam a ser áreas prioritárias para ações de prevenção e diagnóstico precoce, devido à sua elevada prevalência.

**Por outro lado**, tipos de cancro como o do cólon (C18) e o do pulmão (C33-34) também aparecem consistentemente nos primeiros lugares da lista, embora se percebam ligeiras variações nas suas percentagens entre os anos analisados. Estas flutuações podem ser indicativas de mudanças nos fatores de risco, avanços nos tratamentos, campanhas de sensibilização ou até alterações no envelhecimento da população.

Cancros como o da pele (C44) e do estômago (C16), embora menos predominantes do que os mencionados anteriormente, continuam a apresentar relevância estatística, especialmente em alguns anos específicos. Os dados também mostram que certos tipos de cancro menos prevalentes, como linfoma não Hodgkin (C82-86-96) e tiroideia (C73), registam pequenas variações percentuais ao longo dos anos, mas permanecem entre os dez mais frequentes.

A análise global destes gráficos evidencia não apenas as tendências consistentes ao longo do tempo, mas também as alterações subtis na incidência relativa de alguns cancros. Estes resultados sublinham a importância de uma abordagem multidimensional no combate ao cancro, que inclua medidas de prevenção, diagnóstico precoce e avanços terapêuticos. Além disso, a variação nos dados pode servir como ferramenta para ajustar políticas de saúde pública e reforçar campanhas dirigidas às necessidades mais urgentes.

### 7.2 Comparação nos 10 tipos mais comuns por sexo

| ![](grafico_barras2018.png) | ![](grafico_barras2019.png) |
|:----------------:|:----------------:|
| ![](grafico_barras2020.png) | ![](grafico_barras2021.png) |

Os gráficos apresentados comparam os **dez tipos de cancro mais comuns entre homens e mulheres de 2018 a 2021**, através de barras que representam a incidência anual por sexo. Observa-se uma distinção clara nos tipos de cancro predominantes entre os dois grupos. Entre os **homens**, o cancro da próstata (C61) destaca-se como o mais prevalente ao longo dos quatro anos, seguido por outros como o cancro do pulmão (C34) e o colorretal (C18-C20). Já entre as **mulheres**, o cancro da mama (C50) é consistentemente o mais comum, acompanhado pelo colorretal e pelo cancro do pulmão, ainda que em proporções diferentes das observadas nos homens.

**A análise temporal** revela uma certa estabilidade na posição dos cancros mais incidentes, tanto em homens como em mulheres, sugerindo padrões consistentes de prevalência. Cancros como o da pele (C44) e o do estômago (C16) aparecem em ambos os grupos, embora com menor predominância, demonstrando uma distribuição mais equilibrada entre os sexos. Outros tipos de cancro, como os linfomas não Hodgkin (C82-C86-C96) e o da tiroideia (C73), mantêm posições mais baixas em incidência ao longo dos anos, mas não deixam de ser relevantes para a análise.


