import pandas as pd
import matplotlib.pyplot as plt

# Caminho do ficheiro CSV
file_path = "dadosCancro2020pt2.csv"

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

# Criar a coluna "Total" corretamente
df_agrupado["Total"] = df_agrupado[list(grupos_etarios.keys())].sum(axis=1, min_count=1)

# Garantir que a coluna "Total" é numérica e remover valores NaN
df_agrupado["Total"] = pd.to_numeric(df_agrupado["Total"], errors='coerce').fillna(0)

# Ordenar os dados por "Total" em ordem descendente
df_agrupado = df_agrupado.sort_values(by="Total", ascending=False)

# Selecionar o top 10
df_top10 = df_agrupado.head(10)

# Criar gráficos para cada faixa etária
fig, axes = plt.subplots(3, 2, figsize=(15, 12))
axes = axes.flatten()

for i, grupo in enumerate(grupos_etarios.keys()):
    axes[i].barh(df_top10["TOPOGRAFIA (ICD-10)"], df_top10[grupo], color="skyblue")
    axes[i].set_title(f"Incidência de Cancro - {grupo} (Top 10)")
    axes[i].set_xlabel("Número de Casos")
    axes[i].set_ylabel("Tipologia do Cancro")

plt.tight_layout()
plt.show()