from app.models.machine_sensor_data import (
    MachineSensorData,
)

from app.repositories.machine_repository import (
    MachineRepository,
)

from app.repositories.machine_sensor_data_repository import (
    MachineSensorDataRepository,
)

from app.schemas.machine_sensor_data import (
    MachineSensorDataCreate,
    MachineSensorDataUpdate,
)


class MachineSensorDataService:

    def __init__(
        self,
        repository: MachineSensorDataRepository,
        machine_repository: MachineRepository,
    ):
        self.repository = repository
        self.machine_repository = machine_repository

    async def get_all(
        self,
    ):
        return await self.repository.get_all()

    async def get_by_id(
        self,
        sensor_data_id: int,
    ):
        return await self.repository.get_by_id(
            sensor_data_id,
        )

    async def create(
        self,
        data: MachineSensorDataCreate,
    ):

        machine = await self.machine_repository.get_by_id(
            data.machine_id,
        )

        if machine is None:
            raise ValueError(
                "Machine not found.",
            )

        sensor_data = MachineSensorData(
            **data.model_dump(),
        )

        return await self.repository.create(
            sensor_data,
        )

    async def update(
        self,
        sensor_data_id: int,
        data: MachineSensorDataUpdate,
    ):

        sensor_data = await self.repository.get_by_id(
            sensor_data_id,
        )

        if sensor_data is None:
            raise ValueError(
                "Machine sensor data not found.",
            )

        update_data = data.model_dump(
            exclude_unset=True,
        )

        if "machine_id" in update_data:

            machine = await self.machine_repository.get_by_id(
                update_data["machine_id"],
            )

            if machine is None:
                raise ValueError(
                    "Machine not found.",
                )

        return await self.repository.update(
            sensor_data,
            update_data,
        )

    async def delete(
        self,
        sensor_data_id: int,
    ):

        sensor_data = await self.repository.get_by_id(
            sensor_data_id,
        )

        if sensor_data is None:
            raise ValueError(
                "Machine sensor data not found.",
            )

        await self.repository.delete(
            sensor_data,
        )

        return sensor_data