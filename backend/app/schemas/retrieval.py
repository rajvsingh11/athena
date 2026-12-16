from pydantic import BaseModel, Field


class RetrievalRequest(BaseModel):

    query: str = Field(
        min_length=3,
        max_length=1000,
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=20,
    )


class RetrievedChunkResponse(BaseModel):

    chunk_id: int

    document_id: int

    document_title: str

    source: str | None

    page_number: int

    chunk_index: int

    content: str

    similarity_score: float


class RetrievalResponse(BaseModel):

    query: str

    results: list[RetrievedChunkResponse]

    total_results: int