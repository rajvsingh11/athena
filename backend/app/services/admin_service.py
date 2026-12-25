from sqlalchemy.orm import Session

from app.core.roles import UserRole
from app.models.user import User


class UserNotFoundError(Exception):
    pass


class InvalidRoleError(Exception):
    pass


def update_user_role(
    db: Session,
    user_id: int,
    new_role: str,
) -> User:

    try:
        role = UserRole(new_role)
    except ValueError as exc:
        raise InvalidRoleError(
            "Invalid user role."
        ) from exc

    user = db.get(User, user_id)

    if user is None:
        raise UserNotFoundError(
            "User not found."
        )

    user.role = role.value

    db.commit()
    db.refresh(user)

    return user


def bootstrap_initial_admin(
    db: Session,
    email: str,
) -> User:

    normalized_email = email.strip().lower()

    user = db.query(User).filter(
        User.email == normalized_email
    ).first()

    if user is None:
        raise UserNotFoundError(
            "Initial administrator account does not exist. Register it first."
        )

    if user.role != UserRole.ADMIN.value:

        user.role = UserRole.ADMIN.value

        db.commit()
        db.refresh(user)

    return user