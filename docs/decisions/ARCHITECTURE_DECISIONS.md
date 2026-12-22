# Architecture decision register

| ID     | Decision or direction                                                                                             | State                                                      | Evidence / caveat                                                                                       |
| ------ | ----------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| AD-01  | Flutter is the intended mobile frontend                                                                           | Recorded user choice; implementation absent                | Sprint and project conversations; no Flutter source found                                               |
| AD-01a | Include real-time wearable context and symptom/cycle/habit workflows in the product ambition                      | Recorded user direction; implementation/provider undecided | Planning conversation; no relevant source code found                                                    |
| AD-02  | Python/FastAPI backend                                                                                            | Implemented foundation observed                            | `backend/app/main.py`, API routers                                                                      |
| AD-03  | PostgreSQL + SQLAlchemy + Alembic                                                                                 | Implemented foundation observed                            | Dependency manifest, DB module, models, migrations                                                      |
| AD-04  | Account and general profile are separate                                                                          | Implemented                                                | Separate models and profile endpoints                                                                   |
| AD-05  | Detailed PCOS/medical history excluded from general profile                                                       | Sprint 5 plan boundary                                     | No health-profile model observed                                                                        |
| AD-06  | Separate account/profile/health/conversation/memory/evidence concepts                                             | Research design recommendation                             | No implementation for health profile, conversation, memory, or evidence index                           |
| AD-07  | LLM proposes memories; backend policy controls persistence/retrieval                                              | Research design recommendation                             | Consent and policy details unresolved                                                                   |
| AD-08  | PostgreSQL full-text initially; `pgvector` if needed                                                              | Research recommendation                                    | Not implemented and not final technology commitment                                                     |
| AD-09  | User personally implements; assistant mentors/plans/reviews                                                       | Explicit operating preference                              | Preserve in future work                                                                                 |
| AD-10  | No PCOS prediction module; product is lifestyle information, not diagnosis/prediction or medical-care replacement | Explicit later user decision                               | Earlier planning and README mention an optional diagnosis/risk module; treat that wording as superseded |
| AD-11  | Root README's proposed Firebase Auth / LangChain / ChromaDB / Redis stack                                         | Conflicts with observed backend or is unimplemented        | Current code uses JWT/password hashing and has no RAG/memory dependencies                               |

## ADR: PostgreSQL and pgvector for semantic retrieval

**Decision:** Use PostgreSQL with pgvector as the initial vector storage and search implementation.

**Sprint:** 8

### Context

Athena already stores documents and document chunks in PostgreSQL.

Introducing a separate vector database at this stage would add operational complexity and create another persistence component.

### Decision

Store document chunk embeddings in PostgreSQL using pgvector.

The initial embedding model is:

`sentence-transformers/all-MiniLM-L6-v2`

The model produces 384-dimensional embeddings.

Cosine distance is used to rank retrieved chunks.

### Consequences

Advantages:

- Existing document metadata and vectors remain in the same database.
- No separate vector database deployment is required.
- SQLAlchemy and existing database infrastructure can be reused.
- Existing chunks can be indexed independently of ingestion.

Limitations:

- Model changes require re-indexing.
- Large-scale indexing may require background jobs.
- Retrieval quality needs formal evaluation.
- Exact search performance must be measured before selecting an approximate index.

### Alternatives considered

**ChromaDB:** Not selected for the current implementation because PostgreSQL is already the primary persistence layer.

**Other embedding models:** Deferred until a retrieval evaluation dataset is available.

### Future review conditions

Revisit this decision when:

- The corpus grows substantially.
- Search latency becomes a bottleneck.
- A benchmark shows a meaningful improvement from another model or storage architecture.

See `OPEN_QUESTIONS.md` for decisions requiring confirmation.
