# pyrefly: ignore [missing-import]
from langchain_classic.chains import (
    RetrievalQA,
)  # Updated for LangChain 1.x compatibility
from app.llm.groq_llm import llm
from rag.retriever import get_retriever
from rag.prompt import CUSTOM_PROMPT


def create_chain():
    """
    Creates a RetrievalQA chain using the Groq LLM and FAISS retriever.
    """
    # Initialize the retriever
    retriever = get_retriever()

    # Create the QA chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": CUSTOM_PROMPT},
    )

    return qa_chain
