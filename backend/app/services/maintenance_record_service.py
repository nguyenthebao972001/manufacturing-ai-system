from app.models.maintenance_record import (
    MaintenanceRecord,
)

from app.repositories.machine_repository import (
    MachineRepository,
)
from app.repositories.maintenance_record_repository import (
    MaintenanceRecordRepository,
)

from app.schemas.maintenance_record import (
    MaintenanceRecordCreate,
    MaintenanceRecordUpdate,
)


class MaintenanceRecordService:

    def __init__(
        self,
        repository: MaintenanceRecordRepository,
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
        maintenance_record_id: int,
    ):
        return await self.repository.get_by_id(
            maintenance_record_id,
        )

    async def create(
        self,
        data: MaintenanceRecordCreate,
    ):

        machine = await self.machine_repository.get_by_id(
            data.machine_id,
        )

        if machine is None:
            raise ValueError(
                "Machine not found.",
            )

        if await self.repository.exists(
            maintenance_code=data.maintenance_code,
        ):
            raise ValueError(
                "Maintenance code already exists.",
            )

        maintenance_record = MaintenanceRecord(
            **data.model_dump(),
        )

        return await self.repository.create(
            maintenance_record,
        )

    async def update(
        self,
        maintenance_record_id: int,
        data: MaintenanceRecordUpdate,
    ):

        maintenance_record = (
            await self.repository.get_by_id(
                maintenance_record_id,
            )
        )

        if maintenance_record is None:
            raise ValueError(
                "Maintenance record not found.",
            )

        update_data = data.model_dump(
            exclude_unset=True,
        )

        if (
            "maintenance_code"
            in update_data
        ):

            if await self.repository.exists_excluding_id(
                maintenance_record_id,
                maintenance_code=update_data[
                    "maintenance_code"
                ],
            ):
                raise ValueError(
                    "Maintenance code already exists.",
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
            maintenance_record,
            update_data,
        )

    async def delete(
        self,
        maintenance_record_id: int,
    ):

        maintenance_record = (
            await self.repository.get_by_id(
                maintenance_record_id,
            )
        )

        if maintenance_record is None:
            raise ValueError(
                "Maintenance record not found.",
            )

        await self.repository.delete(
            maintenance_record,
        )

        return maintenance_record