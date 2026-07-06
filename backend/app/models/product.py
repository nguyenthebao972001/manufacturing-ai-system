from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.factory import Factory


class Product(BaseModel):
    __tablename__ = "products"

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

    description: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True,
    )

    factory_id: Mapped[int] = mapped_column(
        ForeignKey("factories.id"),
        nullable=False,
    )

    factory: Mapped["Factory"] = relationship(
        back_populates="products",
        lazy="selectin",
    )