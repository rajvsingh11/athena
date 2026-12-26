
from datetime import datetime, date

from pydantic import BaseModel, ConfigDict, Field


class DocumentIngestionResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int

    title: str
    original_filename: str
    file_type: str
    file_hash: str

    source: str | None
    description: str | None

    status: str
    page_count: int

    created_at: datetime
    review_status: str
    document_type: str
    evidence_classification: str
    publication_date: date | None
    doi: str | None
    topic: str | None


class DocumentChunkResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    document_id: int
    chunk_index: int
    page_number: int
    content: str
