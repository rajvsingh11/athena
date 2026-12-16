from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
)

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.api.dependencies import get_current_user

from app.models.user import User

from app.schemas.retrieval import (
    RetrievalRequest,
    RetrievalResponse,
    RetrievedChunkResponse,
)

from app.services.retrieval.retrieval_service import (
    RetrievalService,
)


router = APIRouter(
    prefix="/retrieval",
    tags=["Retrieval"],
)


@router.post(
    "/search",
    response_model=RetrievalResponse,
)
def search_knowledge_base(
    payload: RetrievalRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    service = RetrievalService()

    try:

        results = service.retrieve(
            db=db,
            query=payload.query,
            top_k=payload.top_k,
        )

        return RetrievalResponse(
            query=payload.query,
            results=[
                RetrievedChunkResponse(**result)
                for result in results
            ],
            total_results=len(results),
        )

    except ValueError as exc:

        raise HTTPException(
            status_code=422,
            detail=str(exc),
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Knowledge retrieval failed.",
        )