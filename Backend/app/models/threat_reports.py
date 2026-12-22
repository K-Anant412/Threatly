from __future__ import annotations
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
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.connection import Base

class ThreatReports(Base):
    
    __tablename__="threat_reports"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    
    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )
    
    indicator: Mapped[str] = mapped_column(
        String(3000),
        nullable=False
    )
    
    report_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )
    
    status: Mapped[str] = mapped_column(
        String(30),
        default="pending",
        nullable=False,
        index=True
    )
    
    submitted_by_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )
    
    submitted_by: Mapped["User"] = relationship(
        "User",
        back_populates="submitted_reports",
        foreign_keys=[submitted_by_id]
    )
    
    assigned_analyst_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )
    
    assigned_analyst: Mapped["User | None"] = relationship(
        "User",
        back_populates="assigned_reports",
        foreign_keys=[assigned_analyst_id]
    )
    
    threat_id: Mapped[int | None] = mapped_column(
        ForeignKey("threats.id"),
        nullable=True,
        index=True
    )
    
    threat: Mapped["Threat | None"] = relationship(
        "Threat",
        back_populates="reports"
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
        return f"<ThreatReport(id={self.id}, title='{self.title}')>"
