# Memory architecture

**Status: proposed in Research Epoch 2; no memory implementation found in the repository.**

## Keep data classes distinct

1. **Account:** identity and authentication data.
2. **General profile:** user-confirmed preferences and goals.
3. **Health profile:** any health-specific information, with source and verification status if included.
4. **Conversation history:** messages, subject to retention and deletion rules.
5. **Conversational memory:** selected historical facts eligible for later personalization.
6. **Medical evidence:** curated documents and their provenance; separate from personal data.

## Research Epoch 2 proposal

- Use an LLM to suggest candidate memories, while deterministic backend rules decide what may be stored, updated, and retrieved.
- Preserve provenance, category, timestamps, validity, consent, update history, and retrieval eligibility.
- Retrieve evidence and personal context separately. Context may tailor a response but must not replace or alter the evidence.
- Start with PostgreSQL full-text search; consider `pgvector` if semantic memory retrieval is needed.
- Do not infer a diagnosis from symptoms. A user report and clinician-verified information are different data states.

These are architectural recommendations accepted as the basis for planning in the Research conversation; they do not settle consent UX, permitted categories, retention, deletion, confirmation policy, or whether health facts may be saved. See `OPEN_QUESTIONS.md`.
