from __future__ import annotations

from typing import List

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base
from .subject import Subject


class Teacher(Base):
    __tablename__ = "teachers"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)

    subjects: Mapped[List[Subject]] = relationship(back_populates="teacher")

    def __repr__(self) -> str:
        return f"<Teacher(name='{self.full_name}')>"
