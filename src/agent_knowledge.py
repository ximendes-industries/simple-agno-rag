from agno.knowledge import Knowledge
from agno.knowledge.embedder.sentence_transformer import SentenceTransformerEmbedder
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.chunking.semantic import SemanticChunking
from agno.vectordb.chroma import ChromaDb

# Criação do banco de dados vetorial usando ChromaDB.
# Esse banco será responsável por armazenar os embeddings
# gerados a partir dos documentos, permitindo buscas semânticas.
vector_db = ChromaDb(
    collection="agno_fit_collection",          # Nome da coleção de vetores
    path="../local_data/chromadb",                 # Caminho onde os dados serão persistidos localmente
    embedder=SentenceTransformerEmbedder(
        id="sentence-transformers/all-MiniLM-L6-v2"
    ),                                          # Modelo de embeddings open-source
    persistent_client=True                      # Indica que o banco será persistente em disco
)

# Criação do objeto Knowledge.
# Ele atua como a camada de conhecimento do agente,
# conectando o banco vetorial aos dados que serão consultados via RAG.
knowledge = Knowledge(
    vector_db=vector_db,
)

# Adiciona o conteúdo de um PDF ao conhecimento do agente.
# O documento será:
# 1. Lido
# 2. Quebrado em pedaços (chunks)
# 3. Convertido em embeddings
# 4. Armazenado no banco vetorial
knowledge.add_content(
    path="../assets/agno_fit_faq.pdf",              # Caminho do PDF a ser indexado
    reader=PDFReader(
        chunck_strategy=SemanticChunking()       # Estratégia de chunking semântico,
                                                  # que tenta dividir o texto respeitando o significado
    ),
    skip_if_exists=True                          # Evita reprocessar o documento caso ele já exista no banco
)

