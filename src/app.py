import streamlit as st
import pandas as pd
import plotly.express as px
import os
from dotenv import load_dotenv
from openai import OpenAI

# Importar as métricas
from metrics import (
    receita_total,
    total_pedidos,
    ticket_medio,
    receita_por_mes,
)

load_dotenv()
client = OpenAI(
    base_url = "https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Dados limpos
df = pd.read_csv("data_processed/sales_clean.csv", sep=";", decimal=",")

# Título
st.title('DataPilot - Oton Github')

# Filtros
categorias = st.sidebar.multiselect(
    'Categorias', sorted(df['categoria'].unique())
)
df_filtrado = df.copy()
if categorias:
    df_filtrado =df[
        df['categoria'].isin(categorias)
    ]

col1, col2, col3 = st.columns(3)
col1.metric('Receita total', f'R$ {receita_total(df_filtrado):,.2f}')
col2.metric('Pedidos', total_pedidos(df_filtrado))
col3.metric('Ticket médio', f'R$ {ticket_medio(df_filtrado):,.2f}')

# Plofly
dados = receita_por_mes(df_filtrado)
fig = px.line(
    dados, x='mes', y='receita', markers=True,
    title='Receita por mês'
)
st.plotly_chart(fig, use_container_width=True)

# Open Router
def responder(pergunta, df_filtrado):
    resultado = {
        'receita_total': receita_total(df_filtrado),
        'total_pedidos': total_pedidos(df_filtrado),
        'ticket_medio': ticket_medio(df_filtrado),
}

    prompt= f'''Explique em português, sem inventar dados e de forma clara
Pergunta: {pergunta}
Resultado calculado: {resultado}'''
    completions = client.chat.completions.create(
        model=os.getenv("OPENROUTER_MODEL", "openrouter/free"),
        messages=[{'role': 'user', 'content': prompt}]
)
    return completions.choices[0].message.content

if 'mensagens' not in st.session_state:
    st.session_state.mensagens = []

pergunta = st.chat_input('Pergunte sobre as vendas')
if pergunta:
    resposta = responder(pergunta, df_filtrado)
    st.session_state.mensagens += [
        {'role': 'user', 'content': pergunta},
        {'role': 'assistant', 'content': resposta},
    ]
    with st.chat_message('user'):
        st.write(pergunta)
    with st.chat_message('assistant'):
        st.write(resposta)