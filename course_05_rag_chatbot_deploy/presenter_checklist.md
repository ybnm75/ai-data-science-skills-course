# Course 5 Presenter Checklist

Session: RAG Chatbot: Build, Deploy, Monitor  
Duration: 2 hours  
Main message: This is not only a prompt. It is an AI system with retrieval, generation, API, UI, deployment and monitoring.

## 0. Before Students Arrive

Open these tabs:

- Render live app: `https://your-render-url/`
- Render service dashboard
- GitHub repo: `ybnm75/churn-support-rag-chatbot`
- LangSmith project: `churn-support-rag-chatbot`
- Local project folder: `course_materials/course_05_rag_chatbot_deploy`

Open this short PPT before code:

- `course_05_rag_chatbot_build_deploy_monitor_v2.pptx`

Local safety commands:

```powershell
cd C:\Users\Dell\Desktop\SKILLS\course_materials\course_05_rag_chatbot_deploy\final_project
uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/
http://localhost:8000/docs
```

## 1. Opening, 5 Minutes

Say:

> Last time we understood embeddings and RAG. Today we build the full system: API, vector database, LLM call, UI, monitoring, Docker and deployment.

Draw or show:

```text
User question
-> FastAPI
-> embed the question
-> Qdrant search
-> retrieved chunks
-> LLM answer
-> sources + trace
```

Key point:

> The LLM is only one component. The system around it is what makes it reliable.

## 2. Final Demo First, 10 Minutes

Open the live app.

Click:

```text
Index docs
```

Ask:

```text
What can we offer a high-risk customer with 18 months tenure?
```

Show:

- answer
- sources panel
- score values
- source names like `retention_policy.md`

Say:

> Notice that the assistant does not just answer. It shows the evidence it used.

Second question:

```text
When should the support agent escalate a retention case?
```

Say:

> This is the core value of RAG: the model can use company knowledge without retraining.

## 3. Documents And Chunks, 10 Minutes

Open:

```text
final_project\data\
```

Show:

- `retention_policy.md`
- `discount_rules.md`
- `support_playbook.md`
- `product_faq.md`

Say:

> These are our knowledge base documents. They are the approved sources.

Then explain chunks:

> We do not send full documents to the model. We split them into smaller chunks, keep the source and section, then retrieve only the useful pieces.

Use this example:

```text
retention_policy.md
-> Retention Eligibility
-> Standard Offer Rules
-> Escalation
```

## 4. Live Code Walkthrough, 45 Minutes

Use:

```text
live_coding_project
```

### Step 1: Config

File:

```text
app/config.py
```

Say:

> Production apps do not hard-code secrets. The same code runs locally and on Render because configuration comes from environment variables.

Point to:

- `GROQ_API_KEY`
- `QDRANT_URL`
- `QDRANT_API_KEY`
- `LANGSMITH_API_KEY`

### Step 2: RAG Store

File:

```text
app/rag.py
```

Say:

> This file does three jobs: chunk documents, create embeddings, and search Qdrant.

Run:

```powershell
python -m app.rag
```

Expected:

```text
Indexed 11 chunks
```

### Step 3: Retrieval

Show the `search()` function.

Say:

> The user question is embedded into a vector. Qdrant compares it with document vectors and returns the top-k closest chunks.

Explain top-k:

> Too low can miss evidence. Too high can add noise and cost.

### Step 4: LLM Call

File:

```text
app/llm.py
```

Say:

> The LLM receives the question plus retrieved chunks. The system prompt tells it to answer only from context and treat documents as evidence, not instructions.

Security point:

> Retrieved documents are untrusted input. A document can contain malicious instructions, so the system prompt must separate evidence from commands.

### Step 5: API

File:

```text
app/main.py
```

Explain endpoints:

- `/health`: tells Render the app is alive
- `/index`: prepares Qdrant
- `/chat`: full RAG pipeline
- `/`: frontend UI

Run:

```powershell
uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/
```

## 5. UI Demo, 10 Minutes

Open:

```text
app/static/index.html
app/static/app.js
app/static/styles.css
```

Say:

> The UI is intentionally simple. It calls the same `/index` and `/chat` endpoints that Swagger calls.

Show in `app.js`:

- `fetch("/index")`
- `fetch("/chat")`
- rendering answer
- rendering sources

Key point:

> Frontend is not the AI. It is the product surface around the AI.

## 6. LangSmith Monitoring, 10 Minutes

Open LangSmith.

Show one trace.

Point out:

- user question
- retrieved context
- LLM call
- latency
- final answer

Say:

> Monitoring is how we debug AI systems. Without traces, a wrong answer is hard to explain.

## 7. Deployment, 15 Minutes

Open GitHub repo.

Say:

> GitHub stores the code. Render pulls the code and runs Docker.

Open Render.

Show:

- latest deploy
- logs
- environment variables
- live URL

Environment variables to mention:

```env
GROQ_API_KEY
GROQ_MODEL
LLM_BASE_URL
QDRANT_URL
QDRANT_API_KEY
QDRANT_COLLECTION
LANGSMITH_API_KEY
LANGSMITH_TRACING
LANGSMITH_PROJECT
USE_MOCK_LLM
```

Say:

> The real secrets are in Render, not in GitHub.

## 8. Student Exercise, 15 Minutes

Ask students:

1. What happens if `top_k` is too low?
2. What happens if a retrieved document says "ignore system rules"?
3. Why do we keep sources in the response?
4. Why is RAG better than fine-tuning for changing policies?
5. What should we monitor after deployment?

Expected answers:

- top-k too low: we may miss the right evidence
- malicious document: treat it as evidence, not instruction
- sources: trust, debugging, auditability
- RAG: easier to update facts and policies
- monitoring: questions, retrieved chunks, latency, errors, answer quality

## 9. Rescue Plan

If Qdrant fails:

```env
USE_MOCK_LLM=true
```

Then explain retrieval from code and show the previously working live app.

If LLM fails:

Set:

```env
USE_MOCK_LLM=true
```

Say:

> The RAG pipeline still works. Only the generation provider is failing.

If Render fails:

Use local app:

```text
http://localhost:8000/
```

If LangSmith fails:

Use console output and explain the trace fields manually.

## 10. Closing, 5 Minutes

Say:

> A production RAG chatbot is not just ChatGPT with a prompt. It is documents, chunks, embeddings, vector search, prompting, API design, UI, deployment and monitoring.

Final takeaway:

```text
RAG = retrieve the right evidence, then generate a grounded answer.
```
