
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.health_profile import HealthProfile
from app.schemas.health_profile import (
    HealthProfileCreate,
    HealthProfileUpdate,
)


def create_health_profile(
    db: Session,
    user_id: int,
    data: HealthProfileCreate,
) -> HealthProfile:

    profile = db.scalars(
        select(HealthProfile).where(
            HealthProfile.user_id == user_id
        )
    ).first()

    now = datetime.now(timezone.utc)

    profile_data = data.model_dump(
        exclude={"consent_to_store"}
    )

    if profile is None:

        profile = HealthProfile(
            user_id=user_id,
            **profile_data,
            consent_granted=True,
            consented_at=now,
            consent_revoked_at=None,
        )

        db.add(profile)

    else:

        for field, value in profile_data.items():
            setattr(profile, field, value)

        profile.consent_granted = True
        profile.consented_at = now
        profile.consent_revoked_at = None

    try:
        db.commit()
        db.refresh(profile)
        return profile

    except IntegrityError as exc:
        db.rollback()
        raise ValueError(
            "Unable to create health profile."
        ) from exc


def get_health_profile(
    db: Session,
    user_id: int,
) -> HealthProfile | None:

    statement = select(HealthProfile).where(
        HealthProfile.user_id == user_id,
        HealthProfile.consent_granted.is_(True),
    )

    return db.scalars(statement).first()


def update_health_profile(
    db: Session,
    user_id: int,
    data: HealthProfileUpdate,
) -> HealthProfile | None:

    profile = get_health_profile(db, user_id)

    if profile is None:
        return None

    update_data = data.model_dump(
        exclude_unset=True
    )

    for field, value in update_data.items():
        setattr(profile, field, value)

    try:
        db.commit()
        db.refresh(profile)
        return profile

    except IntegrityError:
        db.rollback()
        raise


def revoke_health_consent(
    db: Session,
    user_id: int,
) -> bool:

    profile = db.scalars(
        select(HealthProfile).where(
            HealthProfile.user_id == user_id
        )
    ).first()

    if profile is None:
        return False

    profile.consent_granted = False

    profile.consent_revoked_at = datetime.now(
        timezone.utc
    )

    # Erase health information when consent is withdrawn.
    profile.diagnosis_status = "unsure"
    profile.diagnosis_source = None
    profile.symptoms = []
    profile.menstrual_pattern = None
    profile.last_menstrual_period = None
    profile.consented_at = None

    try:
        db.commit()
        return True

    except IntegrityError:
        db.rollback()
        raise
