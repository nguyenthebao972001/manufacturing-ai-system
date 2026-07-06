from datetime import date
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import (
    Date,
    Enum,
    Float,
    ForeignKey,
    String,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.core.base_model import BaseModel
from app.enums.maintenance_status import (
    MaintenanceStatus,
)
from app.enums.maintenance_type import (
    MaintenanceType,
)

if TYPE_CHECKING:
    from app.models.machine import Machine


class MaintenanceRecord(BaseModel):
    __tablename__ = "maintenance_records"

    # ==========================
    # Identity
    # ==========================

    uuid: Mapped[UUID] = mapped_column(
        default=uuid4,
        unique=True,
        nullable=False,
    )

    maintenance_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    # ==========================
    # Maintenance
    # ==========================

    maintenance_type: Mapped[
        MaintenanceType
    ] = mapped_column(
        Enum(
            MaintenanceType,
            name="maintenance_type_enum",
        ),
        nullable=False,
    )

    status: Mapped[
        MaintenanceStatus
    ] = mapped_column(
        Enum(
            MaintenanceStatus,
            name="maintenance_status_enum",
        ),
        default=MaintenanceStatus.PENDING,
        nullable=False,
    )

    description: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    cost: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    maintenance_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    technician: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    # ==========================
    # Relationship
    # ==========================

    machine_id: Mapped[int] = mapped_column(
        ForeignKey("machines.id"),
        nullable=False,
    )

    machine: Mapped["Machine"] = relationship(
        back_populates="maintenance_records",
    )