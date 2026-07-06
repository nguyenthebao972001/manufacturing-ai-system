from datetime import (
    date,
    datetime,
)
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.enums.maintenance_status import (
    MaintenanceStatus,
)
from app.enums.maintenance_type import (
    MaintenanceType,
)


class MaintenanceRecordBase(BaseModel):

    maintenance_code: str

    maintenance_type: MaintenanceType

    status: MaintenanceStatus = (
        MaintenanceStatus.PENDING
    )

    description: str

    cost: float

    maintenance_date: date

    technician: str

    machine_id: int


class MaintenanceRecordCreate(
    MaintenanceRecordBase,
):
    pass


class MaintenanceRecordUpdate(BaseModel):

    maintenance_code: str | None = None

    maintenance_type: MaintenanceType | None = None

    status: MaintenanceStatus | None = None

    description: str | None = None

    cost: float | None = None

    maintenance_date: date | None = None

    technician: str | None = None

    machine_id: int | None = None


class MaintenanceRecordResponse(
    MaintenanceRecordBase,
):

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int

    uuid: UUID

    created_at: datetime

    updated_at: datetime