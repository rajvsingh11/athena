# Research Epoch 2 — memory architecture

**State:** Research conversation presented a memory architecture/design specification. The user said it sounded right and asked to proceed to the next epoch. Treat this as acceptance of the design basis for planning, not evidence of implementation or final resolution of every policy detail.

## Core separation

Do not conflate general profile, health profile, conversation history, selected conversational memory, and medical evidence. Each has different storage, update, retrieval, access, and deletion requirements.

## Proposed architecture

- FastAPI service; PostgreSQL as relational store; SQLAlchemy and Alembic for persistence/migrations.
- Separate structured general profile, health-profile, conversation, memory, and consent concepts.
- A separate index/corpus for curated medical knowledge.
- PostgreSQL full-text search initially for memories; consider `pgvector` if semantic retrieval is needed.
- LLM may suggest memory candidates and generate prose; deterministic backend rules govern storage, updates, and retrieval.
- Preserve source/provenance, category, timestamps, validity, consent, update history, and retrieval eligibility (proposed metadata).
- Retrieve medical evidence and personal memories separately. Personal context can tailor presentation but cannot become or change medical evidence.

## Safety and evaluation

Distinguish user-reported information from clinician-verified information. Never infer diagnosis from symptoms. Suggested evaluation includes groundedness, citation correctness, memory relevance, continuity, privacy controls, and referral behavior.

Consent UX, eligible categories, confirmation policy, retention, expiry, correction/deletion, auditability, and retrieval rules remain open. No memory implementation was observed in the repository.
