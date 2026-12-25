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