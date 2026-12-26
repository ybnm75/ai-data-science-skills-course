# AI and Data Science Skills Course

Student-facing materials for an applied AI and Data Science course.

Audience: IT and Computer Science students.

## Course Map

### Course 1: How the Web Works and Introduction to Python for Data

Folder:

```text
course_01_web_python_data/
```

Includes:

- PPT slides
- speaker notes

### Course 2: Building Your First Machine Learning Model

Folder:

```text
course_02_first_ml_model/
```

Includes:

- PPT slides
- prework README
- cookbook
- Google Colab notebook
- Telco churn workshop dataset

### Course 3: Large Language Models: Prompting, Costs and Security

Folder:

```text
course_03_llm_prompt_cost_security/
```

Includes:

- PPT slides
- prework README
- after-course cookbook

### Course 4: Embeddings, Search and Retrieval-Augmented Generation

Folder:

```text
course_04_embeddings_rag/
```

Includes:

- PPT slides
- prework README
- after-course cookbook

### Course 5: RAG Chatbot: Build, Deploy, Monitor

Folder:

```text
course_05_rag_chatbot_deploy/
```

Includes:

- short PPT slides
- RAG chatbot project
- FastAPI backend
- frontend UI
- Qdrant vector search
- Groq-compatible LLM call
- LangSmith tracing
- Dockerfile for deployment

## Running Course 5 Locally

Go to:

```powershell
cd course_05_rag_chatbot_deploy\project
```

Create your environment file:

```powershell
copy .env.example .env
```

Fill in your own keys, then install and run:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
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

## Environment Variables for Course 5

Use `.env.example` as the template.

```env
GROQ_API_KEY=
GROQ_MODEL=openai/gpt-oss-20b
LLM_BASE_URL=https://api.groq.com/openai/v1
QDRANT_URL=
QDRANT_API_KEY=
QDRANT_COLLECTION=churn_support_docs
LANGSMITH_API_KEY=
LANGSMITH_TRACING=true
LANGSMITH_PROJECT=churn-support-rag-chatbot
USE_MOCK_LLM=false
```

Never commit your real `.env` file.

## License

For educational use.
