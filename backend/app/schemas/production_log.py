from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ProductionLogBase(BaseModel):

    # ==========================
    # Production Result
    # ==========================

    produced_quantity: int

    good_quantity: int

    defect_quantity: int = 0

    # ==========================
    # Machine Metrics
    # ==========================

    cycle_time: float

    temperature: float

    vibration: float

    energy_consumption: float

    # ==========================
    # Note
    # ==========================

    note: str | None = None

    # ==========================
    # Relationship
    # ==========================

    production_order_id: int

    machine_id: int

    operator_id: int


class ProductionLogCreate(
    ProductionLogBase,
):
    pass


class ProductionLogUpdate(BaseModel):

    produced_quantity: int | None = None

    good_quantity: int | None = None

    defect_quantity: int | None = None

    cycle_time: float | None = None

    temperature: float | None = None

    vibration: float | None = None

    energy_consumption: float | None = None

    note: str | None = None

    production_order_id: int | None = None

    machine_id: int | None = None

    operator_id: int | None = None


class ProductionLogResponse(
    ProductionLogBase,
):

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int

    uuid: UUID

    created_at: datetime

    updated_at: datetime