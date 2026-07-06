from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)

from app.api.deps import (
    get_maintenance_record_service,
)

from app.schemas.maintenance_record import (
    MaintenanceRecordCreate,
    MaintenanceRecordResponse,
    MaintenanceRecordUpdate,
)

from app.services.maintenance_record_service import (
    MaintenanceRecordService,
)

router = APIRouter(
    prefix="/maintenance-records",
    tags=["Maintenance Records"],
)


@router.get(
    "",
    response_model=list[MaintenanceRecordResponse],
)
async def get_maintenance_records(
    service: MaintenanceRecordService = Depends(
        get_maintenance_record_service,
    ),
):
    return await service.get_all()


@router.get(
    "/{maintenance_record_id}",
    response_model=MaintenanceRecordResponse,
)
async def get_maintenance_record(
    maintenance_record_id: int,
    service: MaintenanceRecordService = Depends(
        get_maintenance_record_service,
    ),
):
    maintenance_record = await service.get_by_id(
        maintenance_record_id,
    )

    if maintenance_record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Maintenance record not found.",
        )

    return maintenance_record


@router.post(
    "",
    response_model=MaintenanceRecordResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_maintenance_record(
    data: MaintenanceRecordCreate,
    service: MaintenanceRecordService = Depends(
        get_maintenance_record_service,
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
    "/{maintenance_record_id}",
    response_model=MaintenanceRecordResponse,
)
async def update_maintenance_record(
    maintenance_record_id: int,
    data: MaintenanceRecordUpdate,
    service: MaintenanceRecordService = Depends(
        get_maintenance_record_service,
    ),
):
    try:
        return await service.update(
            maintenance_record_id,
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
    "/{maintenance_record_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_maintenance_record(
    maintenance_record_id: int,
    service: MaintenanceRecordService = Depends(
        get_maintenance_record_service,
    ),
):
    try:
        await service.delete(
            maintenance_record_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND
            if "not found" in str(e).lower()
            else status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )