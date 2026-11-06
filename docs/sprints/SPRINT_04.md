# Sprint 4 — authentication and protected APIs

**Historical focus:** password hashing, JWT access tokens, FastAPI bearer dependencies, and protection of user-owned data. The user marked this sprint complete in the project chat. Health-data storage and the RAG pipeline were outside the sprint scope.

**Observed now:** registration/login/current-user routes, `pwdlib` password hashing, PyJWT token encode/decode, and `get_current_user` dependency are present. The implementation uses a default token lifetime setting of 30 minutes. Settings contain development fallback credentials/secrets; review `OPEN_QUESTIONS.md` before deployment. Presence of code is not a security audit or production-readiness claim.
