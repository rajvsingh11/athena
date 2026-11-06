# System architecture

## Current implemented slice

```text
HTTP client (no Flutter client verified)
              │
              ▼
FastAPI application
  health · auth · profiles
              │
              ▼
SQLAlchemy session / PostgreSQL driver
              │
              ▼
PostgreSQL (configured as the relational store)
```

The backend is implemented as a modular Python application. `backend/app/main.py` creates the FastAPI app and includes the versioned API router. The active router includes health, authentication, and profile routers under `/api/v1`.

## Intended product architecture

Project materials propose a Flutter client, a FastAPI service, user-controlled personal context, a separate PCOS evidence corpus, retrieval, and language-model response generation. The user's broader product direction also includes symptom, cycle, and habit workflows plus real-time wearable integration. Research Epoch 2 recommends keeping account/profile data, health data, conversation history, selected memories, and medical evidence distinct. These are target design elements; the repository does not currently implement a Flutter client, symptom/cycle/habit tracking, wearable integration, RAG, an LLM, embeddings, vector retrieval, Redis, chat history, or memory operations.

## Evidence and personal context

The proposed answer flow has two logically separate retrieval inputs: curated medical evidence and eligible user-approved context. User context may tailor relevance and presentation but must not be represented as medical evidence. A deterministic backend policy should govern what an LLM can store or retrieve. The detailed policy, source governance, and evaluation criteria remain open.

## Technology status

Flutter, FastAPI, PostgreSQL, SQLAlchemy, and Alembic appear in project direction and repository artifacts. The root README additionally lists LangChain, two candidate embedding models, ChromaDB, Redis, and Firebase Auth. Those are not verified as installed or integrated. The current backend instead implements password hashing and signed JWT bearer tokens. See `ARCHITECTURE_DECISIONS.md` and `OPEN_QUESTIONS.md`.
