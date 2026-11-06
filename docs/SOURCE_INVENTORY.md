# Source inventory

## Repository inspected

- Public GitHub repository: [`rajvsingh11/athena`](https://github.com/rajvsingh11/athena), default branch `main`.
- Attached local Athena checkout was inspected read-only. Its key README, backend entry point, and settings matched public `main` at inspection time. The checkout did not report itself as a Git work tree through the shell, so no local commit or working-tree claim is made.
- Current tree contains `backend/app/`, `backend/tests/`, `backend/migration/`, `backend/alembic.ini`, `backend/requirements.txt`, `database/init.sql`, root and backend READMEs, and `docs/` files.
- No Flutter/Dart source, RAG ingestion code, LLM integration, vector index, Redis client, conversation model, or memory API appeared in the inspected file listing.

## Project sources inspected

- ChatGPT project: Project Athena (`g-p-6a1841432fd88191800523ced6ba4a8c`).
- Sixteen uploaded PDFs, numbered `sources/1.pdf` through `sources/16.pdf`, with extracted text under `.work/text/1.txt` through `.work/text/16.txt`.
- `literature_survey.tex` and `literature_survey_references.bib`.
- Project chats: `1. Idea+Refine+Docs`, `2. Planning+Architecture`, `3. Docs+Synopsis`, `4. Workflow & Understanding`, `Dev 1.0`, `Dev 1.1`, `Dev 2.0`, `Research`, `Notes`, and `Local Development Ecosystem`.
- Sprint records in the repository docs (`SPRINT_00.md`–`SPRINT_05.md`) and relevant conversation history were considered; summaries distinguish historical chat reports from current code evidence.

## PDF topic index

1. Rumaiza et al., adolescent lifestyle modification (PDF extraction includes additional conference material).
2. Barrera et al. (2023), systematic review of AI/ML in PCOS diagnosis/classification.
3. Hou et al. (2026), AutoPCOS multimodal risk stratification and diagnostic support.
4. Agrawal et al. (2022), AI in PCOS detection.
5. Shahmoradi et al. (2024), systematic review of nutritional management recommender systems.
6. Ghaderzadeh et al. (2025), systematic review of diagnostic and predictive AI.
7. Khanwalkar et al. (2024), AI-driven detection and personalized health suggestions.
8. Venkatesh et al. (2025), PCOS-GPT RAG system for ultrasound-based diagnosis.
9. Govindharajan et al. (2026), review of ML/DL PCOS prediction.
10. Verma et al. (2024), review of AI in PCOS diagnosis.
11. Patel (2018), PCOS as an inflammatory, systemic, lifestyle endocrinopathy.
12. Hoeger et al. (2021), PCOS consequences, challenges, and treatment review.
13. Rosenfield & Ehrmann (2016), PCOS pathogenesis review.
14. Khan et al. (2019), genetic basis of PCOS review.
15. De Leo et al. (2016), genetic, hormonal, and metabolic aspects review.
16. Yang & Chen (2024), hormonal changes in PCOS review.

The project-authored survey synthesizes these sources; verify original papers before making academic claims. It is not itself proof of a systematic review or clinical consensus.

## Unavailable / limits

- `Dev 2.1.txt` and `Research.txt` were not found in the accessible project files.
- Older checked-in `docs/SOURCE_INVENTORY.md` describes a literature-only mirror without application code. That statement conflicts with the current public repository tree and appears stale or scoped to a different mirror. The conflict is retained in `OPEN_QUESTIONS.md`.
- Exact live database contents, deployment configuration, current test results, and uncommitted local changes were not inspected.
