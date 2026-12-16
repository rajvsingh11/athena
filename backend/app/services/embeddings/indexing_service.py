from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document_chunk import DocumentChunk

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