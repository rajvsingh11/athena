# Architecture decision register

| ID | Decision or direction | State | Evidence / caveat |
|---|---|---|---|
| AD-01 | Flutter is the intended mobile frontend | Recorded user choice; implementation absent | Sprint and project conversations; no Flutter source found |
| AD-01a | Include real-time wearable context and symptom/cycle/habit workflows in the product ambition | Recorded user direction; implementation/provider undecided | Planning conversation; no relevant source code found |
| AD-02 | Python/FastAPI backend | Implemented foundation observed | `backend/app/main.py`, API routers |
| AD-03 | PostgreSQL + SQLAlchemy + Alembic | Implemented foundation observed | Dependency manifest, DB module, models, migrations |
| AD-04 | Account and general profile are separate | Implemented | Separate models and profile endpoints |
| AD-05 | Detailed PCOS/medical history excluded from general profile | Sprint 5 plan boundary | No health-profile model observed |
| AD-06 | Separate account/profile/health/conversation/memory/evidence concepts | Research design recommendation | No implementation for health profile, conversation, memory, or evidence index |
| AD-07 | LLM proposes memories; backend policy controls persistence/retrieval | Research design recommendation | Consent and policy details unresolved |
| AD-08 | PostgreSQL full-text initially; `pgvector` if needed | Research recommendation | Not implemented and not final technology commitment |
| AD-09 | User personally implements; assistant mentors/plans/reviews | Explicit operating preference | Preserve in future work |
| AD-10 | No PCOS prediction module; product is lifestyle information, not diagnosis/prediction or medical-care replacement | Explicit later user decision | Earlier planning and README mention an optional diagnosis/risk module; treat that wording as superseded |
| AD-11 | Root README's proposed Firebase Auth / LangChain / ChromaDB / Redis stack | Conflicts with observed backend or is unimplemented | Current code uses JWT/password hashing and has no RAG/memory dependencies |

See `OPEN_QUESTIONS.md` for decisions requiring confirmation.
