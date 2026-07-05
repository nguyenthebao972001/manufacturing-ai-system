from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_factory_service
from app.schemas.factory import (
    FactoryCreate,
    FactoryUpdate,
    FactoryResponse,
)
from app.services.factory_service import FactoryService

router = APIRouter(
    prefix="/factories",
    tags=["Factories"],
)


@router.get(
    "/",
    response_model=list[FactoryResponse],
)
async def get_factories(
    service: FactoryService = Depends(
        get_factory_service,
    ),
):
    return await service.get_all()


@router.get(
    "/{factory_id}",
    response_model=FactoryResponse,
)
async def get_factory(
    factory_id: int,
    service: FactoryService = Depends(
        get_factory_service,
    ),
):
    factory = await service.get_by_id(factory_id)

    if factory is None:
        raise HTTPException(
            status_code=404,
            detail="Factory not found.",
        )

    return factory


@router.post(
    "/",
    response_model=FactoryResponse,
)
async def create_factory(
    data: FactoryCreate,
    service: FactoryService = Depends(
        get_factory_service,
    ),
):
    return await service.create(data)


@router.put(
    "/{factory_id}",
    response_model=FactoryResponse,
)
async def update_factory(
    factory_id: int,
    data: FactoryUpdate,
    service: FactoryService = Depends(
        get_factory_service,
    ),
):
    factory = await service.update(
        factory_id,
        data,
    )

    if factory is None:
        raise HTTPException(
            status_code=404,
            detail="Factory not found.",
        )

    return factory


@router.delete(
    "/{factory_id}",
    status_code=204,
)
async def delete_factory(
    factory_id: int,
    service: FactoryService = Depends(
        get_factory_service,
    ),
):
    deleted = await service.delete(factory_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Factory not found.",
        )