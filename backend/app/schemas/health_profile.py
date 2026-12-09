
from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


DiagnosisStatus = Literal[
    "not_diagnosed",
    "self_reported",
    "clinician_confirmed",
    "unsure",
]

MenstrualPattern = Literal[
    "regular",
    "irregular",
    "absent",
    "not_tracking",
]

Symptom = Literal[
    "irregular_periods",
    "acne",
    "excess_hair_growth",
    "hair_thinning",
    "weight_changes",
    "fatigue",
    "mood_changes",
    "pelvic_discomfort",
]


class HealthProfileCreate(BaseModel):

    # Consent must be explicitly accepted.
    consent_to_store: Literal[True]

    diagnosis_status: DiagnosisStatus = "unsure"

    diagnosis_source: str | None = Field(
        default=None,
        max_length=100,
    )

    symptoms: list[Symptom] = Field(
        default_factory=list,
        max_length=20,
    )

    menstrual_pattern: MenstrualPattern | None = None

    last_menstrual_period: date | None = None


class HealthProfileUpdate(BaseModel):

    diagnosis_status: DiagnosisStatus | None = None

    diagnosis_source: str | None = Field(
        default=None,
        max_length=100,
    )

    symptoms: list[Symptom] | None = Field(
        default=None,
        max_length=20,
    )

    menstrual_pattern: MenstrualPattern | None = None

    last_menstrual_period: date | None = None


class HealthProfileResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int

    diagnosis_status: str
    diagnosis_source: str | None

    symptoms: list[str]

    menstrual_pattern: str | None
    last_menstrual_period: date | None

    consent_granted: bool
    consented_at: datetime | None
    consent_revoked_at: datetime | None

    created_at: datetime
    updated_at: datetime
