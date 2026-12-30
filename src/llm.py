import json
import os
from collections.abc import Callable
import pandas as pd

# Importar as métricas
from metrics import (
    receita_total,
    total_pedidos,
    ticket_medio,
    receita_por_mes,
)

DEFAULT_MODEL = "openrouter/free"
MAX_TOOL_ROUNDS = 3

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "sales_summary",
            "description": "Retorna os principais indicadores consolidados das vendas.",
            "parameters": {"type": "object", "properties": {}},             }
    },
    {
        "type": "function",
        "function": {
            "name": "monthly_revenue",
            "description": "Retorna a receita total de cada mês.",
            "parameters": {"type": "object", "properties": {}},
        }
    }
]

def _json_default(value):
    return str(value)

def execute_tool(name: str, df: pd.DataFrame) -> dict[str, object]:
    tools: dict[str, Callable[[], dict[str, object]]] = {
    "sales_summary": lambda:{
        "total_revenue": float(receita_total(df)),
        "total_orders": int(total_pedidos(df)),
        "average_ticket_value": float(ticket_medio(df)),   
    },
    "monthly_revenue": lambda: {
        "monthly_revenue": receita_por_mes(df).to_dict(orient="records")
    },
}

    tool = tools.get(name)
    return tool() if tool else {"error": f"Ferramenta desconhecida: {name}"}

def run_agent(client, question: str, df: pd.DataFrame) -> str:
    messages = [
        {
            "role":"system",
            "content": (
                "Você é um agente de análise de vendas. Responda em português do Brasil, sem inventar dados, use apenas as ferramentas que estão aqui, única fonte permitida"
            ),
        },
        {"role": "user", "content": question},
    ]

    for _ in range(MAX_TOOL_ROUNDS):
        response = client.chat.completions.create(
            model=os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL),
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )
        message = response.choices[0].message
        tool_calls = message.tool_calls or []

        if not tool_calls:
            return (
                message.content
                if isinstance(message.content, str)
                else "O modelo não retornou uma resposta válida"
            )
        messages.append(message.model_dump(exclude_none=True))

        for tool_call in tool_calls:
            try:
                json.loads(tool_call.function.arguments or "{}")
            except json.JSONDecodeError:
                result = {"error":"Argumentos inválidos para a ferramenta."}
            else:
                result = execute_tool(tool_call.function.name, df)
            messages.append(
                {
                    "role":"tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(
                        result, ensure_ascii=False, default=_json_default
                    )
                }
            )
    return "Não foi possível concluir a análise no número permitido de consultas."

 # Histórico de mensagens no Streamlit
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

for msg in st.session_state.mensagens:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

pergunta = st.chat_input("Pergunte sobre as vendas")
if pergunta:
    resposta = run_agent(client, pergunta, df_filtrado)
    st.session_state.mensagens += [
        {"role": "user", "content": pergunta},
        {"role": "assistant", "content": resposta},
    ]
    with st.chat_message("user"):
        st.write(pergunta)
    with st.chat_message("assistant"):
        st.write(resposta)