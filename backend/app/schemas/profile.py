from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class ProfileCreate(BaseModel):
    date_of_birth: date | None = None

    gender: str | None = Field(
        default=None,
        max_length=30,
    )

    activity_level: str | None = Field(
        default=None,
        max_length=30,
    )

    dietary_preference: str | None = Field(
        default=None,
        max_length=50,
    )

    fitness_goal: str | None = Field(
        default=None,
        max_length=50,
    )

class ProfileUpdate(BaseModel):
    date_of_birth: date | None = None
    gender: str | None = Field(default=None, max_length=30)
    activity_level: str | None = Field(default=None, max_length=30)
    dietary_preference: str | None = Field(default=None, max_length=50)
    fitness_goal: str | None = Field(default=None, max_length=50)

class ProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    date_of_birth: date | None
    gender: str | None
    activity_level: str | None
    dietary_preference: str | None
    fitness_goal: str | None
    created_at: datetime
    updated_at: datetime