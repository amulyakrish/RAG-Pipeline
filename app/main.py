from fastapi import FastAPI
from app.routers import rag
from app.config import settings

app = FastAPI(
    title=settings.app_name,
    description="RAG Pipeline — Document Q&A with FastAPI + Gemini + ChromaDB",
    version="1.0.0",
)

app.include_router(rag.router)

@app.get("/")
def root():
    return {
        "app": settings.app_name,
        "docs": "/docs",
    }