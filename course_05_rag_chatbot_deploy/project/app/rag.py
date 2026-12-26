from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Iterable

from fastembed import TextEmbedding
from langsmith import traceable
from qdrant_client import QdrantClient
from qdrant_client.http import models as qmodels

from app.config import get_settings


DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def chunk_text(text: str, source: str, max_chars: int = 750) -> list[dict]:
    chunks: list[dict] = []
    section = "general"
    buffer = ""

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#"):
            if buffer.strip():
                chunks.append({"text": buffer.strip(), "source": source, "section": section})
                buffer = ""
            section = line.lstrip("#").strip() or "general"
            continue
        if len(buffer) + len(line) > max_chars and buffer:
            chunks.append({"text": buffer.strip(), "source": source, "section": section})
            buffer = ""
        buffer += line + " "

    if buffer.strip():
        chunks.append({"text": buffer.strip(), "source": source, "section": section})
    return chunks


def load_documents() -> list[dict]:
    chunks: list[dict] = []
    for path in sorted(DATA_DIR.glob("*.md")):
        chunks.extend(chunk_text(path.read_text(encoding="utf-8"), path.name))
    return chunks


class RAGStore:
    def __init__(self) -> None:
        self.settings = get_settings()
        if not self.settings.qdrant_url:
            raise RuntimeError("QDRANT_URL is missing. Add it to .env or Render environment variables.")
        self.client = QdrantClient(url=self.settings.qdrant_url, api_key=self.settings.qdrant_api_key or None)
        self.embedder = TextEmbedding(model_name=self.settings.embedding_model)
        self.vector_size = len(next(self.embedder.embed(["dimension check"])))

    def embed(self, texts: Iterable[str]) -> list[list[float]]:
        return [vector.tolist() for vector in self.embedder.embed(list(texts))]

    def ensure_collection(self) -> None:
        existing = [collection.name for collection in self.client.get_collections().collections]
        if self.settings.qdrant_collection in existing:
            return
        self.client.create_collection(
            collection_name=self.settings.qdrant_collection,
            vectors_config=qmodels.VectorParams(size=self.vector_size, distance=qmodels.Distance.COSINE),
        )

    def reset_collection(self) -> None:
        existing = [collection.name for collection in self.client.get_collections().collections]
        if self.settings.qdrant_collection in existing:
            self.client.delete_collection(collection_name=self.settings.qdrant_collection)
        self.client.create_collection(
            collection_name=self.settings.qdrant_collection,
            vectors_config=qmodels.VectorParams(size=self.vector_size, distance=qmodels.Distance.COSINE),
        )

    def point_id(self, chunk: dict) -> int:
        key = f"{chunk['source']}|{chunk['section']}|{chunk['text']}"
        return int(hashlib.sha256(key.encode("utf-8")).hexdigest()[:15], 16)

    @traceable(name="index_support_documents")
    def index_documents(self) -> int:
        self.reset_collection()
        chunks = load_documents()
        vectors = self.embed(chunk["text"] for chunk in chunks)
        points = [
            qmodels.PointStruct(
                id=self.point_id(chunk),
                vector=vector,
                payload=chunk,
            )
            for chunk, vector in zip(chunks, vectors)
        ]
        self.client.upsert(collection_name=self.settings.qdrant_collection, points=points)
        return len(points)

    @traceable(name="retrieve_support_chunks")
    def search(self, question: str) -> list[dict]:
        self.ensure_collection()
        query_vector = self.embed([question])[0]

        try:
            result = self.client.query_points(
                collection_name=self.settings.qdrant_collection,
                query=query_vector,
                limit=self.settings.top_k,
            ).points
        except AttributeError:
            result = self.client.search(
                collection_name=self.settings.qdrant_collection,
                query_vector=query_vector,
                limit=self.settings.top_k,
            )

        chunks: list[dict] = []
        for point in result:
            payload = point.payload or {}
            chunks.append(
                {
                    "source": payload.get("source", "unknown"),
                    "section": payload.get("section", "unknown"),
                    "text": payload.get("text", ""),
                    "score": float(point.score or 0),
                }
            )
        return chunks


if __name__ == "__main__":
    store = RAGStore()
    count = store.index_documents()
    print(f"Indexed {count} chunks")
    for item in store.search("What can we offer a high-risk customer with 18 months tenure?"):
        print(item["source"], item["section"], round(item["score"], 3))
