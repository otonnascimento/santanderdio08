# Extração dos dados - 1 

import pandas as pd 
df = pd.read_csv("https://raw.githubusercontent.com/otonnascimento/santanderdio08/main/data.csv")

print(df.head())
print(df.shape)
print(df.dtypes)
print("-" * 30)

# Organização da Tabela - 1.2

df.columns = df.columns.str.strip()
df['data'] = pd.to_datetime(df['data'], errors='coerce')
df['mes'] = df['data'].dt.to_period('M').astype(str)
df['status'] = df['status'].str.strip().str.lower()
df = df.drop_duplicates()

df['receita'] = df['quantidade'] * df['preco_unitario']
#
import os
os.makedirs("data_processed", exist_ok=True)
df.to_csv("data_processed/sales_clean.csv", index=False, decimal=",", sep=";")
print("\n[Deu certo!] 0 dado limpo foi salvo em data_processed/sales_clean.csv")
#
import pandas as pd
df_limpo = pd.read_csv("data_processed/sales_clean.csv", decimal=",", sep=";")
df_limpo.head()