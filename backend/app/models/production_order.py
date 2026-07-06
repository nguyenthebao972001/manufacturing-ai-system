from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import (
    DateTime,
    Enum,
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
from app.enums.production_order_status import (
    ProductionOrderStatus,
)

if TYPE_CHECKING:
    from app.models.machine import Machine
    from app.models.operator import Operator
    from app.models.product import Product
    from app.models.production_log import ProductionLog


class ProductionOrder(BaseModel):
    __tablename__ = "production_orders"

    # ==========================
    # Identity
    # ==========================

    uuid: Mapped[UUID] = mapped_column(
        default=uuid4,
        unique=True,
        nullable=False,
    )

    order_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    # ==========================
    # Production
    # ==========================

    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    produced_quantity: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default=text("0"),
        nullable=False,
    )

    status: Mapped[ProductionOrderStatus] = mapped_column(
        Enum(
            ProductionOrderStatus,
            name="production_order_status_enum",
        ),
        default=ProductionOrderStatus.PENDING,
        nullable=False,
    )

    # ==========================
    # Schedule
    # ==========================

    start_time: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    end_time: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    # ==========================
    # Relationship
    # ==========================

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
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

    product: Mapped["Product"] = relationship(
        lazy="selectin",
    )

    machine: Mapped["Machine"] = relationship(
        lazy="selectin",
    )

    operator: Mapped["Operator"] = relationship(
        lazy="selectin",
    )

    production_logs: Mapped[list["ProductionLog"]] = relationship(
        back_populates="production_order",
        lazy="selectin",
    )