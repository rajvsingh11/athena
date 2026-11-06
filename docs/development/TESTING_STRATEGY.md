# Testing strategy

## Existing test suite

The repository includes pytest files for authentication, security helpers, database behavior, health, profiles, and users. `backend/tests/conftest.py` provides shared setup. The suite was not run while preparing this knowledge layer, so no current pass/fail result is claimed.

## Coverage indicated by project history

- Account registration, duplicate-email handling, password hashing and verification.
- Token issuance, expiry/validation, and protected endpoint access.
- Current-user profile creation, retrieval, updates, and cross-user isolation.
- Database persistence and health response behavior.

## Future RAG and memory evaluation

Research Epoch 1/2 recommends evaluating evidence grounding, citation correctness, personal-context relevance, cross-session consistency, privacy controls, and safe referral behavior. This remains a proposed evaluation plan; no evaluation dataset, thresholds, harness, or safety gate was found.

## Unknowns

CI setup, coverage target, integration database isolation, migration test policy, load/performance criteria, safety benchmark, release gate, and test execution commands from the repository root need confirmation. Do not treat tests existing as evidence that production behavior is validated.
