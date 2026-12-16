
from app.models.document import Document
from app.models.document_chunk import DocumentChunk

from app.services.embeddings.indexing_service import (
    IndexingService,
)


def test_index_document(db_session):

    # 1. Create a sample document directly
    document = Document(
        title="PCOS Sample Guideline",
        original_filename="pcos_sample.pdf",
        file_type=".pdf",
        file_hash="a" * 64,
        source="Test Source",
        description="Test document for indexing",
        status="processed",
        page_count=1,
    )

    db_session.add(document)
    db_session.flush()

    # 2. Create sample chunks
    chunks = [
        DocumentChunk(
            document_id=document.id,
            chunk_index=0,
            page_number=1,
            content=(
                "PCOS is associated with hormonal "
                "and metabolic changes."
            ),
        ),
        DocumentChunk(
            document_id=document.id,
            chunk_index=1,
            page_number=1,
            content=(
                "Lifestyle management includes "
                "physical activity and nutrition."
            ),
        ),
    ]

    db_session.add_all(chunks)
    db_session.flush()

    # 3. Execute indexing
    service = IndexingService()

    count = service.index_document(
        db=db_session,
        document_id=document.id,
    )

    # 4. Verify indexing
    assert count == 2

    stored_chunks = (
        db_session.query(DocumentChunk)
        .filter(
            DocumentChunk.document_id == document.id
        )
        .order_by(DocumentChunk.chunk_index)
        .all()
    )

    assert len(stored_chunks) == 2

    for chunk in stored_chunks:

        assert chunk.embedding is not None
        assert len(chunk.embedding) == 384

        assert all(
            isinstance(value, (int, float))
            for value in chunk.embedding
        )
