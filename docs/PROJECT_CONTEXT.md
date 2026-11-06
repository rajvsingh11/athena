# Project context

## Purpose

Project Athena is described in project materials as a memory-aware, retrieval-augmented conversational system for personalized PCOS lifestyle information. Its intended value is to combine curated health evidence with relevant user-approved context so information can be more practical and continuous across interactions.

## Product boundary

Athena is lifestyle-information support. It is not a PCOS prediction or diagnosis model, does not calculate diagnostic risk, and is not a substitute for qualified medical care. Reported symptoms must not be converted into a diagnosis. The system should direct diagnosis, treatment, urgent symptoms, and other clinical decisions to qualified clinicians.

The user explicitly ruled out a prediction module and reiterated that Athena is not intended to diagnose or predict PCOS. Earlier planning material and the current README still mention an optional diagnosis/risk module; those passages conflict with the later user decision and should be treated as stale unless the user changes scope.

## Intended interaction

The intended product is a Flutter mobile client communicating with a Python/FastAPI backend, with a memory-aware RAG lifestyle assistant, symptom/cycle/habit workflows, and wearable-derived context. The user expressed a startup-scale product ambition and specifically asked for real-time wearable integration. Wearable provider, platform coverage, permitted metrics, consent, and refresh model remain unspecified. No Flutter application code or end-to-end client integration was found in the inspected repository snapshot.

## Working relationship

The user wants to learn while building and personally implement changes. ChatGPT should mentor, plan, explain, and review. The user keeps learning notes in a notebook and maintains any journal independently; these are not sprint deliverables.

## Evidence notes

The current public repository contains backend source, migrations, tests, database SQL, and documentation. The separate ChatGPT project source folder contains PDFs 1–16, extracted text, and a literature survey. Neither source set proves deployment or production readiness. See `PROJECT_STATUS.md` and `SOURCE_INVENTORY.md`.
