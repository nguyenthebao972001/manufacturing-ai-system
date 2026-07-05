from datetime import date

from app.enums.machine_status import MachineStatus
from app.enums.machine_type import MachineType

from app.schemas.base import (
    BaseSchema,
    EntitySchema,
    TimestampSchema,
)


class MachineBase(BaseSchema):
    code: str
    name: str

    machine_type: MachineType
    manufacturer: str
    model: str
    serial_number: str

    status: MachineStatus

    purchase_date: date
    installation_date: date | None = None

    factory_id: int


class MachineCreate(MachineBase):
    pass


class MachineUpdate(BaseSchema):
    code: str | None = None
    name: str | None = None

    machine_type: MachineType | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = None

    status: MachineStatus | None = None

    purchase_date: date | None = None
    installation_date: date | None = None

    factory_id: int | None = None


class MachineResponse(
    MachineBase,
    EntitySchema,
    TimestampSchema,
):
    pass