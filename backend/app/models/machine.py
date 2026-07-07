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
from app.enums.machine_status import MachineStatus
from app.enums.machine_type import MachineType

if TYPE_CHECKING:
    from app.models.factory import Factory
    from app.models.production_log import ProductionLog
    from app.models.maintenance_record import (
        MaintenanceRecord,
    )
    from app.models.machine_sensor_data import (
        MachineSensorData,
    )


class Machine(BaseModel):
    __tablename__ = "machines"

    # ==========================
    # Identity
    # ==========================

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

    # ==========================
    # Classification
    # ==========================

    machine_type: Mapped[MachineType] = mapped_column(
        Enum(
            MachineType,
            name="machine_type_enum",
        ),
        nullable=False,
    )
    manufacturer: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    model: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    serial_number: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    # ==========================
    # Operation
    # ==========================

    status: Mapped[MachineStatus] = mapped_column(
        Enum(
            MachineStatus,
            name="machine_status_enum",
        ),
        default=MachineStatus.IDLE,
        nullable=False,
    )
    # ==========================
    # Lifecycle
    # ==========================

    purchase_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    installation_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )
    
    # ==========================
    # Relationship
    # ==========================

    factory_id: Mapped[int] = mapped_column(
        ForeignKey("factories.id"),
        nullable=False,
    )

    factory: Mapped["Factory"] = relationship(
        back_populates="machines",
        lazy="selectin",
    )

    production_logs: Mapped[list["ProductionLog"]] = relationship(
        back_populates="machine",
        lazy="selectin",
    )

    maintenance_records: Mapped[
        list["MaintenanceRecord"]
    ] = relationship(
        back_populates="machine",
        lazy="selectin",
    )

    sensor_data: Mapped[
        list["MachineSensorData"]
    ] = relationship(
        back_populates="machine",
    )