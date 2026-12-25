from pydantic import BaseModel, Field

from app.core.roles import UserRole


class RoleUpdateRequest(BaseModel):

    role: UserRole


class RoleUpdateResponse(BaseModel):

    user_id: int
    email: str
    role: UserRole