from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.enums.operator_position import OperatorPosition
from app.enums.operator_status import OperatorStatus


class OperatorBase(BaseModel):
    employee_code: str
    full_name: str
    email: str
    phone: str
    position: OperatorPosition
    status: OperatorStatus
    hire_date: date
    factory_id: int


class OperatorCreate(OperatorBase):
    pass


class OperatorUpdate(BaseModel):
    employee_code: str | None = None
    full_name: str | None = None
    email: str | None = None
    phone: str | None = None
    position: OperatorPosition | None = None
    status: OperatorStatus | None = None
    hire_date: date | None = None
    factory_id: int | None = None


class OperatorResponse(OperatorBase):
    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int
    uuid: UUID
    created_at: datetime
    updated_at: datetime