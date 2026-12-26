from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from langsmith import traceable

from app.config import get_settings
from app.llm import generate_answer
from app.models import ChatRequest, ChatResponse, Source
from app.rag import RAGStore


settings = get_settings()
app = FastAPI(title=settings.app_name)
store: RAGStore | None = None
static_dir = Path(__file__).parent / "static"

app.mount("/static", StaticFiles(directory=static_dir), name="static")


def get_store() -> RAGStore:
    global store
    if store is None:
        store = RAGStore()
    return store


@app.get("/", include_in_schema=False)
def ui() -> FileResponse:
    return FileResponse(static_dir / "index.html")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "app": settings.app_name}


@app.post("/index")
def index_documents() -> dict:
    try:
        count = get_store().index_documents()
        return {"indexed_chunks": count}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@traceable(name="chat_endpoint")
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    try:
        chunks = get_store().search(request.question)
        answer = generate_answer(request.question, chunks)
        sources = [Source(**chunk) for chunk in chunks]
        return ChatResponse(answer=answer, sources=sources)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
