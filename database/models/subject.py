from __future__ import annotations

from typing import List, Optional

from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base
# ImportError: partially initialized module (a circular import) - with alembic
# from .teacher import Teacher
# from .grade import Grade


class Subject(Base):
    __tablename__ = "subjects"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    teacher_id: Mapped[Optional[int]] = mapped_column(ForeignKey("teachers.id"))

    teacher: Mapped[Optional["Teacher"]] = relationship(back_populates="subjects")  # noqa: F821
    grades: Mapped[List["Grade"]] = relationship(back_populates="subject")  # noqa: F821

    def __repr__(self) -> str:
        return f"<Subject(name='{self.name}', teacher_id={self.teacher_id})>"
