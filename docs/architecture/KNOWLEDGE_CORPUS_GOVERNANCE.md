# Knowledge Corpus Governance

**Status:** Proposed governance policy. Source approval workflow is not yet implemented.

## 1. Purpose

Define how medical documents enter, remain in, and are removed from Athena's curated PCOS lifestyle knowledge corpus.

The purpose is to prevent arbitrary uploaded documents from being treated as authoritative medical evidence.

## 2. Knowledge corpus principles

1. Only reviewed sources should be eligible for production retrieval.
2. Every document should retain its original identity and provenance.
3. Publication dates and guideline versions must be recorded where available.
4. Updated guidelines must be distinguishable from superseded versions.
5. Personal user information must never be stored as medical evidence.
6. Similarity scores must never be interpreted as evidence quality.
7. Source content must not be silently rewritten during ingestion.

## 3. Source categories

Potential source categories:

| Category                    | Examples                                           | Review requirement  |
| --------------------------- | -------------------------------------------------- | ------------------- |
| Clinical guidelines         | International or national clinical guidelines      | Formal review       |
| Systematic reviews          | Peer-reviewed systematic reviews and meta-analyses | Formal review       |
| Research papers             | Relevant peer-reviewed original studies            | Formal review       |
| Government health resources | Official public health resources                   | Source verification |
| Educational resources       | Reputable medical institutions                     | Source verification |

The category alone does not establish authority or approval.

## 4. Required document metadata

The current Document model contains basic fields such as title, original filename, file type, hash, source, description, status and page count.

The following fields are recommended for future governance:

| Field                  | Purpose                                 |
| ---------------------- | --------------------------------------- |
| publisher              | Publishing organization                 |
| authors                | Document authors                        |
| publication_year       | Publication year                        |
| publication_date       | Publication date                        |
| source_url             | Original source URL                     |
| doi                    | DOI, where available                    |
| document_type          | Guideline, review, research paper, etc. |
| guideline_version      | Guideline version                       |
| jurisdiction           | Relevant country or region              |
| review_status          | Pending, approved, rejected, superseded |
| reviewer               | Responsible reviewer                    |
| reviewed_at            | Review timestamp                        |
| supersedes_document_id | Previous document version               |
| effective_from         | Effective date                          |
| effective_until        | End of validity, where applicable       |

These are proposed metadata requirements, not current database columns.

## 5. Document lifecycle

Proposed lifecycle:

```text
Uploaded
   |
   v
Pending Review
   |
   +------> Rejected
   |
   v
Approved
   |
   v
Indexed
   |
   v
Available for Retrieval
   |
   +------> Superseded
   |
   +------> Archived
```

Only approved and eligible documents should be included in production retrieval.

## 6. Source and content verification

Before approval, reviewers should verify:

- Document identity and origin.
- Publication or guideline date.
- Whether the complete document was extracted.
- Whether tables and figures contain relevant information missing from extracted text.
- Whether OCR is needed.
- Whether page references are correct.
- Whether the document has been superseded.
- Whether the source is suitable for the intended PCOS lifestyle information scope.

## 7. Corpus separation

Athena must keep two independent retrieval domains:

### Medical evidence

Contains reviewed clinical and research material.

### Personal context

Contains user-confirmed profile information and eligible conversational memories.

Personal context can tailor how evidence is communicated. It must not change the meaning, authority, or content of the medical evidence.

## 8. Security and permissions

The current development ingestion API is authenticated, but authentication alone does not establish administrator authorization.

Before production:

- Restrict uploads to authorized administrators.
- Require document approval before indexing into the production corpus.
- Audit ingestion, approval, re-indexing and removal.
- Prevent ordinary users from modifying shared medical evidence.
- Ensure document deletion also removes its associated chunks and vectors.

## 9. Outstanding governance decisions

- Who is authorized to approve medical documents?
- Which guidelines and publishers are accepted?
- How often should sources be reviewed?
- How are conflicting recommendations handled?
- How are superseded documents removed from retrieval?
- What metadata is mandatory before approval?
- How should evidence strength be represented?
- What evaluation is required before a new source becomes retrievable?
