from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agent_knowledge import knowledge
from agent_model import model

# Cria o banco de dados local que armazenará o histórico do agente.
# Esse banco permite que o agente tenha memória entre execuções.
db = SqliteDb(db_file="../local_data/agent.db")

# Cria a instância do agente.
agent = Agent(
    name="agno-bot",                             # Nome do agente
    model=model,                                 # Modelo de linguagem (LLM)
    instructions=open(
        "../assets/agno_bot_prompt.md"
    ).read(),                                    # Prompt base que define o comportamento do agente
    add_history_to_context=True,                 # Inclui histórico de conversas no contexto
    num_history_runs=10,                         # Quantidade de interações passadas consideradas
    db=db,                                       # Banco de dados para persistência do histórico
    search_knowledge=True,                       # Ativa busca semântica no conhecimento (RAG)
    knowledge=knowledge,                         # Fonte de conhecimento do agente
    add_knowledge_to_context=True                # Injeta o conteúdo recuperado no contexto do LLM
)

# Executa uma consulta ao agente.
# O agente irá:
# 1. Buscar informações relevantes no banco vetorial
# 2. Inserir os trechos encontrados no contexto
# 3. Gerar a resposta usando o LLM
response = agent.run("quais os planos da academia?", session_id="usuario-001")

# Exibe apenas o conteúdo textual da resposta do agente.
print(response.content)
