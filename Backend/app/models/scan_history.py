
from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    String,
    Float,
    JSON,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class ScanHistory(Base):

    __tablename__ = "scan_history"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Scan information
    target: Mapped[str] = mapped_column(
        String(2048),
        nullable=False
    )

    target_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    scan_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Scan result
    status: Mapped[str] = mapped_column(
        String(30),
        default="pending",
        nullable=False,
        index=True
    )

    risk_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    result: Mapped[dict | list | None] = mapped_column(
        JSON,
        nullable=True
    )

    # User who performed the scan
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="scan_history"
    )

    # Timestamps
    started_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    def __repr__(self):
        return f"<ScanHistory(id={self.id}, target='{self.target}')>"
