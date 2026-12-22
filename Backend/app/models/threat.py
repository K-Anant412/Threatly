
from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    Float,
    UniqueConstraint,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Threat(Base):

    __tablename__ = "threats"

    __table_args__ = (
        UniqueConstraint(
            "indicator_type",
            "indicator_hash",
            name="uq_threat_indicator"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Threat information
    indicator: Mapped[str] = mapped_column(
        String(2048),
        nullable=False
    )

    indicator_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        index=True
    )

    threat_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    indicator_hash: Mapped[str] = mapped_column(
        String(64),
        nullable=False
    )
    
    # Threat classification
    severity: Mapped[str] = mapped_column(
        String(20),
        default="medium",
        nullable=False,
        index=True
    )

    confidence_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="active",
        nullable=False,
        index=True
    )

    source: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    # User who created this record
    created_by_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    created_by: Mapped["User"] = relationship(
        "User",
        back_populates="created_threats",
        foreign_keys=[created_by_id]
    )

    # Related reports
    reports: Mapped[list["ThreatReports"]] = relationship(
        "ThreatReports",
        back_populates="threat"
    )

    # Timestamps
    first_seen: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    last_seen: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    def __repr__(self):
        return f"<Threat(id={self.id}, indicator='{self.indicator}')>"
