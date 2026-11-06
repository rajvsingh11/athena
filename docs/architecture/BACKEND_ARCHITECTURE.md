# Backend architecture

**Observed implementation:** Python/FastAPI service, version `0.1.0` in `backend/app/main.py`.

## Request path

```text
HTTP request → API router → Pydantic schema → service → SQLAlchemy session
             ← response schema ← service result ← database
```

The active versioned API router has prefix `/api/v1` and includes health, authentication, and profile routers. `backend/app/main.py` also provides a root health-style response. The users router exists in source but is commented out in the active router.

## Observed components

- `app/api/v1/`: `router.py`, `health.py`, `auth.py`, `profiles.py`, and an inactive `users.py` router.
- `app/api/dependencies.py`: HTTP bearer credential parsing, JWT validation, user lookup.
- `app/schemas/`: Pydantic request and response models.
- `app/services/`: health, auth, user, and profile operations.
- `app/models/`: SQLAlchemy `User` and `Profile` entities.
- `app/db/`: declarative base and PostgreSQL engine/session dependency.
- `app/core/`: settings and password/JWT helpers.
- `migration/`: Alembic configuration and revision scripts.

## Active route families

- `GET /` — root response.
- `GET /api/v1/health` — health response.
- `POST /api/v1/auth/register` — create account; duplicate email maps to conflict.
- `POST /api/v1/auth/login` — verify credentials and return access token.
- `GET /api/v1/auth/me` — return authenticated account.
- `POST /api/v1/profiles/me`, `GET /api/v1/profiles/me`, `PATCH /api/v1/profiles/me` — authenticated current-user profile operations.

The users router contains `POST /users` and `GET /users/{user_id}` handlers but is not included in `api_router` currently.

## Authentication notes

The code uses `pwdlib`'s recommended password hash, PyJWT, and FastAPI `HTTPBearer`. Access tokens contain a string subject and expiration; settings default to a 30-minute lifetime. Profile ownership is derived from the authenticated token's subject. The exact key-management and deployment policy is not established. The repository has development defaults in settings; review `OPEN_QUESTIONS.md` before any deployment.

## Not implemented in the inspected source

Chat routes, RAG orchestration, evidence ingestion, LLM provider integration, Redis, vector search, conversation persistence, and memory lifecycle APIs.
