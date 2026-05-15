from rag.vectorstore import load_vectorstore


def get_retriever():
    """
    Loads the vectorstore and returns it as a retriever.
    """
    vectorstore = load_vectorstore()

    # Configure retriever with top-k search
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    return retriever
