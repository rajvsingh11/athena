from datetime import date, datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
)

from app.core.evidence import (
    DocumentType,
    EvidenceClassification,
    DocumentStatus,
    ReviewDecision,
)


class EvidenceMetadataCreate(BaseModel):

    publication_date: date | None = None

    doi: str | None = Field(
        default=None,
        max_length=255,
    )

    url: HttpUrl | None = None

    document_type: DocumentType = DocumentType.OTHER

    evidence_classification: EvidenceClassification = (
        EvidenceClassification.OTHER
    )

    topic: str | None = Field(
        default=None,
        max_length=255,
    )


class EvidenceDocumentResponse(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int

    title: str

    original_filename: str

    source: str | None

    publication_date: date | None

    doi: str | None

    url: str | None

    document_type: str

    evidence_classification: str

    topic: str | None

    status: str

    review_status: DocumentStatus

    uploaded_by: int | None

    reviewed_by: int | None

    reviewed_at: datetime | None

    created_at: datetime


class EvidenceReviewRequest(BaseModel):

    decision: ReviewDecision

    notes: str | None = Field(
        default=None,
        max_length=2000,
    )


class EvidenceReviewResponse(BaseModel):

    document_id: int

    title: str

    review_status: str

    reviewed_by: int | None

    review_notes: str | None