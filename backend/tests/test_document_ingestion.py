
import fitz
import pytest

from uuid import uuid4

from app.models.document import Document
from app.models.document_chunk import DocumentChunk

from app.services.ingestion.ingestion_service import (
    IngestionService,
    DocumentAlreadyExistsError,
    DocumentProcessingError,
)


@pytest.fixture
def sample_pdf(tmp_path):

    file_path = tmp_path / "pcos_sample.pdf"

    with fitz.open() as pdf:

        page = pdf.new_page()

        page.insert_text(
            (72, 72),
            "Polycystic Ovary Syndrome",
        )

        page.insert_text(
            (72, 110),
            "Lifestyle management and physical activity.",
        )

        pdf.save(file_path)

    return file_path


def test_document_ingestion(db_session, sample_pdf):

    service = IngestionService(
        chunk_size=1000,
        chunk_overlap=200,
    )

    document = service.ingest_document(
        db=db_session,
        file_path=str(sample_pdf),
        title="PCOS Sample",
        source="Test Source",
    )

    assert document.id is not None
    assert document.title == "PCOS Sample"
    assert document.page_count == 1

    assert len(document.file_hash) == 64

    chunks = db_session.query(
        DocumentChunk
    ).filter(
        DocumentChunk.document_id == document.id
    ).all()

    assert len(chunks) > 0

    assert "Polycystic Ovary Syndrome" in chunks[0].content


def test_duplicate_document_rejected(
    db_session,
    sample_pdf,
):

    service = IngestionService()

    service.ingest_document(
        db=db_session,
        file_path=str(sample_pdf),
        title="First Upload",
    )

    with pytest.raises(DocumentAlreadyExistsError):

        service.ingest_document(
            db=db_session,
            file_path=str(sample_pdf),
            title="Second Upload",
        )


def test_empty_pdf_rejected(
    db_session,
    tmp_path,
):

    file_path = tmp_path / "empty.pdf"

    with fitz.open() as pdf:
        pdf.new_page()
        pdf.save(file_path)

    service = IngestionService()

    with pytest.raises(DocumentProcessingError):

        service.ingest_document(
            db=db_session,
            file_path=str(file_path),
            title="Empty PDF",
        )


def test_document_metadata_saved(
    db_session,
    sample_pdf,
):

    service = IngestionService()

    document = service.ingest_document(
        db=db_session,
        file_path=str(sample_pdf),
        title="PCOS Reference",
        source="Academic Paper",
        description="Sample ingestion test.",
    )

    stored_document = db_session.get(
        Document,
        document.id,
    )

    assert stored_document is not None
    assert stored_document.source == "Academic Paper"
    assert stored_document.description == "Sample ingestion test."
