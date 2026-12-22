# Open questions and source conflicts

## Product scope and safety

1. Earlier project description and the current root README mention PCOS diagnosis/risk assessment. The user later explicitly ruled out a prediction module and set a lifestyle-information boundary. This is a documentation conflict, not an unresolved product decision; confirm only if the user later proposes a scope change.
2. PDF 1 is adolescent-focused, but target age eligibility and safeguards are unspecified. Is the product adult-only, intended to include adolescents with safeguards, or undecided?
3. The project is described as lifestyle support for people with PCOS, but the current profile model has a general `gender` field and no eligibility flow. Confirm intended user population and what eligibility language is safe.

## Architecture and source conflicts

4. The README lists Firebase Auth; current code implements local password hashing and JWT bearer tokens. Is Firebase still intended, or should the README be corrected to match code?
5. The README lists LangChain, two candidate embedding models, ChromaDB, and Redis. Are these approved choices, candidates, or stale placeholders? None are integrated in the inspected backend.
6. The README says one-checkpoint PCOS solution and allows an optional diagnosis module; the later explicit user decision rules out a prediction module and the safety boundary excludes diagnosis. The repository wording is stale and should be revised if the user later authorizes repository documentation edits.
7. `database/init.sql`, ORM models, and Alembic revisions represent different schema stages. Which is the supported database bootstrap path? The baseline migration assumes a pre-existing `users` table.
8. `docs/SOURCE_INVENTORY.md` says no backend or tests were present, but the inspected public `main` contains them. Treat that inventory as stale? It was not changed as part of this deliverable.
9. Earlier Sprint 1 notes say APIs were not yet integrated and Flutter was deferred. Current backend source shows integrated API modules, but no Flutter app. When was the backend integration completed, and is there later sprint history?

## Privacy and security

10. Repository settings contain hard-coded development credential defaults, including a database password value. Confirm whether any default is real or has been used; rotate any exposed credential and require secure environment-provided values before deployment. This draft intentionally does not reproduce the value.
11. Decide how required secrets are validated in production and how local `.env` files are excluded and managed. The repository's `.env` file was not inspected for content.
12. Confirm password reset, rate limiting, token revocation/refresh, account deletion, logging redaction, and deployment security requirements.
13. Research Epoch 2 proposes user-approved memories. Does every memory require explicit confirmation, or may some categories be saved under opt-in consent?
14. Decide health-data categories, provenance/verification states, retention, expiry, correction, deletion, consent revocation, and audit history before designing health or memory persistence.

## Research and evaluation

15. `Dev 2.1.txt` and `Research.txt` were referenced in the knowledge-layer request but were not found among the accessible project files. Provide them if they are authoritative.
16. The PDF corpus and literature survey are research references, not a governed production evidence set. Which clinical guidelines and sources are approved, who reviews updates, and how will versions and citations be maintained?
17. Confirm LLM provider/model, embedding model, retrieval store, orchestration framework, hosting, and environment strategy.
18. The user wants real-time wearable integration, but provider/platform (including any Android-first Health Connect path), metrics, permission/consent model, sync cadence, and failure behavior are not settled.
19. Define test database isolation, CI, safety evaluation data, acceptance thresholds, and release gates.

## Repository/documentation

20. Root README quick-start commands and migration paths need reconciliation against the actual backend layout (`backend/migration/`, active routers, settings). Should repository documentation be updated in a later, explicitly authorized task?
21. Confirm whether candidate profile fields (date of birth and gender included) are necessary and how data minimisation and user deletion will work.

### Sprint 8 — Retrieval and corpus governance

22. Is `sentence-transformers/all-MiniLM-L6-v2` sufficiently effective for PCOS medical-document retrieval, or should it be compared against medical-domain embedding models?

23. What labeled query-document dataset will be used to evaluate retrieval quality?

24. What are the acceptance targets for Recall@K, Precision@K, MRR and nDCG?

25. Who will review and approve documents before they enter the production medical corpus?

26. Which source metadata fields are mandatory for a document to become eligible for retrieval?

27. How will superseded guidelines, publication corrections and conflicting evidence be handled?

28. Should semantic retrieval eventually be combined with PostgreSQL full-text search?

29. What corpus size and query-latency measurements will justify introducing HNSW or IVFFlat?

30. Should indexing remain a synchronous endpoint for the prototype, or move to background jobs with resumable batches?

31. How will the API ensure that only approved documents are included in production retrieval?
