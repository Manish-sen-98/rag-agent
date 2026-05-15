from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn
import os
from contextlib import asynccontextmanager

# Import the RAG chain
from rag.chain import create_chain

# Global chain variable
qa_chain = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for FastAPI.
    Initializes the QA chain on startup.
    """
    global qa_chain
    try:
        qa_chain = create_chain()
        print("QA Chain initialized successfully.")
    except Exception as e:
        print(f"Error initializing QA Chain: {e}")
        print("Make sure you have run 'python ingest.py' first.")
    yield

# Initialize FastAPI app with lifespan
app = FastAPI(title="LangChain RAG Chatbot API", lifespan=lifespan)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class ChatRequest(BaseModel):
    message: str

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/chat")
async def chat(request: ChatRequest):
    global qa_chain
    if qa_chain is None:
        raise HTTPException(
            status_code=500,
            detail="QA Chain not initialized. Please check if vector store exists.",
        )

    try:
        response = qa_chain.invoke({"query": request.message})
        return {"response": response["result"], "status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Serve static files
if os.path.exists("static"):
    app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port)
