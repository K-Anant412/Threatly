from __future__ import annotations
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base

class Role(Base):
    
    __tablename__ = "roles"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )
    
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )
    
    description: Mapped[str | None] = mapped_column(
        String(300),
        nullable=True
    )
    
    users: Mapped[list["User"]] = relationship(
        "User",
        back_populates="role"
    )
    
    def __repr__(self):
        return f"<Role(id={self.id}, name='{self.name})>"