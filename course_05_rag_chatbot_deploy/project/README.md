# RAG Chatbot: Build, Deploy, Monitor

This project is the working safety copy for the live course.

## Stack

- FastAPI for the API
- Qdrant Cloud for vector search
- GroqCloud OpenAI-compatible API for answer generation
- LangSmith for tracing and test-set monitoring
- Docker for packaging
- Render for deployment

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Fill `.env` with your real keys.

## Run locally

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/
```

API docs:

```text
http://localhost:8000/docs
```

First call:

```text
POST /index
```

Then call:

```text
POST /chat
```

Example body:

```json
{
  "question": "What can we offer a high-risk customer with 18 months tenure?"
}
```

## Docker

```bash
docker build -t churn-rag-chatbot .
docker run --env-file .env -p 8000:8000 churn-rag-chatbot
```

## Render deployment

Create a Render Web Service from this folder/repository.

Use Docker environment.

Add environment variables:

- `GROQ_API_KEY`
- `GROQ_MODEL`
- `LLM_BASE_URL`
- `QDRANT_URL`
- `QDRANT_API_KEY`
- `QDRANT_COLLECTION`
- `LANGSMITH_API_KEY`
- `LANGSMITH_TRACING`
- `LANGSMITH_PROJECT`
