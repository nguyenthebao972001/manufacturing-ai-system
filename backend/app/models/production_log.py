from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import (
    Float,
    ForeignKey,
    Integer,
    String,
    text,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.core.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.production_order import ProductionOrder
    from app.models.machine import Machine
    from app.models.operator import Operator


class ProductionLog(BaseModel):
    __tablename__ = "production_logs"

    # ==========================
    # Identity
    # ==========================

    uuid: Mapped[UUID] = mapped_column(
        default=uuid4,
        unique=True,
        nullable=False,
    )

    # ==========================
    # Production Result
    # ==========================

    produced_quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    good_quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    defect_quantity: Mapped[int] = mapped_column(
        Integer,
        server_default=text("0"),
        default=0,
        nullable=False,
    )

    # ==========================
    # Machine Metrics
    # ==========================

    cycle_time: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    temperature: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    vibration: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    energy_consumption: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    # ==========================
    # Note
    # ==========================

    note: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    # ==========================
    # Relationship
    # ==========================

    production_order_id: Mapped[int] = mapped_column(
        ForeignKey("production_orders.id"),
        nullable=False,
    )

    machine_id: Mapped[int] = mapped_column(
        ForeignKey("machines.id"),
        nullable=False,
    )

    operator_id: Mapped[int] = mapped_column(
        ForeignKey("operators.id"),
        nullable=False,
    )

    production_order: Mapped["ProductionOrder"] = relationship(
        back_populates="production_logs",
        lazy="selectin",
    )

    machine: Mapped["Machine"] = relationship(
        back_populates="production_logs",
        lazy="selectin",
    )

    operator: Mapped["Operator"] = relationship(
        back_populates="production_logs",
        lazy="selectin",
    )