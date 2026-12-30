# DataPilot - Oton (`santanderdio08`)

Melhoria escolhida: README do Projeto final.

Dashboard interativo, atividade final do Bootcamp Dados com Python & IA, "SantanderDIO 08" por ser o oitavo módulo e último do bootcamp, um assistente de IA integrado via OpenRouter, construído com **Python**, **Streamlit**, **Pandas** e **Plotly**.

## Funcionalidades

- **Processamento de dados, localizados em (`src/preprocess.py`)**:
  - Recebe os dados da base de vendas (`data.csv`), padronizando os nomes de colunas, convertendo as datas (`data`), extraindo o mês (`mes`), normalizando o campo `status`, e, por fim, remove duplicatas e calcula `receita` (`quantidade * preco_unitario`).
  - Exporta a nova base tratada para `data_processed/sales_clean.csv` (separador `;` e decimal `,`).
- **Métricas de negócio (`src/metrics.py`)**:
  - `pedidos_concluidos`: filtra pedidos com `status == "concluido"`.
  - `receita_total`: soma da receita dos pedidos concluídos.
  - `total_pedidos`: contagem de pedidos únicos concluídos (`pedido_id`).
  - `produtos_vendidos`: soma de `quantidade` nos pedidos concluídos.
  - `clientes_unicos`: contagem de `cliente_id` únicos nos pedidos concluídos.
  - `ticket_medio`: receita total dividida pelo total de pedidos (com proteção para divisão por zero).
  - `taxa_cancelamento`: percentual de pedidos únicos com `status == "cancelado"`.
  - `receita_por_mes`: receita agrupada por `mes` para alimentação de gráficos.
- **Dashboard e Chat com IA (`src/app.py`)**:
  - Filtro lateral por `categoria`.
  - Cartões de KPIs: **Receita total**, **Pedidos** e **Ticket médio**.
  - Gráfico de linha interativo com a **Receita por mês** (Plotly).
  - Chat para perguntas sobre as vendas filtradas utilizando a API da **OpenRouter**.
- **Agente com Tool Calling (`src/llm.py`)**:
  - Implementa `run_agent` com uso de ferramentas (`sales_summary` e `monthly_revenue`) para responder perguntas com base exclusivamente nas métricas calculadas.

## Estrutura do Projeto

```text
santanderdio08/
├── data/
│   └── data.csv                  
├── data_processed/
│   └── sales_clean.csv           
├── src/
│   ├── app.py                    
│   ├── llm.py                    
│   ├── metrics.py                
│   ├── preprocess.py             
│   └── tests.py                  
├── .env.example                  
├── .python-version               
├── main.py                       
├── pyproject.toml                
└── uv.lock                       
```

## Requisitos para rodar o sistema:

- **Python**  Versão maior ou igual a ` 3.14`
- **uv** (Recomendado para gerenciar o ambiente) ou `pip`
- Chave de API da [OpenRouter](https://openrouter.ai/)

Principais bibliotecas utilizadas no código:
- `streamlit`
- `pandas`
- `plotly`
- `python-dotenv`
- `openai`

## Configuração

1. Crie seu próprio arquivo `.env` na pasta base do projeto, com base no `.env.example`:

```env
OPENROUTER_API_KEY=sk-or-v1-...
OPENROUTER_MODEL=openrouter/free
```

2. Dependências necessárias para instalar:

```bash
pip install streamlit pandas plotly python-dotenv openai
```

## Como Executar

1. **(Opcional) Gerar novamente os dados tratados**:
   ```bash
   python src/preprocess.py
   ```

2. **Iniciar o dashboard Streamlit**:
   ```bash
   streamlit run src/app.py
   ```

3. **(Opcional) Executar o teste manual de métricas**:
   ```bash
   python src/tests.py
   ```

## Imagens da Aplicação

<img width="1917" height="966" alt="Captura de tela 2026-12-30 004551" src="https://github.com/user-attachments/assets/03f2f807-d11b-4566-8990-5dfa26e3a061" />

<img width="580" height="846" alt="Captura de tela 2026-12-30 161811" src="https://github.com/user-attachments/assets/bcd08de4-2f11-43ef-874b-cdd25ed2afc8" />

