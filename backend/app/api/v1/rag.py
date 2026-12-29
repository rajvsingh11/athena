import logging

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.api.dependencies import get_current_user

from app.models.user import User

from app.schemas.rag import (
    RAGRequest,
    RAGResponse,
)

from app.services.rag.rag_service import (
    RAGService,
)

from app.services.llm.llm_service import (
    LLMGenerationError,
)


logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/rag",
    tags=["RAG"],
)


@router.post(
    "/query",
    response_model=RAGResponse,
)
def rag_query(
    payload: RAGRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    service = RAGService()

    try:

        result = service.generate_answer(
            db=db,
            query=payload.query,
            top_k=payload.top_k,
        )

        return RAGResponse(
            query=payload.query,
            answer=result["answer"],
            sources=result["sources"],
            total_sources=result["total_sources"],
            insufficient_evidence=(
                result["insufficient_evidence"]
            ),
        )

    except ValueError as exc:

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc

    except LLMGenerationError as exc:

        logger.exception(
            "LLM generation failed for user_id=%s",
            current_user.id,
        )

        raise HTTPException(
            status_code=502,
            detail="LLM generation service unavailable.",
        ) from exc

    except Exception as exc:

        logger.exception(
            "RAG request failed for user_id=%s",
            current_user.id,
        )

        raise HTTPException(
            status_code=500,
            detail="RAG request failed.",
        ) from exc