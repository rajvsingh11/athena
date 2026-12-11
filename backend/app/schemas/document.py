
from datetime import datetime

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


class DocumentChunkResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    document_id: int
    chunk_index: int
    page_number: int
    content: str
