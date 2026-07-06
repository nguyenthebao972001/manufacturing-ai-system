from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)

from app.api.deps import (
    get_production_log_service,
)

from app.schemas.production_log import (
    ProductionLogCreate,
    ProductionLogResponse,
    ProductionLogUpdate,
)

from app.services.production_log_service import (
    ProductionLogService,
)

router = APIRouter(
    prefix="/production-logs",
    tags=["Production Logs"],
)


@router.get(
    "",
    response_model=list[ProductionLogResponse],
)
async def get_production_logs(
    service: ProductionLogService = Depends(
        get_production_log_service,
    ),
):
    return await service.get_all()


@router.get(
    "/{production_log_id}",
    response_model=ProductionLogResponse,
)
async def get_production_log(
    production_log_id: int,
    service: ProductionLogService = Depends(
        get_production_log_service,
    ),
):
    production_log = await service.get_by_id(
        production_log_id,
    )

    if production_log is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Production log not found.",
        )

    return production_log


@router.post(
    "",
    response_model=ProductionLogResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_production_log(
    data: ProductionLogCreate,
    service: ProductionLogService = Depends(
        get_production_log_service,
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
    "/{production_log_id}",
    response_model=ProductionLogResponse,
)
async def update_production_log(
    production_log_id: int,
    data: ProductionLogUpdate,
    service: ProductionLogService = Depends(
        get_production_log_service,
    ),
):
    try:
        return await service.update(
            production_log_id,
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
    "/{production_log_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_production_log(
    production_log_id: int,
    service: ProductionLogService = Depends(
        get_production_log_service,
    ),
):
    try:
        await service.delete(
            production_log_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND
            if "not found" in str(e).lower()
            else status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )