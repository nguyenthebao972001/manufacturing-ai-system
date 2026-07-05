from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_machine_service
from app.schemas.machine import (
    MachineCreate,
    MachineResponse,
    MachineUpdate,
)
from app.services.machine_service import MachineService

router = APIRouter(
    prefix="/machines",
    tags=["Machines"],
)

@router.get(
    "",
    response_model=list[MachineResponse],
)
async def get_machines(
    service: MachineService = Depends(
        get_machine_service,
    ),
):
    return await service.get_all()

@router.get(
    "/{machine_id}",
    response_model=MachineResponse,
)
async def get_machine(
    machine_id: int,
    service: MachineService = Depends(
        get_machine_service,
    ),
):

    machine = await service.get_by_id(
        machine_id,
    )

    if machine is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Machine not found.",
        )

    return machine

@router.post(
    "",
    response_model=MachineResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_machine(
    data: MachineCreate,
    service: MachineService = Depends(
        get_machine_service,
    ),
):
    return await service.create(
        data,
    )

@router.put(
    "/{machine_id}",
)
async def update_machine(
    machine_id: int,
    data: MachineUpdate,
    service: MachineService = Depends(
        get_machine_service,
    ),
):
    return await service.update(
        machine_id,
        data,
    )
    
@router.delete(
    "/{machine_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_machine(
    machine_id: int,
    service: MachineService = Depends(
        get_machine_service,
    ),
):
    await service.delete(
        machine_id,
    )