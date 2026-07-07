from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)

from app.api.deps import (
    get_machine_sensor_data_service,
)

from app.schemas.machine_sensor_data import (
    MachineSensorDataCreate,
    MachineSensorDataResponse,
    MachineSensorDataUpdate,
)

from app.services.machine_sensor_data_service import (
    MachineSensorDataService,
)

router = APIRouter(
    prefix="/machine-sensor-data",
    tags=["Machine Sensor Data"],
)


@router.get(
    "",
    response_model=list[MachineSensorDataResponse],
)
async def get_machine_sensor_data_list(
    service: MachineSensorDataService = Depends(
        get_machine_sensor_data_service,
    ),
):
    return await service.get_all()


@router.get(
    "/{sensor_data_id}",
    response_model=MachineSensorDataResponse,
)
async def get_machine_sensor_data(
    sensor_data_id: int,
    service: MachineSensorDataService = Depends(
        get_machine_sensor_data_service,
    ),
):
    sensor_data = await service.get_by_id(
        sensor_data_id,
    )

    if sensor_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Machine sensor data not found.",
        )

    return sensor_data


@router.post(
    "",
    response_model=MachineSensorDataResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_machine_sensor_data(
    data: MachineSensorDataCreate,
    service: MachineSensorDataService = Depends(
        get_machine_sensor_data_service,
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
    "/{sensor_data_id}",
    response_model=MachineSensorDataResponse,
)
async def update_machine_sensor_data(
    sensor_data_id: int,
    data: MachineSensorDataUpdate,
    service: MachineSensorDataService = Depends(
        get_machine_sensor_data_service,
    ),
):
    try:
        return await service.update(
            sensor_data_id,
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
    "/{sensor_data_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_machine_sensor_data(
    sensor_data_id: int,
    service: MachineSensorDataService = Depends(
        get_machine_sensor_data_service,
    ),
):
    try:
        await service.delete(
            sensor_data_id,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND
            if "not found" in str(e).lower()
            else status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )