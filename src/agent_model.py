import os
from dotenv import load_dotenv
from agno.models.groq import Groq


# Carrega as variáveis de ambiente definidas no arquivo .env
# Isso permite acessar a chave da API da Groq de forma segura,
# sem deixá-la exposta diretamente no código.
load_dotenv()

# Cria a instância do modelo de linguagem utilizando o provedor Groq.
# Embora o modelo LLaMA seja desenvolvido pela Meta,
# ele é acessado por meio da Groq, que hospeda e disponibiliza o modelo via API.
model = Groq(
    id="llama-3.3-70b-versatile",      # Identificador do modelo LLaMA a ser utilizado
    api_key=os.getenv("GROQ_API_KEY"), # Chave de API carregada do ambiente
)
