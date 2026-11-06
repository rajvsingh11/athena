# Project Athena knowledge layer

**Review draft — 6 November 2026**

This package consolidates project conversations, the Athena repository at `rajvsingh11/athena` (`main`), its current backend files, and the 16 numbered research PDFs in the ChatGPT Project Athena source folder. It is a separate deliverable. No files in the Athena checkout were changed.

## File inventory

- `AGENTS.md` — proposed repository guidance; review before installing.
- `PROJECT_CONTEXT.md`, `PROJECT_STATUS.md` — product scope and evidence-based state.
- `SYSTEM_ARCHITECTURE.md`, `BACKEND_ARCHITECTURE.md`, `DATABASE_DESIGN.md`, `MEMORY_ARCHITECTURE.md` — observed backend and clearly labelled target design.
- `DEVELOPMENT_GUIDELINES.md`, `CODING_CONVENTIONS.md`, `TESTING_STRATEGY.md` — working preferences, observed conventions, and test evidence.
- `ARCHITECTURE_DECISIONS.md`, `OPEN_QUESTIONS.md` — decisions, contradictions, and unresolved choices.
- `SOURCE_INVENTORY.md` — inspected sources and limits.
- `SPRINT_00.md` through `SPRINT_05.md` — historical sprint record with implementation status checked against the repository.
- `RESEARCH_EPOCH_01.md`, `RESEARCH_EPOCH_02.md` — research synthesis and memory architecture proposal.

## Evidence labels

- **Observed in repository**: present in the inspected public `main` snapshot.
- **Recorded in conversation**: stated or reported in a project chat; not necessarily a final decision or code proof.
- **Proposed**: target design, not currently implemented.
- **Needs confirmation**: sources conflict or leave a product decision open.

Repository documentation has internal inconsistencies. In particular, the README describes several planned components and authentication differently from the code, while the checked-in `docs/SOURCE_INVENTORY.md` incorrectly says the inspected mirror contains no backend. See `OPEN_QUESTIONS.md`; this package preserves the conflict instead of treating either document as silently authoritative.
