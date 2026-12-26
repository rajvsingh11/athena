from datetime import date
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_chunk import DocumentChunk

from app.services.ingestion.document_loader import (
    DocumentLoader,
)

from app.services.ingestion.text_cleaner import (
    TextCleaner,
)

from app.services.ingestion.chunker import (
    TextChunker,
)

from app.services.ingestion.file_utils import (
    calculate_sha256,
)


class DocumentAlreadyExistsError(Exception):
    pass


class DocumentProcessingError(Exception):
    pass


class IngestionService:

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):

        self.loader = DocumentLoader()

        self.chunker = TextChunker(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

    def ingest_document(
        self,
        db: Session,
        file_path: str,
        title: str,
        source: str | None = None,
        description: str | None = None,
        publication_date: date | None = None,
        doi: str | None = None,
        url: str | None = None,
        document_type: str = "other",
        evidence_classification: str = "other",
        topic: str | None = None,
        uploaded_by: int | None = None,
    ) -> Document:

        path = Path(file_path)

        DocumentLoader.validate_file(path.name)

        file_hash = calculate_sha256(file_path)

        existing = db.scalars(
            select(Document).where(
                Document.file_hash == file_hash
            )
        ).first()

        if existing is not None:
            raise DocumentAlreadyExistsError(
                "This document has already been ingested."
            )

        try:

            pages = DocumentLoader.load_document(
                file_path
            )

            cleaned_pages = []

            for page in pages:

                cleaned_text = TextCleaner.clean(
                    page["text"]
                )

                if cleaned_text:

                    cleaned_pages.append({
                        "page_number": page["page_number"],
                        "text": cleaned_text,
                    })

            if not cleaned_pages:
                raise DocumentProcessingError(
                    "No extractable text found in document."
                )

            chunks = self.chunker.chunk_pages(
                cleaned_pages
            )

            if not chunks:
                raise DocumentProcessingError(
                    "Document produced no chunks."
                )

            document = Document(
                title=title,
                original_filename=path.name,
                file_type=path.suffix.lower(),
                file_hash=file_hash,
                source=source,
                description=description,
                status="processed",
                review_status="pending_review",
                page_count=len(pages),

                publication_date=publication_date,
                doi=doi,
                url=url,
                document_type=document_type,
                evidence_classification=evidence_classification,
                topic=topic,
                uploaded_by=uploaded_by,
            )

            db.add(document)

            # Assign the relationship so SQLAlchemy handles
            # parent/child persistence correctly.
            for chunk in chunks:

                document.chunks.append(
                    DocumentChunk(
                        chunk_index=chunk.chunk_index,
                        page_number=chunk.page_number,
                        content=chunk.text,
                    )
                )

            db.commit()
            db.refresh(document)

            return document

        except (
            DocumentProcessingError,
            ValueError,
        ):
            db.rollback()
            raise

        except IntegrityError as exc:
            db.rollback()

            raise DocumentAlreadyExistsError(
                "Document ingestion conflicted with an existing record."
            ) from exc

        except Exception:
            db.rollback()
            raise
