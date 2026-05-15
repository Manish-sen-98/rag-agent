# LangChain RAG Chatbot

A full-stack RAG (Retrieval-Augmented Generation) chatbot built with LangChain, FastAPI, and FAISS.

## Features

- **RAG Pipeline**: Uses LangChain to retrieve context from documents and generate answers.
- **FastAPI Backend**: High-performance API for chat and health checks.
- **Static Frontend**: A simple web interface to interact with the chatbot.
- **Docker Support**: Ready for containerized deployment.

## Prerequisites

- Python 3.10+
- Groq API Key (Sign up at [Groq Console](https://console.groq.com/))

## Installation

1.  Clone the repository.
2.  Create a virtual environment:
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Set up your environment variables:
    - Copy `.env.example` to `.env`.
    - Add your `GROQ_API_KEY`.

## Usage

### 1. Ingest Data
Place your documents in the `data/` directory and run the ingestion script:
```bash
python ingest.py
```

### 2. Run the App
Start the FastAPI server:
```bash
uvicorn app.main:app --reload
```
The frontend will be available at `http://localhost:8000`.

## Deployment

### Docker
To build and run the container:
```bash
docker build -t rag-chatbot .
docker run -p 8000:8000 --env-file .env rag-chatbot
```

## Linting and Formatting
This project uses `ruff` for linting and formatting.
- Check for linting errors: `ruff check .`
- Format code: `ruff format .`
