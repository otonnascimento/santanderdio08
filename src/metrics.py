# Filtro reutilizável - 2.1

import pandas as pd
def pedidos_concluidos(df):
    return df[df['status'] == 'concluido'].copy()
def receita_total(df):
    validos = pedidos_concluidos(df)
    return float(validos['receita'].sum())

# Contar a quantidade de pedidos - 2.2

import pandas as pd
def total_pedidos(df):
    return pedidos_concluidos(df)['pedido_id'].nunique()
def produtos_vendidos(df):
    return int(pedidos_concluidos(df)['quantidade'].sum())
def clientes_unicos(df):
    return pedidos_concluidos(df)['cliente_id'].nunique()


# Ticket médio c/ proteção

def ticket_medio(df):
    pedidos = total_pedidos(df)
    if pedidos == 0:
        return 0.0
    return receita_total(df) / pedidos

# Taxa de cancelamento

def taxa_cancelamento(df):
    total = df['pedido_id'].nunique()
    cancelados = df.loc[
        df['status'] == 'cancelado','pedido_id'
    ].nunique()
    return (cancelados / total * 100) if total else 0.0

# Alimentar os gráficos

def receita_por_mes(df):
    validos = pedidos_concluidos(df)
    return (
        validos.groupby('mes', as_index=False)['receita']
        .sum()
        .sort_values('mes')
    )

# Testes realizados no tests.py