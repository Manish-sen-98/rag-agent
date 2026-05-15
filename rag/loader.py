from langchain_community.document_loaders import PyPDFLoader, TextLoader
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "raw")


def load_documents():
    """
    Loads documents from the data path. Supports PDF and TXT.
    """
    documents = []

    if not os.path.exists(DATA_PATH):
        return documents

    for file in os.listdir(DATA_PATH):
        file_path = os.path.join(DATA_PATH, file)

        if file.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
            docs = loader.load()
            documents.extend(docs)

        elif file.endswith(".txt"):
            loader = TextLoader(file_path)
            docs = loader.load()
            documents.extend(docs)

    return documents
