
from datetime import datetime

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    JSON,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class HealthProfile(Base):
    __tablename__ = "health_profiles"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
        index=True,
    )

    # PCOS diagnosis context
    diagnosis_status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="unsure",
    )

    diagnosis_source: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    # User-reported symptoms
    symptoms: Mapped[list] = mapped_column(
        JSON,
        nullable=False,
        default=list,
    )

    # Menstrual health context
    menstrual_pattern: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    last_menstrual_period: Mapped[datetime.date | None] = (
        mapped_column(Date, nullable=True)
    )

    # Consent management
    consent_granted: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
    )

    consented_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    consent_revoked_at: Mapped[datetime | None] = (
        mapped_column(DateTime(timezone=True), nullable=True)
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
