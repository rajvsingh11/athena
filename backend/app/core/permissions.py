from collections.abc import Callable

from fastapi import Depends, HTTPException, status

from app.api.dependencies import get_current_user
from app.core.roles import UserRole
from app.models.user import User


def require_roles(
    *allowed_roles: UserRole,
) -> Callable:

    allowed_values = {
        role.value for role in allowed_roles
    }

    def role_checker(
        current_user: User = Depends(get_current_user),
    ) -> User:

        current_role = current_user.role

        if current_role not in allowed_values:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to perform this action.",
            )

        return current_user

    return role_checker


require_user = require_roles(
    UserRole.USER,
    UserRole.RESEARCHER,
    UserRole.ADMIN,
)

require_researcher = require_roles(
    UserRole.RESEARCHER,
    UserRole.ADMIN,
)

require_admin = require_roles(
    UserRole.ADMIN,
)