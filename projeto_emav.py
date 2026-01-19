import pandas as pd
import csv
import seaborn as sns # type: ignore
import matplotlib.pyplot as plt # type: ignore
import numpy as np

# Carregar os datasets
cancro2018=pd.read_csv("dadosCancro2018.csv",sep=";")
cancro2018pt2=pd.read_csv("dadosCancro2018pt2.csv",sep=";")

cancro2019=pd.read_csv("dadosCancro2019.csv",sep=";")
cancro2019pt2=pd.read_csv("dadosCancro2019pt2.csv",sep=";")

cancro2020=pd.read_csv("dadosCancro2020.csv",sep=";")
cancro2020pt2=pd.read_csv("dadosCancro2020pt2.csv",sep=";")

cancro2021=pd.read_csv("dadosCancro2021.csv",sep=";")
cancro2021pt2=pd.read_csv("dadosCancro2021pt2.csv",sep=";")

#Para criar apenas um csv para os csvs de cancro de 2018 e 2020
# Concatenar os DataFrames de cada ano
df_2018 = pd.concat([cancro2018, cancro2018pt2], axis=1)
df_2019 = pd.concat([cancro2019, cancro2019pt2], axis=1)
df_2020 = pd.concat([cancro2020, cancro2020pt2], axis=1)
df_2021 = pd.concat([cancro2021, cancro2021pt2], axis=1)

# Adicionar cabeçalho para cada conjunto de dados
df_2018.columns = [f'{col}_2018' for col in df_2018.columns]
df_2019.columns = [f'{col}_2019' for col in df_2019.columns]
df_2020.columns = [f'{col}_2020' for col in df_2020.columns]
df_2021.columns = [f'{col}_2021' for col in df_2021.columns]

# Concatenar os DataFrames dos anos
df_concatenado = pd.concat([df_2018, df_2019, df_2020, df_2021], axis=1)

# Guardar permanentemente num ficheiro CSV
dadosCancro18192021 = 'dadosCancro2018_2019_2020_2021Combinados.csv'
df_concatenado.to_csv(dadosCancro18192021, index=False, sep=';', encoding='utf-8')

dadosCancro18192021 = pd.read_csv('dadosCancro2018_2019_2020_2021Combinados.csv', sep=';')

##Análise dos dados de cancro em 2022
#Limpeza do datset
cancro2022=pd.read_csv("dadosCancro2022.csv",sep=";")
cancro2022=cancro2022.drop(columns=['Rank(new cases)','Rank(deaths)'],errors='ignore')
cancro2022=cancro2022.fillna(0)

# Guardar as alterações no ficheiro CSV original
nomeFicheiro2022 = 'dadosCancro2022.csv'  # Use o nome do seu ficheiro original
cancro2022.to_csv(nomeFicheiro2022, index=False, sep=';', encoding='utf-8')

#Análise de dados de cancros em 2018(pré-covid)

#Top 10 de cancro no total gráfico circular com percentagens
top102018=(dadosCancro18192021[:-1].sort_values(["Novos casos HM_2018"],ascending=False)).head(10)
plt.figure(figsize=(8, 8))  # Ajustar o tamanho do gráfico se necessário
plt.pie(top102018["Novos casos HM_2018"], labels=top102018["TOPOGRAFIA (ICD-10)_2018"], autopct='%1.1f%%', startangle=140)
plt.title("Top 10 Casos de Cancro por Topografia (2018)",y=1.1)
plt.axis('equal')  # Garante que o gráfico seja um círculo perfeito
plt.savefig('grafico_circular2018.png')

dadosCancro18192021["Novos casos H_2018"] = pd.to_numeric(dadosCancro18192021["Novos casos H_2018"], errors='coerce')
dadosCancro18192021["Novos casos M_2018"] = pd.to_numeric(dadosCancro18192021["Novos casos M_2018"], errors='coerce')

top10homens2018 = (dadosCancro18192021.sort_values(by=["Novos casos H_2018"], ascending=False)).head(10)
top10mulheres2018=(dadosCancro18192021.sort_values(by=["Novos casos M_2018"], ascending=False)).head(10)

# Remover valores nulos (NaN)
dadosCancro18192021 = dadosCancro18192021.dropna(subset=["Novos casos H_2018", "Novos casos M_2018"])

fig, axes = plt.subplots(1, 2, figsize=(15, 8))  # 1 linha, 2 colunas de subtramas
# Gráfico de barras para homens
sns.barplot(x="TOPOGRAFIA (ICD-10)_2018", y="Novos casos H_2018", data=top10homens2018, ax=axes[0], color="skyblue")
axes[0].set_title("Top 10 Cancros Mais Comuns em Homens (2018)")
axes[0].set_xlabel("Topografia")
axes[0].set_ylabel("Novos Casos H")
axes[0].tick_params(axis='x', rotation=45)
axes[0].tick_params(axis='x', labelsize=8)  # Rotacionar rótulos do eixo x para melhor legibilidade
axes[0].set_xticklabels(axes[0].get_xticklabels(), ha='right')

# Gráfico de barras para mulheres
sns.barplot(x="TOPOGRAFIA (ICD-10)_2018", y="Novos casos M_2018", data=top10mulheres2018, ax=axes[1], color="salmon")
axes[1].set_title("Top 10 Cancros Mais Comuns em Mulheres (2018)")
axes[1].set_xlabel("Topografia")
axes[1].set_ylabel("Novos Casos M")
axes[1].tick_params(axis='x', rotation=45)
axes[1].tick_params(axis='x', labelsize=8)  # Rotacionar rótulos do eixo x para melhor legibilidade
axes[1].set_xticklabels(axes[1].get_xticklabels(), ha='right')

# Ajustar o layout para evitar sobreposição
plt.tight_layout()
plt.savefig('grafico_barras2018.png')

### Grafico com TOP 10 da Tipologia por Faixa Etaria 2018 ###
# Caminho do ficheiro CSV
file_path = "dadosCancro2018pt2.csv"

# ano do nome do ficheiro
year = '2018'

# Carregar os dados com delimitador correto e tratar separadores decimais
df = pd.read_csv(file_path, delimiter=";", decimal=",")

# Converter todas as colunas numéricas corretamente
df.iloc[:, 2:] = df.iloc[:, 2:].apply(pd.to_numeric, errors='coerce')

# Definir os grupos etários
grupos_etarios = {
    "Criancas": ["<1", "01-04", "05-09", "10-14"],
    "Adolescentes": ["15-19", "20-24"],
    "Jovens_Adultos": ["25-29", "30-34"],
    "Adultos": ["35-39", "40-44", "45-49", "50-54", "55-59", "60-64"],
    "Idosos": ["65-69", "70-74", "75-79", "80-84", "85+"]
}

# Criar um novo dataframe com os grupos etários agregados
df_agrupado = df.copy()
for grupo, colunas in grupos_etarios.items():
    df_agrupado[grupo] = df[colunas].sum(axis=1)

# Selecionar apenas as colunas relevantes
df_agrupado = df_agrupado[["TOPOGRAFIA (ICD-10)"] + list(grupos_etarios.keys())]

# Converter todas as colunas numéricas para garantir o formato correto
df_agrupado[list(grupos_etarios.keys())] = df_agrupado[list(grupos_etarios.keys())].apply(pd.to_numeric, errors='coerce')

# Criar gráficos para cada faixa etária
fig, axes = plt.subplots(3, 2, figsize=(15, 12))
axes = axes.flatten()

for i, grupo in enumerate(grupos_etarios.keys()):
    # Selecionar o top 10 para cada faixa etária
    df_top10 = df_agrupado.nlargest(10, grupo)
    
    # Criar gráfico
    axes[i].barh(df_top10["TOPOGRAFIA (ICD-10)"], df_top10[grupo], color="skyblue")
    axes[i].set_title(f"Incidência de Cancro - {grupo} (Top 10) - {year}")
    axes[i].set_xlabel("Número de Casos")
    axes[i].set_ylabel("Tipologia do Cancro")

fig.delaxes(axes[5])

plt.tight_layout()
plt.savefig('grafico_barras_faixas_2018.png')

### Comparativo de Taxa Portugal / Europa / Mundial 2018 ###
# Caminho do ficheiro CSV
file_path = "dadosCancro2018.csv"

# Definir o ano manualmente
year = '2018'

# Carregar os dados com delimitador correto e tratar separadores decimais
df = pd.read_csv(file_path, delimiter=";", decimal=",")

# Converter as colunas numéricas corretamente
cols_numericas = ["Taxa bruta HM", "Taxa Padrão Europeia HM", "Taxa Padrão Mundial HM"]
df[cols_numericas] = df[cols_numericas].apply(pd.to_numeric, errors='coerce')

# Estatísticas descritivas
descriptive_stats = df[cols_numericas].describe()
print("Estatísticas Descritivas:\n", descriptive_stats)

# Criar gráfico comparativo com barras agrupadas
fig, ax = plt.subplots(figsize=(12, 12))
x = np.arange(len(df))  # Posições para as barras
width = 0.3  # Largura das barras

ax.bar(x - width, df["Taxa bruta HM"], width, color='blue', label="Portugal")
ax.bar(x, df["Taxa Padrão Europeia HM"], width, color='green', label="Europa")
ax.bar(x + width, df["Taxa Padrão Mundial HM"], width, color='red', label="Mundial")

# Ajustar labels e títulos
ax.set_xticks(x)
ax.set_xticklabels(df["TOPOGRAFIA (ICD-10)"], rotation=45, ha='right', fontsize=8)
ax.set_ylabel("Taxa de Incidência")
ax.set_title(f"Comparação das Taxas de Incidência de Cancro - {year}")
ax.legend()

plt.tight_layout()
plt.savefig('grafico_barras_europeia_mundial_2018.png')

# Criar gráfico de diferenças entre Portugal e os padrões
fig, ax = plt.subplots(figsize=(12, 6))
dif_europa = df["Taxa bruta HM"] - df["Taxa Padrão Europeia HM"]
dif_mundial = df["Taxa bruta HM"] - df["Taxa Padrão Mundial HM"]
ax.bar(x - width/2, dif_europa, width, color='purple', label="Portugal - Europa")
ax.bar(x + width/2, dif_mundial, width, color='orange', label="Portugal - Mundial")

ax.set_xticks(x)
ax.set_xticklabels(df["TOPOGRAFIA (ICD-10)"], rotation=45, ha='right', fontsize=8)
ax.set_ylabel("Diferença de Taxa de Incidência")
ax.set_title(f"Diferença de Incidência de Cancro entre Portugal e Padrões - {year}")
ax.legend()
plt.tight_layout()
plt.savefig('grafico_barras_europeia_2018.png')

#Análise de dados de cancros em 2019

#Top 10 de cancro no total gráfico circular com percentagens
top102019=(dadosCancro18192021[:-1].sort_values(["Novos casos HM_2019"],ascending=False)).head(10)
plt.figure(figsize=(8, 8))  # Ajustar o tamanho do gráfico se necessário
plt.pie(top102018["Novos casos HM_2019"], labels=top102018["TOPOGRAFIA (ICD-10)_2019"], autopct='%1.1f%%', startangle=140)
plt.title("Top 10 Casos de Cancro por Topografia (2019)",y=1.1)
plt.axis('equal')  # Garante que o gráfico seja um círculo perfeito
plt.savefig('grafico_circular2019.png')

dadosCancro18192021["Novos casos H_2019"] = pd.to_numeric(dadosCancro18192021["Novos casos H_2019"], errors='coerce')
dadosCancro18192021["Novos casos M_2019"] = pd.to_numeric(dadosCancro18192021["Novos casos M_2019"], errors='coerce')

top10homens2019= (dadosCancro18192021.sort_values(by=["Novos casos H_2019"], ascending=False)).head(10)
top10mulheres2019=(dadosCancro18192021.sort_values(by=["Novos casos M_2019"], ascending=False)).head(10)

# Remover valores nulos (NaN)
dadosCancro18192021 = dadosCancro18192021.dropna(subset=["Novos casos H_2019", "Novos casos M_2019"])

fig, axes = plt.subplots(1, 2, figsize=(15, 8))  # 1 linha, 2 colunas de subtramas
# Gráfico de barras para homens
sns.barplot(x="TOPOGRAFIA (ICD-10)_2019", y="Novos casos H_2019", data=top10homens2019, ax=axes[0], color="skyblue")
axes[0].set_title("Top 10 Cancros Mais Comuns em Homens (2019)")
axes[0].set_xlabel("Topografia")
axes[0].set_ylabel("Novos Casos H")
axes[0].tick_params(axis='x', rotation=45)
axes[0].tick_params(axis='x', labelsize=8)  # Rotacionar rótulos do eixo x para melhor legibilidade
axes[0].set_xticklabels(axes[0].get_xticklabels(), ha='right')

# Gráfico de barras para mulheres
sns.barplot(x="TOPOGRAFIA (ICD-10)_2019", y="Novos casos M_2019", data=top10mulheres2019, ax=axes[1], color="salmon")
axes[1].set_title("Top 10 Cancros Mais Comuns em Mulheres (2019)")
axes[1].set_xlabel("Topografia")
axes[1].set_ylabel("Novos Casos M")
axes[1].tick_params(axis='x', rotation=45)
axes[1].tick_params(axis='x', labelsize=8)  # Rotacionar rótulos do eixo x para melhor legibilidade
axes[1].set_xticklabels(axes[1].get_xticklabels(), ha='right')

# Ajustar o layout para evitar sobreposição
plt.tight_layout()
plt.savefig('grafico_barras2019.png')

### Grafico com TOP 10 da Tipologia por Faixa Etaria 2018 ###
# Caminho do ficheiro CSV
file_path = "dadosCancro2019pt2.csv"

# ano do nome do ficheiro
year = '2019'

# Carregar os dados com delimitador correto e tratar separadores decimais
df = pd.read_csv(file_path, delimiter=";", decimal=",")

# Converter todas as colunas numéricas corretamente
df.iloc[:, 2:] = df.iloc[:, 2:].apply(pd.to_numeric, errors='coerce')

# Definir os grupos etários
grupos_etarios = {
    "Criancas": ["<1", "01-04", "05-09", "10-14"],
    "Adolescentes": ["15-19", "20-24"],
    "Jovens_Adultos": ["25-29", "30-34"],
    "Adultos": ["35-39", "40-44", "45-49", "50-54", "55-59", "60-64"],
    "Idosos": ["65-69", "70-74", "75-79", "80-84", "85+"]
}

# Criar um novo dataframe com os grupos etários agregados
df_agrupado = df.copy()
for grupo, colunas in grupos_etarios.items():
    df_agrupado[grupo] = df[colunas].sum(axis=1)

# Selecionar apenas as colunas relevantes
df_agrupado = df_agrupado[["TOPOGRAFIA (ICD-10)"] + list(grupos_etarios.keys())]

# Converter todas as colunas numéricas para garantir o formato correto
df_agrupado[list(grupos_etarios.keys())] = df_agrupado[list(grupos_etarios.keys())].apply(pd.to_numeric, errors='coerce')

# Criar gráficos para cada faixa etária
fig, axes = plt.subplots(3, 2, figsize=(15, 12))
axes = axes.flatten()

for i, grupo in enumerate(grupos_etarios.keys()):
    # Selecionar o top 10 para cada faixa etária
    df_top10 = df_agrupado.nlargest(10, grupo)
    
    # Criar gráfico
    axes[i].barh(df_top10["TOPOGRAFIA (ICD-10)"], df_top10[grupo], color="skyblue")
    axes[i].set_title(f"Incidência de Cancro - {grupo} (Top 10) - {year}")
    axes[i].set_xlabel("Número de Casos")
    axes[i].set_ylabel("Tipologia do Cancro")

fig.delaxes(axes[5])

plt.tight_layout()
plt.savefig('grafico_barras_faixas_2019.png')

### Comparativo de Taxa Portugal / Europa / Mundial 2018 ###
# Caminho do ficheiro CSV
file_path = "dadosCancro2019.csv"

# Definir o ano manualmente
year = '2019'

# Carregar os dados com delimitador correto e tratar separadores decimais
df = pd.read_csv(file_path, delimiter=";", decimal=",")

# Converter as colunas numéricas corretamente
cols_numericas = ["Taxa bruta HM", "Taxa Padrão Europeia HM", "Taxa Padrão Mundial HM"]
df[cols_numericas] = df[cols_numericas].apply(pd.to_numeric, errors='coerce')

# Estatísticas descritivas
descriptive_stats = df[cols_numericas].describe()
print("Estatísticas Descritivas:\n", descriptive_stats)

# Criar gráfico comparativo com barras agrupadas
fig, ax = plt.subplots(figsize=(12, 12))
x = np.arange(len(df))  # Posições para as barras
width = 0.3  # Largura das barras

ax.bar(x - width, df["Taxa bruta HM"], width, color='blue', label="Portugal")
ax.bar(x, df["Taxa Padrão Europeia HM"], width, color='green', label="Europa")
ax.bar(x + width, df["Taxa Padrão Mundial HM"], width, color='red', label="Mundial")

# Ajustar labels e títulos
ax.set_xticks(x)
ax.set_xticklabels(df["TOPOGRAFIA (ICD-10)"], rotation=45, ha='right', fontsize=8)
ax.set_ylabel("Taxa de Incidência")
ax.set_title(f"Comparação das Taxas de Incidência de Cancro - {year}")
ax.legend()

plt.tight_layout()
plt.savefig('grafico_barras_europeia_mundial_2019.png')

# Criar gráfico de diferenças entre Portugal e os padrões
fig, ax = plt.subplots(figsize=(12, 6))
dif_europa = df["Taxa bruta HM"] - df["Taxa Padrão Europeia HM"]
dif_mundial = df["Taxa bruta HM"] - df["Taxa Padrão Mundial HM"]
ax.bar(x - width/2, dif_europa, width, color='purple', label="Portugal - Europa")
ax.bar(x + width/2, dif_mundial, width, color='orange', label="Portugal - Mundial")

ax.set_xticks(x)
ax.set_xticklabels(df["TOPOGRAFIA (ICD-10)"], rotation=45, ha='right', fontsize=8)
ax.set_ylabel("Diferença de Taxa de Incidência")
ax.set_title(f"Diferença de Incidência de Cancro entre Portugal e Padrões - {year}")
ax.legend()

plt.tight_layout()
plt.savefig('grafico_barras_europeia_2019.png')


##Análise dos dados de cancro de 2020(durante a pandemia)

#Top 10 de cancro no total gráfico circular com percentagens
top102020=(dadosCancro18192021[:-1].sort_values(["Novos casos HM_2020"],ascending=False)).head(10)
plt.figure(figsize=(8, 8))  # Ajustar o tamanho do gráfico se necessário
plt.pie(top102020["Novos casos HM_2020"], labels=top102020["TOPOGRAFIA (ICD-10)_2020"], autopct='%1.1f%%', startangle=140)
plt.title("Top 10 Casos de Cancro por Topografia (2020)",y=1.1)
plt.axis('equal')  # Garante que o gráfico seja um círculo perfeito
plt.savefig('grafico_circular2020.png')

dadosCancro18192021["Novos casos H_2020"] = pd.to_numeric(dadosCancro18192021["Novos casos H_2020"], errors='coerce')
dadosCancro18192021["Novos casos M_2020"] = pd.to_numeric(dadosCancro18192021["Novos casos M_2020"], errors='coerce')

dadosCancro18192021 = dadosCancro18192021.dropna(subset=["Novos casos H_2020","Novos casos M_2020"])

top10mulheres2020=(dadosCancro18192021[:-1].sort_values(by=["Novos casos M_2020"], ascending=False)).head(10)
top10homens2020=(dadosCancro18192021[:-1].sort_values(by=["Novos casos H_2020"], ascending=False)).head(10)


fig, axes = plt.subplots(1, 2, figsize=(15, 8))  # 1 linha, 2 colunas de subtramas(gráficos])
# Gráfico de barras para homens
sns.barplot(x="TOPOGRAFIA (ICD-10)_2020", y="Novos casos H_2020", data=top10homens2020, ax=axes[0], color="skyblue")
axes[0].set_title("Top 10 Cancros Mais Comuns em Homens (2020)")
axes[0].set_xlabel("Topografia (ICD-10)")
axes[0].set_ylabel("Nº novos casos Masc.")
axes[0].tick_params(axis='x', rotation=45) # Rotacionar rótulos do eixo x para melhor legibilidade
axes[0].tick_params(axis='x', labelsize=8) 
axes[0].set_xticklabels(axes[0].get_xticklabels(), ha='right')

# Gráfico de barras para mulheres
sns.barplot(x="TOPOGRAFIA (ICD-10)_2020", y="Novos casos M_2020", data=top10mulheres2020, ax=axes[1], color="salmon")
axes[1].set_title("Top 10 Cancros Mais Comuns em Mulheres (2020)")
axes[1].set_xlabel("Topografia (ICD-10)")
axes[1].set_ylabel("Nº novos casos Fem.")
axes[1].tick_params(axis='x', rotation=45) # Rotacionar rótulos do eixo x para melhor legibilidade
axes[1].tick_params(axis='x', labelsize=8)  
axes[1].set_xticklabels(axes[1].get_xticklabels(), ha='right')

# Ajustar o layout para evitar sobreposição
plt.tight_layout()
plt.savefig('grafico_barras2020.png')

### Grafico com TOP 10 da Tipologia por Faixa Etaria 2020 ###
# Caminho do ficheiro CSV
file_path = "dadosCancro2020pt2.csv"

# Extrair o ano do nome do ficheiro
year = '2020'

# Carregar os dados com delimitador correto e tratar separadores decimais
df = pd.read_csv(file_path, delimiter=";", decimal=",")

# Converter todas as colunas numéricas corretamente
df.iloc[:, 2:] = df.iloc[:, 2:].apply(pd.to_numeric, errors='coerce')

# Definir os grupos etários
grupos_etarios = {
    "Criancas": ["<1", "1-4", "5-9", "10-14"],
    "Adolescentes": ["15-19", "20-24"],
    "Jovens_Adultos": ["25-29", "30-34"],
    "Adultos": ["35-39", "40-44", "45-49", "50-54", "55-59", "60-64"],
    "Idosos": ["65-69", "70-74", "75-79", "80-84", "85+"]
}

# Criar um novo dataframe com os grupos etários agregados
df_agrupado = df.copy()
for grupo, colunas in grupos_etarios.items():
    df_agrupado[grupo] = df[colunas].sum(axis=1)

# Selecionar apenas as colunas relevantes
df_agrupado = df_agrupado[["TOPOGRAFIA (ICD-10)"] + list(grupos_etarios.keys())]

# Converter todas as colunas numéricas para garantir o formato correto
df_agrupado[list(grupos_etarios.keys())] = df_agrupado[list(grupos_etarios.keys())].apply(pd.to_numeric, errors='coerce')

# Criar gráficos para cada faixa etária
fig, axes = plt.subplots(3, 2, figsize=(15, 12))
axes = axes.flatten()

for i, grupo in enumerate(grupos_etarios.keys()):
    # Selecionar o top 10 para cada faixa etária
    df_top10 = df_agrupado.nlargest(10, grupo)
    
    # Criar gráfico
    axes[i].barh(df_top10["TOPOGRAFIA (ICD-10)"], df_top10[grupo], color="skyblue")
    axes[i].set_title(f"Incidência de Cancro - {grupo} (Top 10) - {year}")
    axes[i].set_xlabel("Número de Casos")
    axes[i].set_ylabel("Tipologia do Cancro")

fig.delaxes(axes[5])

plt.tight_layout()
plt.savefig('grafico_barras_faixas_2020.png')

### Comparativo de Taxa Portugal / Europa / Mundial 2020 ###
# Caminho do ficheiro CSV
file_path = "dadosCancro2020.csv"

# Definir o ano manualmente
year = 2020

# Carregar os dados com delimitador correto e tratar separadores decimais
df = pd.read_csv(file_path, delimiter=";", decimal=",")

# Converter as colunas numéricas corretamente
cols_numericas = ["Taxa bruta HM", "Taxa Padrão Europeia HM", "Taxa Padrão Mundial HM"]
df[cols_numericas] = df[cols_numericas].apply(pd.to_numeric, errors='coerce')

# Estatísticas descritivas
descriptive_stats = df[cols_numericas].describe()
print("Estatísticas Descritivas:\n", descriptive_stats)

# Criar gráfico comparativo com barras agrupadas
fig, ax = plt.subplots(figsize=(12, 12))
x = np.arange(len(df))  # Posições para as barras
width = 0.3  # Largura das barras

ax.bar(x - width, df["Taxa bruta HM"], width, color='blue', label="Portugal")
ax.bar(x, df["Taxa Padrão Europeia HM"], width, color='green', label="Europa")
ax.bar(x + width, df["Taxa Padrão Mundial HM"], width, color='red', label="Mundial")

# Ajustar labels e títulos
ax.set_xticks(x)
ax.set_xticklabels(df["TOPOGRAFIA (ICD-10)"], rotation=45, ha='right', fontsize=8)
ax.set_ylabel("Taxa de Incidência")
ax.set_title(f"Comparação das Taxas de Incidência de Cancro - {year}")
ax.legend()

plt.tight_layout()
plt.savefig('grafico_barras_europeias_mundiais_2020.png')

# Criar gráfico de diferenças entre Portugal e os padrões
fig, ax = plt.subplots(figsize=(12, 6))
dif_europa = df["Taxa bruta HM"] - df["Taxa Padrão Europeia HM"]
dif_mundial = df["Taxa bruta HM"] - df["Taxa Padrão Mundial HM"]
ax.bar(x - width/2, dif_europa, width, color='purple', label="Portugal - Europa")
ax.bar(x + width/2, dif_mundial, width, color='orange', label="Portugal - Mundial")

ax.set_xticks(x)
ax.set_xticklabels(df["TOPOGRAFIA (ICD-10)"], rotation=45, ha='right', fontsize=8)
ax.set_ylabel("Diferença de Taxa de Incidência")
ax.set_title(f"Diferença de Incidência de Cancro entre Portugal e Padrões - {year}")
ax.legend()

plt.tight_layout()
plt.savefig('grafico_barras_europeias.png')



#Análise de dados de cancros em 2021(pré-covid)

#Top 10 de cancro no total gráfico circular com percentagens
top102021=(dadosCancro18192021[:-1].sort_values(["Novos casos HM_2021"],ascending=False)).head(10)
plt.figure(figsize=(8, 8))  # Ajustar o tamanho do gráfico se necessário
plt.pie(top102018["Novos casos HM_2021"], labels=top102018["TOPOGRAFIA (ICD-10)_2021"], autopct='%1.1f%%', startangle=140)
plt.title("Top 10 Casos de Cancro por Topografia (2021)",y=1.1)
plt.axis('equal')  # Garante que o gráfico seja um círculo perfeito
plt.savefig('grafico_circular2021.png')

dadosCancro18192021["Novos casos H_2021"] = pd.to_numeric(dadosCancro18192021["Novos casos H_2021"], errors='coerce')
dadosCancro18192021["Novos casos M_2021"] = pd.to_numeric(dadosCancro18192021["Novos casos M_2021"], errors='coerce')

top10homens2021= (dadosCancro18192021.sort_values(by=["Novos casos H_2021"], ascending=False)).head(10)
top10mulheres2021=(dadosCancro18192021.sort_values(by=["Novos casos M_2021"], ascending=False)).head(10)

# Remover valores nulos (NaN)
dadosCancro18192021 = dadosCancro18192021.dropna(subset=["Novos casos H_2021", "Novos casos M_2021"])

fig, axes = plt.subplots(1, 2, figsize=(15, 8))  # 1 linha, 2 colunas de subtramas
# Gráfico de barras para homens
sns.barplot(x="TOPOGRAFIA (ICD-10)_2021", y="Novos casos H_2021", data=top10homens2021, ax=axes[0], color="skyblue")
axes[0].set_title("Top 10 Cancros Mais Comuns em Homens (2021)")
axes[0].set_xlabel("Topografia")
axes[0].set_ylabel("Novos Casos H")
axes[0].tick_params(axis='x', rotation=45)
axes[0].tick_params(axis='x', labelsize=8)  # Rotacionar rótulos do eixo x para melhor legibilidade
axes[0].set_xticklabels(axes[0].get_xticklabels(), ha='right')

# Gráfico de barras para mulheres
sns.barplot(x="TOPOGRAFIA (ICD-10)_2021", y="Novos casos M_2021", data=top10mulheres2021, ax=axes[1], color="salmon")
axes[1].set_title("Top 10 Cancros Mais Comuns em Mulheres (2021)")
axes[1].set_xlabel("Topografia")
axes[1].set_ylabel("Novos Casos M")
axes[1].tick_params(axis='x', rotation=45)
axes[1].tick_params(axis='x', labelsize=8)  # Rotacionar rótulos do eixo x para melhor legibilidade
axes[1].set_xticklabels(axes[1].get_xticklabels(), ha='right')

# Ajustar o layout para evitar sobreposição
plt.tight_layout()
plt.savefig('grafico_barras2021.png')

### Grafico com TOP 10 da Tipologia por Faixa Etaria 2018 ###
# Caminho do ficheiro CSV
file_path = "dadosCancro2021pt2.csv"

# ano do nome do ficheiro
year = '2021'

# Carregar os dados com delimitador correto e tratar separadores decimais
df = pd.read_csv(file_path, delimiter=";", decimal=",")

# Converter todas as colunas numéricas corretamente
df.iloc[:, 2:] = df.iloc[:, 2:].apply(pd.to_numeric, errors='coerce')

# Definir os grupos etários
grupos_etarios = {
    "Criancas": ["<1", "01-04", "05-09", "10-14"],
    "Adolescentes": ["15-19", "20-24"],
    "Jovens_Adultos": ["25-29", "30-34"],
    "Adultos": ["35-39", "40-44", "45-49", "50-54", "55-59", "60-64"],
    "Idosos": ["65-69", "70-74", "75-79", "80-84", "85+"]
}

# Criar um novo dataframe com os grupos etários agregados
df_agrupado = df.copy()
for grupo, colunas in grupos_etarios.items():
    df_agrupado[grupo] = df[colunas].sum(axis=1)

# Selecionar apenas as colunas relevantes
df_agrupado = df_agrupado[["TOPOGRAFIA (ICD-10)"] + list(grupos_etarios.keys())]

# Converter todas as colunas numéricas para garantir o formato correto
df_agrupado[list(grupos_etarios.keys())] = df_agrupado[list(grupos_etarios.keys())].apply(pd.to_numeric, errors='coerce')

# Criar gráficos para cada faixa etária
fig, axes = plt.subplots(3, 2, figsize=(15, 12))
axes = axes.flatten()

for i, grupo in enumerate(grupos_etarios.keys()):
    # Selecionar o top 10 para cada faixa etária
    df_top10 = df_agrupado.nlargest(10, grupo)
    
    # Criar gráfico
    axes[i].barh(df_top10["TOPOGRAFIA (ICD-10)"], df_top10[grupo], color="skyblue")
    axes[i].set_title(f"Incidência de Cancro - {grupo} (Top 10) - {year}")
    axes[i].set_xlabel("Número de Casos")
    axes[i].set_ylabel("Tipologia do Cancro")

fig.delaxes(axes[5])

plt.tight_layout()
plt.savefig('grafico_barras_faixas_2021.png')

### Comparativo de Taxa Portugal / Europa / Mundial 2018 ###
# Caminho do ficheiro CSV
file_path = "dadosCancro2021.csv"

# Definir o ano manualmente
year = '2021'

# Carregar os dados com delimitador correto e tratar separadores decimais
df = pd.read_csv(file_path, delimiter=";", decimal=",")

# Converter as colunas numéricas corretamente
cols_numericas = ["Taxa bruta HM", "Taxa Padrão Europeia HM", "Taxa Padrão Mundial HM"]
df[cols_numericas] = df[cols_numericas].apply(pd.to_numeric, errors='coerce')

# Estatísticas descritivas
descriptive_stats = df[cols_numericas].describe()
print("Estatísticas Descritivas:\n", descriptive_stats)

# Criar gráfico comparativo com barras agrupadas
fig, ax = plt.subplots(figsize=(12, 12))
x = np.arange(len(df))  # Posições para as barras
width = 0.3  # Largura das barras

ax.bar(x - width, df["Taxa bruta HM"], width, color='blue', label="Portugal")
ax.bar(x, df["Taxa Padrão Europeia HM"], width, color='green', label="Europa")
ax.bar(x + width, df["Taxa Padrão Mundial HM"], width, color='red', label="Mundial")

# Ajustar labels e títulos
ax.set_xticks(x)
ax.set_xticklabels(df["TOPOGRAFIA (ICD-10)"], rotation=45, ha='right', fontsize=8)
ax.set_ylabel("Taxa de Incidência")
ax.set_title(f"Comparação das Taxas de Incidência de Cancro - {year}")
ax.legend()

plt.tight_layout()
plt.savefig('grafico_barras_europeia_mundial_2021.png')

# Criar gráfico de diferenças entre Portugal e os padrões
fig, ax = plt.subplots(figsize=(12, 6))
dif_europa = df["Taxa bruta HM"] - df["Taxa Padrão Europeia HM"]
dif_mundial = df["Taxa bruta HM"] - df["Taxa Padrão Mundial HM"]
ax.bar(x - width/2, dif_europa, width, color='purple', label="Portugal - Europa")
ax.bar(x + width/2, dif_mundial, width, color='orange', label="Portugal - Mundial")

ax.set_xticks(x)
ax.set_xticklabels(df["TOPOGRAFIA (ICD-10)"], rotation=45, ha='right', fontsize=8)
ax.set_ylabel("Diferença de Taxa de Incidência")
ax.set_title(f"Diferença de Incidência de Cancro entre Portugal e Padrões - {year}")
ax.legend()

plt.tight_layout()
plt.savefig('grafico_barras_europeia_2021.png')


##Análise de dados de cancro em 2022

#Top 10 de cancro no total gráfico circular com percentagens
top102022=(cancro2022[:-2].sort_values(["Number of new cases"],ascending=False)).head(10)
plt.figure(figsize=(8, 8))  # Ajustar o tamanho do gráfico se necessário
plt.pie(top102022["Number of new cases"], labels=top102022["Cancer"], autopct='%1.1f%%', startangle=140)
plt.title("Top 10 Casos de Cancro por Topografia(2022)",y=1.1)
plt.axis('equal')  # Garante que o gráfico seja um círculo perfeito
plt.savefig('grafico_circular2022.png')
plt.show()


