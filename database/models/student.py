from __future__ import annotations

from typing import List, Optional

from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base
# ImportError: partially initialized module (a circular import) - with alembic
# from .group import Group
# from .grade import Grade


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)
    group_id: Mapped[Optional[int]] = mapped_column(ForeignKey("groups.id"))

    group: Mapped[Optional["Group"]] = relationship(back_populates="students")  # noqa: F821
    grades: Mapped[List["Grade"]] = relationship(back_populates="student")  # noqa: F821

    def __repr__(self) -> str:
        return f"<Student(name='{self.full_name}', group_id={self.group_id})>"
