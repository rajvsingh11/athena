# Coding conventions

The repository does not provide a complete formal style guide. The points below describe observed implementation patterns and project directions, not new mandatory tooling.

## Observed backend patterns

- FastAPI routers grouped under `backend/app/api/v1/`.
- Pydantic request/response schemas separated from SQLAlchemy models.
- Service functions handle database operations; route handlers map common exceptions to HTTP errors.
- SQLAlchemy 2-style typed model declarations (`Mapped`, `mapped_column`).
- Database changes are represented with Alembic revisions.
- Settings are read from environment variables via `python-dotenv`.
- Tests use pytest and FastAPI `TestClient` patterns (see `backend/tests/`).

## Supported design preferences

- Obtain owner identity from the verified bearer token, not a client-supplied ID.
- Keep account data, profile data, health data, conversation, memory, and medical evidence responsibilities distinct.
- Never expose password hashes in API responses.

No formatter, linter, import-order tool, naming standard beyond current code, typing strictness, or CI convention is confirmed. Follow existing code until the user agrees to adopt additional tooling.
