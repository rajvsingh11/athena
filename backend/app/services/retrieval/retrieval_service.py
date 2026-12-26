from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.core.evidence import DocumentStatus

from app.services.embeddings.embedding_service import (
    EmbeddingService,
)


class RetrievalService:

    def __init__(self):

        self.embedding_service = EmbeddingService()

    def retrieve(
        self,
        db: Session,
        query: str,
        top_k: int = 5,
    ) -> list[dict]:

        if not query or not query.strip():

            raise ValueError(
                "Search query cannot be empty."
            )

        if top_k < 1 or top_k > 20:

            raise ValueError(
                "top_k must be between 1 and 20."
            )

        query_embedding = (
            self.embedding_service.generate_embedding(
                query
            )
        )

        distance = DocumentChunk.embedding.cosine_distance(
            query_embedding
        )

        statement = (
            select(
                DocumentChunk,
                Document,
                (1 - distance).label("similarity"),
            )
            .join(
                Document,
                Document.id == DocumentChunk.document_id,
            )
            .where(
                DocumentChunk.embedding.is_not(None),
                Document.review_status == DocumentStatus.APPROVED.value,
                Document.is_active.is_(True),
            )
            .order_by(distance)
            .limit(top_k)
        )

        results = db.execute(statement).all()

        retrieved_chunks = []

        for chunk, document, similarity in results:

            retrieved_chunks.append({

                "chunk_id": chunk.id,

                "document_id": document.id,

                "document_title": document.title,

                "source": document.source,

                "page_number": chunk.page_number,

                "chunk_index": chunk.chunk_index,

                "content": chunk.content,

                "similarity_score": float(similarity),

            })

        return retrieved_chunks