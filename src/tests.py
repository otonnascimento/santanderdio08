# Teste com um dos parâmetros (Total de pedidos)

import pandas as pd

def pedidos_concluidos(df):
    return df[df['status'] == 'concluido'].copy()
def receita_total(df):
    validos = pedidos_concluidos(df)
    return float(validos['receita'].sum())

import pandas as pd

df = pd.read_csv("data_processed/sales_clean.csv", decimal=",", sep=";") 
def total_pedidos(df):
    return pedidos_concluidos(df)['pedido_id'].nunique()
def produtos_vendidos(df):
    return int(pedidos_concluidos(df)['quantidade'].sum())
def clientes_unicos(df):
    return pedidos_concluidos(df)['cliente_id'].nunique()
df.head()
print(total_pedidos(df))