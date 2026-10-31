from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.profile import Profile
from app.schemas.profile import ProfileCreate, ProfileUpdate


def create_profile(
    db: Session,
    user_id: int,
    data: ProfileCreate,
) -> Profile:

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
            "A profile already exists for this user."
        ) from exc


def get_profile(
    db: Session,
    user_id: int,
) -> Profile | None:

    statement = select(Profile).where(
        Profile.user_id == user_id
    )

    return db.scalars(statement).first()


def update_profile(
    db: Session,
    user_id: int,
    data: ProfileUpdate,
) -> Profile | None:

    profile = get_profile(db, user_id)

    if profile is None:
        return None

    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(profile, field, value)

    try:
        db.commit()
        db.refresh(profile)
        return profile

    except IntegrityError:
        db.rollback()
        raise