from pydantic import BaseModel, Field


class RAGRequest(BaseModel):

    query: str = Field(
        min_length=3,
        max_length=1000,
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=10,
    )


class SourceReference(BaseModel):

    chunk_id: int

    document_id: int

    document_title: str

    source: str | None = None

    page_number: int

    similarity_score: float


class RAGResponse(BaseModel):

    query: str

    answer: str

    sources: list[SourceReference]

    total_sources: int

    insufficient_evidence: bool = False