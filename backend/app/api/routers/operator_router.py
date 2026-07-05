from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_operator_service
from app.schemas.operator import (
    OperatorCreate,
    OperatorResponse,
    OperatorUpdate,
)
from app.services.operator_service import OperatorService

router = APIRouter(
    prefix="/operators",
    tags=["Operators"],
)


@router.get(
    "",
    response_model=list[OperatorResponse],
)
async def get_operators(
    service: OperatorService = Depends(
        get_operator_service,
    ),
):
    return await service.get_all()

@router.get(
    "/{operator_id}",
    response_model=OperatorResponse,
)
async def get_operator(
    operator_id: int,
    service: OperatorService = Depends(
        get_operator_service,
    ),
):

    operator = await service.get_by_id(
        operator_id,
    )

    if operator is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Operator not found.",
        )

    return operator

@router.post(
    "",
    response_model=OperatorResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_operator(
    data: OperatorCreate,
    service: OperatorService = Depends(
        get_operator_service,
    ),
):
    return await service.create(
        data,
    )

@router.put(
    "/{operator_id}",
    response_model=OperatorResponse,
)
async def update_operator(
    operator_id: int,
    data: OperatorUpdate,
    service: OperatorService = Depends(
        get_operator_service,
    ),
):
    operator = await service.update(
        operator_id,
        data,
    )

    return operator


@router.delete(
    "/{operator_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_operator(
    operator_id: int,
    service: OperatorService = Depends(
        get_operator_service,
    ),
):
    operator = await service.delete(
        operator_id,
    )

    if operator is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Operator not found.",
        )