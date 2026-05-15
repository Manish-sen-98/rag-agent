from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from rag.embedding import embedding_model
import os
from dotenv import load_dotenv

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME", "chatbot_collection")


def create_vectorstore(chunks):
    """
    Creates a Qdrant vector store from text chunks and pushes it to the server.
    """
    print(f"Connecting to Qdrant at {QDRANT_URL}...")
    vectorstore = QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embedding_model,
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY,
        collection_name=QDRANT_COLLECTION_NAME,
        force_recreate=True,
        timeout=60,  # Increase timeout to 60 seconds
    )
    print(f"Vector DB Created and uploaded to Qdrant collection: {QDRANT_COLLECTION_NAME}")
    return vectorstore


def load_vectorstore():
    """
    Loads the Qdrant vector store connection.
    """
    client = QdrantClient(
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY,
        timeout=60,  # Increase timeout
    )
    
    vectorstore = QdrantVectorStore(
        client=client,
        collection_name=QDRANT_COLLECTION_NAME,
        embedding=embedding_model,
    )

    return vectorstore
