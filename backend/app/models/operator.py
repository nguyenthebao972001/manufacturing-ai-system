from datetime import date
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import (
    Date,
    Enum,
    ForeignKey,
    String,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.core.base_model import BaseModel
from app.enums.operator_position import OperatorPosition
from app.enums.operator_status import OperatorStatus

if TYPE_CHECKING:
    from app.models.factory import Factory
    from app.models.production_log import ProductionLog


class Operator(BaseModel):
    __tablename__ = "operators"

    # ==========================
    # Identity
    # ==========================

    uuid: Mapped[UUID] = mapped_column(
        default=uuid4,
        unique=True,
        nullable=False,
    )

    employee_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    full_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    # ==========================
    # Contact
    # ==========================

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    phone: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
    )

    # ==========================
    # Employment
    # ==========================

    position: Mapped[OperatorPosition] = mapped_column(
        Enum(
            OperatorPosition,
            name="operator_position_enum",
        ),
        nullable=False,
    )

    status: Mapped[OperatorStatus] = mapped_column(
        Enum(
            OperatorStatus,
            name="operator_status_enum",
        ),
        default=OperatorStatus.ACTIVE,
        nullable=False,
    )

    hire_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    # ==========================
    # Relationship
    # ==========================

    factory_id: Mapped[int] = mapped_column(
        ForeignKey("factories.id"),
        nullable=False,
    )

    factory: Mapped["Factory"] = relationship(
        back_populates="operators",
        lazy="selectin",
    )

    production_logs: Mapped[list["ProductionLog"]] = relationship(
        back_populates="operator",
        lazy="selectin",
    )