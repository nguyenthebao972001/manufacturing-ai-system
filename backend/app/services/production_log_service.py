from app.repositories.machine_repository import (
    MachineRepository,
)
from app.repositories.operator_repository import (
    OperatorRepository,
)
from app.repositories.production_log_repository import (
    ProductionLogRepository,
)
from app.repositories.production_order_repository import (
    ProductionOrderRepository,
)

from app.schemas.production_log import (
    ProductionLogCreate,
    ProductionLogUpdate,
)

from app.models.production_log import (
    ProductionLog,
)


class ProductionLogService:

    def __init__(
        self,
        repository: ProductionLogRepository,
        production_order_repository: ProductionOrderRepository,
        machine_repository: MachineRepository,
        operator_repository: OperatorRepository,
    ):
        self.repository = repository
        self.production_order_repository = (
            production_order_repository
        )
        self.machine_repository = machine_repository
        self.operator_repository = operator_repository

    async def get_all(
        self,
    ):
        return await self.repository.get_all()

    async def get_by_id(
        self,
        production_log_id: int,
    ):
        return await self.repository.get_by_id(
            production_log_id,
        )

    async def create(
        self,
        data: ProductionLogCreate,
    ):

        production_order = (
            await self.production_order_repository.get_by_id(
                data.production_order_id,
            )
        )

        if production_order is None:
            raise ValueError(
                "Production order not found.",
            )

        machine = await self.machine_repository.get_by_id(
            data.machine_id,
        )

        if machine is None:
            raise ValueError(
                "Machine not found.",
            )

        operator = await self.operator_repository.get_by_id(
            data.operator_id,
        )

        if operator is None:
            raise ValueError(
                "Operator not found.",
            )

        if (
            data.good_quantity
            + data.defect_quantity
            != data.produced_quantity
        ):
            raise ValueError(
                "Good quantity + defect quantity must equal produced quantity.",
            )

        production_log = ProductionLog(
            **data.model_dump(),
        )

        return await self.repository.create(
            production_log,
        )

    async def update(
        self,
        production_log_id: int,
        data: ProductionLogUpdate,
    ):

        production_log = await self.repository.get_by_id(
            production_log_id,
        )

        if production_log is None:
            raise ValueError(
                "Production log not found.",
            )

        update_data = data.model_dump(
            exclude_unset=True,
        )

        if "production_order_id" in update_data:

            production_order = (
                await self.production_order_repository.get_by_id(
                    update_data["production_order_id"],
                )
            )

            if production_order is None:
                raise ValueError(
                    "Production order not found.",
                )

        if "machine_id" in update_data:

            machine = await self.machine_repository.get_by_id(
                update_data["machine_id"],
            )

            if machine is None:
                raise ValueError(
                    "Machine not found.",
                )

        if "operator_id" in update_data:

            operator = await self.operator_repository.get_by_id(
                update_data["operator_id"],
            )

            if operator is None:
                raise ValueError(
                    "Operator not found.",
                )

        produced_quantity = update_data.get(
            "produced_quantity",
            production_log.produced_quantity,
        )

        good_quantity = update_data.get(
            "good_quantity",
            production_log.good_quantity,
        )

        defect_quantity = update_data.get(
            "defect_quantity",
            production_log.defect_quantity,
        )

        if (
            good_quantity
            + defect_quantity
            != produced_quantity
        ):
            raise ValueError(
                "Good quantity + defect quantity must equal produced quantity.",
            )

        for key, value in update_data.items():
            setattr(
                production_log,
                key,
                value,
            )

        return await self.repository.update(
            production_log,
        )

    async def delete(
        self,
        production_log_id: int,
    ):

        production_log = await self.repository.get_by_id(
            production_log_id,
        )

        if production_log is None:
            raise ValueError(
                "Production log not found.",
            )

        await self.repository.delete(
            production_log,
        )

        return production_log