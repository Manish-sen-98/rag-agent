import os
from rag.loader import load_documents
from rag.splitter import split_documents
from rag.vectorstore import create_vectorstore


def main():
    """
    Main ingestion pipeline: Load -> Split -> Store
    """
    # 1. Create data directory if it doesn't exist
    DATA_PATH = "data/raw"
    if not os.path.exists(DATA_PATH):
        os.makedirs(DATA_PATH)
        print(f"Created directory: {DATA_PATH}. Please add some PDFs here.")
        return

    # 2. Check if there are any files to process
    files = [
        f for f in os.listdir(DATA_PATH) if f.endswith(".pdf") or f.endswith(".txt")
    ]
    if not files:
        print(
            f"No PDFs or TXT files found in {DATA_PATH}. Please add some documents and run again."
        )
        return

    print(f"Found {len(files)} documents. Starting ingestion...")

    # 3. Load documents
    print("Loading documents...")
    documents = load_documents()

    # 4. Split documents into chunks
    print("Splitting documents...")
    chunks = split_documents(documents)

    # 5. Create and save vector store
    print(f"Creating vector store for {len(chunks)} chunks...")
    create_vectorstore(chunks)

    print("Ingestion complete!")


if __name__ == "__main__":
    main()
