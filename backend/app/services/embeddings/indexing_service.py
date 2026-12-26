from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk
from app.models.document import Document
from app.core.evidence import DocumentStatus

from app.services.embeddings.embedding_service import (
    EmbeddingService,
)


class IndexingService:

    def __init__(self):

        self.embedding_service = EmbeddingService()

    def index_document(
        self,
        db: Session,
        document_id: int,
        batch_size: int = 32,
    ) -> int:
        document = db.get(
            Document,
            document_id,
        )

        if document is None:
            raise ValueError(
                "Document not found."
            )

        if document.review_status != DocumentStatus.APPROVED.value:
            raise ValueError(
                "Only approved documents can be indexed."
            )

        if not document.is_active:
            raise ValueError(
                "Inactive documents cannot be indexed."
            )
        
        statement = (
            select(DocumentChunk)
            .where(
                DocumentChunk.document_id == document_id,
                DocumentChunk.embedding.is_(None),
            )
            .order_by(DocumentChunk.chunk_index)
        )

        chunks = db.scalars(statement).all()

        if not chunks:
            return 0

        indexed_count = 0

        try:

            for start in range(0, len(chunks), batch_size):

                batch = chunks[start:start + batch_size]

                texts = [
                    chunk.content
                    for chunk in batch
                ]

                embeddings = (
                    self.embedding_service.generate_embeddings(
                        texts
                    )
                )

                for chunk, embedding in zip(
                    batch,
                    embeddings,
                ):

                    chunk.embedding = embedding

                db.flush()

                indexed_count += len(batch)

            db.commit()

            return indexed_count

        except Exception:

            db.rollback()

            raise