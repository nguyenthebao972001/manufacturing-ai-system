from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class MachineSensorDataBase(BaseModel):

    temperature: float

    vibration: float

    current: float

    voltage: float

    pressure: float

    energy_consumption: float

    recorded_at: datetime

    machine_id: int


class MachineSensorDataCreate(
    MachineSensorDataBase,
):
    pass


class MachineSensorDataUpdate(BaseModel):

    temperature: float | None = None

    vibration: float | None = None

    current: float | None = None

    voltage: float | None = None

    pressure: float | None = None

    energy_consumption: float | None = None

    recorded_at: datetime | None = None

    machine_id: int | None = None


class MachineSensorDataResponse(
    MachineSensorDataBase,
):

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int

    uuid: UUID

    created_at: datetime

    updated_at: datetime