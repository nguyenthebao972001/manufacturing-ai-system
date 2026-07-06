from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.base_model import BaseModel
if TYPE_CHECKING:
    from app.models.factory import Factory


class Company(BaseModel):
    __tablename__ = "companies"

    uuid: Mapped[UUID] = mapped_column(
        default=uuid4,
        unique=True,
        nullable=False,
    )

    code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    factories: Mapped[list["Factory"]] = relationship(
        back_populates="company",
        lazy="selectin",
    )