
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Response,
    status,
)
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User

from app.schemas.health_profile import (
    HealthProfileCreate,
    HealthProfileUpdate,
    HealthProfileResponse,
)

from app.services.health_profile_service import (
    create_health_profile,
    get_health_profile,
    update_health_profile,
    revoke_health_consent,
)


router = APIRouter(
    prefix="/health-profile",
    tags=["Health Profile"],
)


@router.put(
    "/me",
    response_model=HealthProfileResponse,
)
def save_my_health_profile(
    data: HealthProfileCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return create_health_profile(
        db,
        current_user.id,
        data,
    )


@router.get(
    "/me",
    response_model=HealthProfileResponse,
)
def get_my_health_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = get_health_profile(
        db,
        current_user.id,
    )

    if profile is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Health profile not found or consent inactive.",
        )

    return profile


@router.patch(
    "/me",
    response_model=HealthProfileResponse,
)
def update_my_health_profile(
    data: HealthProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = update_health_profile(
        db,
        current_user.id,
        data,
    )

    if profile is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Health profile not found or consent inactive.",
        )

    return profile


@router.delete(
    "/me/consent",
    status_code=status.HTTP_204_NO_CONTENT,
)
def revoke_my_health_consent(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    revoked = revoke_health_consent(
        db,
        current_user.id,
    )

    if not revoked:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Health profile not found.",
        )

    return Response(
        status_code=status.HTTP_204_NO_CONTENT
    )
