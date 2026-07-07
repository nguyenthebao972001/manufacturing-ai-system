from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import (
    DateTime,
    Float,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.core.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.machine import Machine


class MachineSensorData(BaseModel):
    __tablename__ = "machine_sensor_data"

    # ==========================
    # Identity
    # ==========================

    uuid: Mapped[UUID] = mapped_column(
        default=uuid4,
        unique=True,
        nullable=False,
    )

    # ==========================
    # Sensor Data
    # ==========================

    temperature: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    vibration: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    current: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    voltage: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    pressure: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    energy_consumption: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    # ==========================
    # Timestamp
    # ==========================

    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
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
        back_populates="sensor_data",
    )