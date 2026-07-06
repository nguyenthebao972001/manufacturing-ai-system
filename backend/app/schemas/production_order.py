from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.enums.production_order_status import (
    ProductionOrderStatus,
)


class ProductionOrderBase(BaseModel):

    order_code: str
    quantity: int
    produced_quantity: int = 0
    status: ProductionOrderStatus = (
        ProductionOrderStatus.PENDING
    )

    start_time: datetime | None = None
    end_time: datetime | None = None

    product_id: int
    machine_id: int
    operator_id: int


class ProductionOrderCreate(
    ProductionOrderBase,
):
    pass


class ProductionOrderUpdate(BaseModel):

    order_code: str | None = None

    quantity: int | None = None

    produced_quantity: int | None = None

    status: ProductionOrderStatus | None = None

    start_time: datetime | None = None

    end_time: datetime | None = None

    product_id: int | None = None

    machine_id: int | None = None

    operator_id: int | None = None


class ProductionOrderResponse(
    ProductionOrderBase,
):

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int

    uuid: UUID

    created_at: datetime

    updated_at: datetime