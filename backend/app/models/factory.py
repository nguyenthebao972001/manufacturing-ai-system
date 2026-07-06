from uuid import UUID, uuid4

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.base_model import BaseModel


from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.company import Company
    from app.models.product import Product
    from app.models.machine import Machine
    from app.models.operator import Operator

class Factory(BaseModel):
    __tablename__ = "factories"

    # ==========================
    # Identity
    # ==========================

    uuid: Mapped[UUID] = mapped_column(
        default=uuid4,
        unique=True,
    )

    code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
    )

    name: Mapped[str] = mapped_column(
        String(255),
    )

    # ==========================
    # Information
    # ==========================

    address: Mapped[str] = mapped_column(
        String(500),
    )

    # ==========================
    # Relationship
    # ==========================

    company_id: Mapped[int] = mapped_column(
        ForeignKey("companies.id"),
    )
    company: Mapped["Company"] = relationship(
        back_populates="factories",
        lazy="selectin",
    )

    products: Mapped[list["Product"]] = relationship(
        back_populates="factory",
        lazy="selectin",
    )

    machines: Mapped[list["Machine"]] = relationship(
        back_populates="factory",
        lazy="selectin",
    )

    operators: Mapped[list["Operator"]] = relationship(
        back_populates="factory",
        lazy="selectin",
    )
