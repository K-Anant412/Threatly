from __future__ import annotations
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base

class User(Base):
    
    __tablename__="users"
    
    id:Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    
    username:Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
        index=True
    )
    
    email:Mapped[str] = mapped_column(
        String(200),
        unique=True,
        nullable=False,
        index=True
    )
    
    full_name:Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )
    
    password_hase:Mapped[str] = mapped_column(
        String(300),
        nullable=False
    )
    
    role_id:Mapped[int] = mapped_column(
        ForeignKey("roles.id"),
        nullable=False,
        index=True
    )
    
    role:Mapped["Role"] = relationship(
        "Role",
        back_populates="users"
    )
    
    is_active:Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )
    
    is_varified:Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )
    
    created_at:Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )
    
    updated_at:Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    
    created_threats: Mapped[list["Threat"]] = relationship(
        "Threat",
        back_populates="created_by",
        foreign_keys="Threat.created_by_id"
    )

    submitted_reports: Mapped[list["ThreatReports"]] = relationship(
        "ThreatReports",
        back_populates="submitted_by",
        foreign_keys="ThreatReports.submitted_by_id"
    )

    assigned_reports: Mapped[list["ThreatReports"]] = relationship(
        "ThreatReports",
        back_populates="assigned_analyst",
        foreign_keys="ThreatReports.assigned_analyst_id"
    )

    scan_history: Mapped[list["ScanHistory"]] = relationship(
        "ScanHistory",
        back_populates="user"
    )

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}')>"