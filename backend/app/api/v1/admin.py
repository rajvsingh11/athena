from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.core.permissions import require_admin
from app.db.database import get_db
from app.models.user import User
from app.schemas.admin import (
    RoleUpdateRequest,
    RoleUpdateResponse,
)
from app.services.admin_service import (
    update_user_role,
    UserNotFoundError,
    InvalidRoleError,
)
from app.schemas.evidence import (
    EvidenceReviewRequest,
    EvidenceReviewResponse,
    EvidenceDocumentResponse,
)

from app.services.evidence_governance_service import (
    EvidenceGovernanceService,
    DocumentNotFoundError,
    InvalidDocumentTransitionError,
)


router = APIRouter(
    prefix="/admin",
    tags=["Administration"],
)


@router.get("/me")
def verify_admin_access(
    current_user: User = Depends(require_admin),
):
    return {
        "message": "Administrator access verified.",
        "user_id": current_user.id,
        "email": current_user.email,
        "role": current_user.role,
        "created_at":current_user.created_at,
    }


@router.patch(
    "/users/{user_id}/role",
    response_model=RoleUpdateResponse,
)
def change_user_role(
    user_id: int,
    payload: RoleUpdateRequest,
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):

    if user_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Administrators cannot change their own role.",
        )

    try:

        user = update_user_role(
            db=db,
            user_id=user_id,
            new_role=payload.role.value,
        )

        return RoleUpdateResponse(
            user_id=user.id,
            email=user.email,
            role=user.role,
        )

    except UserNotFoundError as exc:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc

    except InvalidRoleError as exc:

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc

evidence_service = EvidenceGovernanceService()

@router.get(
    "/evidence/pending",
    response_model=list[EvidenceDocumentResponse],
)
def list_pending_evidence(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):

    return evidence_service.list_pending_documents(
        db=db,
    )


@router.post(
    "/evidence/{document_id}/review",
    response_model=EvidenceReviewResponse,
)
def review_evidence(
    document_id: int,
    payload: EvidenceReviewRequest,
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):

    try:

        document = evidence_service.review_document(
            db=db,
            document_id=document_id,
            reviewer_id=current_user.id,
            decision=payload.decision,
            notes=payload.notes,
        )

        return EvidenceReviewResponse(
            document_id=document.id,
            title=document.title,
            review_status=document.review_status,
            reviewed_by=document.reviewed_by,
            review_notes=document.review_notes,
        )

    except DocumentNotFoundError as exc:

        raise HTTPException(
            status_code=404,
            detail=str(exc),
        ) from exc

    except InvalidDocumentTransitionError as exc:

        raise HTTPException(
            status_code=409,
            detail=str(exc),
        ) from exc


@router.get(
    "/evidence/{document_id}/audit",
)
def get_evidence_audit(
    document_id: int,
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):

    try:

        records = evidence_service.list_audit_history(
            db=db,
            document_id=document_id,
        )

        return records

    except DocumentNotFoundError as exc:

        raise HTTPException(
            status_code=404,
            detail=str(exc),
        ) from exc


@router.post(
    "/evidence/{document_id}/revoke",
    response_model=EvidenceReviewResponse,
)
def revoke_evidence(
    document_id: int,
    reason: str,
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):

    try:

        document = evidence_service.revoke_document(
            db=db,
            document_id=document_id,
            actor_id=current_user.id,
            reason=reason,
        )

        return EvidenceReviewResponse(
            document_id=document.id,
            title=document.title,
            review_status=document.review_status,
            reviewed_by=document.reviewed_by,
            review_notes=document.review_notes,
        )

    except DocumentNotFoundError as exc:

        raise HTTPException(
            status_code=404,
            detail=str(exc),
        ) from exc

    except InvalidDocumentTransitionError as exc:

        raise HTTPException(
            status_code=409,
            detail=str(exc),
        ) from exc