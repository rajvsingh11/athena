
import logging
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Annotated
from datetime import date

from fastapi import HTTPException

from app.services.embeddings.indexing_service import (
    IndexingService,
)

from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    HTTPException,
    UploadFile,
    status,
)

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.document import Document
from app.core.permissions import require_researcher, require_admin
from app.core.roles import UserRole

from app.schemas.document import (
    DocumentIngestionResponse,
    DocumentChunkResponse,
)

from app.services.ingestion.ingestion_service import (
    IngestionService,
    DocumentAlreadyExistsError,
    DocumentProcessingError,
)

from app.core.evidence import (
    DocumentType,
    EvidenceClassification,
)


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/documents",
    tags=["Knowledge Documents"],
)

ingestion_service = IngestionService()

MAX_FILE_SIZE = 15 * 1024 * 1024

ALLOWED_TYPES = {
    ".pdf",
    ".txt",
}


@router.post(
    "/ingest",
    response_model=DocumentIngestionResponse,
    status_code=status.HTTP_201_CREATED,
)
def ingest_document(
    file: Annotated[UploadFile, File()],
    title: Annotated[str, Form(min_length=1, max_length=255)],
    source: Annotated[str | None, Form()] = None,
    description: Annotated[str | None, Form()] = None,
    current_user: User = Depends(require_researcher),
    db: Session = Depends(get_db),
    publication_date: Annotated[date | None, Form()] = None,
    doi: Annotated[str | None, Form()] = None,
    url: Annotated[str | None, Form()] = None,
    document_type: Annotated[str, Form()] = "other",
    evidence_classification: Annotated[str, Form()] = "other",
    topic: Annotated[str | None, Form()] = None,
):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required.",
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=415,
            detail="Only PDF and TXT files are supported.",
        )

    temporary_path = None

    try:

        total_size = 0

        # Use a temporary file with a server-generated name.
        # Never use the client filename as the filesystem path.
        with NamedTemporaryFile(
            suffix=extension,
            delete=False,
        ) as temp_file:

            temporary_path = temp_file.name

            while True:

                block = file.file.read(1024 * 1024)

                if not block:
                    break

                total_size += len(block)

                if total_size > MAX_FILE_SIZE:

                    raise HTTPException(
                        status_code=413,
                        detail="Maximum upload size is 15 MB.",
                    )

                temp_file.write(block)

        try:
            validated_document_type = DocumentType(
                document_type
            )

            validated_evidence_classification = (
                EvidenceClassification(evidence_classification)
            )

        except ValueError as exc:
            raise HTTPException(
                status_code=422,
                detail="Invalid document type or evidence classification.",
            ) from exc
        
        document = ingestion_service.ingest_document(
            db=db,
            file_path=temporary_path,
            title=title,
            source=source,
            description=description,
            publication_date=publication_date,
            doi=doi,
            url=url,
            document_type=validated_document_type.value,
            evidence_classification=(
                validated_evidence_classification.value
            ),
            topic=topic,
            uploaded_by=current_user.id,
        )

        logger.info(
            "Document ingestion completed: document_id=%s",
            document.id,
        )

        return document

    except DocumentAlreadyExistsError as exc:

        raise HTTPException(
            status_code=409,
            detail=str(exc),
        ) from exc

    except DocumentProcessingError as exc:

        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc

    except ValueError as exc:

        raise HTTPException(
            status_code=422,
            detail=str(exc),
        ) from exc

    except HTTPException:
        raise

    except Exception as exc:

        # Do not log document contents or sensitive metadata.
        logger.exception("Document ingestion failed")

        raise HTTPException(
            status_code=500,
            detail="Document ingestion failed.",
        ) from exc

    finally:

        file.file.close()

        if temporary_path and os.path.exists(temporary_path):
            os.remove(temporary_path)


@router.get(
    "/",
    response_model=list[DocumentIngestionResponse],
)
def list_documents(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):

    statement = select(Document).order_by(
        Document.created_at.desc()
    )

    return list(db.scalars(statement).all())


@router.get(
    "/{document_id}/chunks",
    response_model=list[DocumentChunkResponse],
)
def get_document_chunks(
    document_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):

    statement = (
        select(Document)
        .options(selectinload(Document.chunks))
        .where(Document.id == document_id)
    )

    document = db.scalars(statement).first()

    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )

    return sorted(
        document.chunks,
        key=lambda chunk: chunk.chunk_index,
    )

@router.post("/{document_id}/index")
def index_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):

    document = db.get(Document, document_id)

    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )

    service = IndexingService()

    try:

        indexed_count = service.index_document(
            db=db,
            document_id=document_id,
        )

        return {
            "document_id": document_id,
            "indexed_chunks": indexed_count,
            "message": "Document indexing completed.",
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Document indexing failed.",
        )