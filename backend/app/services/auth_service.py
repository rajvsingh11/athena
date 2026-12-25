from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import User
from app.schemas.auth import RegisterRequest
from app.core.roles import UserRole

def _normalize_email(email: str) -> str:
    return email.strip().lower()

def register_user(
    db: Session,
    user_data: RegisterRequest,
) -> User:
    user = User(
        name=user_data.name,
        email=_normalize_email(str(user_data.email)),
        password_hash=hash_password(user_data.password),
        role=UserRole.USER.value,
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    except IntegrityError as exc:
        db.rollback()
        raise ValueError(
            "An account with this email already exists."
        ) from exc


def authenticate_user(
    db: Session,
    email: str,
    password: str,
) -> User | None:
    statement = select(User).where(User.email == _normalize_email(email))
    user = db.scalars(statement).first()

    if user is None or user.password_hash is None:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user