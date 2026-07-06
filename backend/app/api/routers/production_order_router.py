from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)

from app.api.deps import (
    get_production_order_service,
)
from app.schemas.production_order import (
    ProductionOrderCreate,
    ProductionOrderResponse,
    ProductionOrderUpdate,
)
from app.services.production_order_service import (
    ProductionOrderService,
)

router = APIRouter(
    prefix="/production-orders",
    tags=["Production Orders"],
)


@router.get(
    "",
    response_model=list[ProductionOrderResponse],
)
async def get_production_orders(
    service: ProductionOrderService = Depends(
        get_production_order_service,
    ),
):
    return await service.get_all()


@router.get(
    "/{production_order_id}",
    response_model=ProductionOrderResponse,
)
async def get_production_order(
    production_order_id: int,
    service: ProductionOrderService = Depends(
        get_production_order_service,
    ),
):
    production_order = await service.get_by_id(
        production_order_id,
    )

    if production_order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Production order not found.",
        )

    return production_order


@router.post(
    "",
    response_model=ProductionOrderResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_production_order(
    data: ProductionOrderCreate,
    service: ProductionOrderService = Depends(
        get_production_order_service,
    ),
):
    try:
        return await service.create(
            data,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND
            if "not found" in str(e).lower()
            else status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.put(
    "/{production_order_id}",
    response_model=ProductionOrderResponse,
)
async def update_production_order(
    production_order_id: int,
    data: ProductionOrderUpdate,
    service: ProductionOrderService = Depends(
        get_production_order_service,
    ),
):
    try:
        return await service.update(
            production_order_id,
            data,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND
            if "not found" in str(e).lower()
            else status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.delete(
    "/{production_order_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_production_order(
    production_order_id: int,
    service: ProductionOrderService = Depends(
        get_production_order_service,
    ),
):
    try:
        await service.delete(
            production_order_id,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND
            if "not found" in str(e).lower()
            else status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )