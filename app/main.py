from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Clinical RAG Assistant",
    description="Portfolio-ready RAG API for clinical knowledge retrieval.",
    version="1.0.0",
)

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def root():
    return {"message": "Clinical RAG Assistant API is running", "status": "healthy"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/ask")
def ask_question(request: QuestionRequest):
    return {
        "question": request.question,
        "answer": "RAG pipeline integration will be added here.",
        "sources": []
    }
