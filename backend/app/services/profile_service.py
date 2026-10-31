from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.profile import Profile
from app.schemas.profile import ProfileCreate, ProfileUpdate


def create_profile(db: Session, user_id: int, data: ProfileCreate) -> Profile:
    profile = Profile(
        user_id=user_id,
        **data.model_dump(),
    )
    try:
        db.add(profile)
        db.commit()
        db.refresh(profile)
        return profile
    except IntegrityError as exc:
            db.rollback()
            raise ValueError(
                "Profile already exists for this user."
            ) from exc


def get_profile(db: Session, user_id: int) -> Profile:
    """Retrieve that user's profile."""
    profile = db.query(Profile).filter(Profile.user_id == user_id).first()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found for this user.",
        )
    return profile


def update_profile(db: Session, user_id: int, data: ProfileUpdate) -> Profile:
    """Update only supplied fields."""
    profile = get_profile(db=db, user_id=user_id)

    # exclude_unset=True ensures only fields explicitly provided in the request are updated
    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(profile, field, value)

    db.commit()
    db.refresh(profile)
    return profile