import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Caminho do ficheiro CSV
file_path = "dadosCancro2018.csv"

# Definir o ano manualmente
year = 2018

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
plt.show()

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
plt.show()
