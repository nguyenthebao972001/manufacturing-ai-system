from app.repositories.machine_repository import MachineRepository
from app.repositories.operator_repository import OperatorRepository
from app.repositories.product_repository import ProductRepository
from app.models.production_order import ProductionOrder
from app.repositories.production_order_repository import (
    ProductionOrderRepository,
)

from app.schemas.production_order import (
    ProductionOrderCreate,
    ProductionOrderUpdate,
)


class ProductionOrderService:

    def __init__(
        self,
        repository: ProductionOrderRepository,
        product_repository: ProductRepository,
        machine_repository: MachineRepository,
        operator_repository: OperatorRepository,
    ):
        self.repository = repository
        self.product_repository = product_repository
        self.machine_repository = machine_repository
        self.operator_repository = operator_repository

    async def get_all(self):
        return await self.repository.get_all()

    async def get_by_id(
        self,
        production_order_id: int,
    ):
        return await self.repository.get_by_id(
            production_order_id,
        )

    async def create(
        self,
        data: ProductionOrderCreate,
    ):

        product = await self.product_repository.get_by_id(
            data.product_id,
        )

        if product is None:
            raise ValueError(
                "Product not found.",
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

        production_order = ProductionOrder(
            **data.model_dump(),
        )

        return await self.repository.create(
            production_order,
        )

    async def update(
        self,
        production_order_id: int,
        data: ProductionOrderUpdate,
    ):

        production_order = await self.repository.get_by_id(
            production_order_id,
        )

        if production_order is None:
            raise ValueError(
                "Production order not found.",
            )

        update_data = data.model_dump(
            exclude_unset=True,
        )

        if "product_id" in update_data:

            product = await self.product_repository.get_by_id(
                update_data["product_id"],
            )

            if product is None:
                raise ValueError(
                    "Product not found.",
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

        return await self.repository.update(
            production_order,
            update_data,
        )

    async def delete(
        self,
        production_order_id: int,
    ):

        production_order = await self.repository.get_by_id(
            production_order_id,
        )

        if production_order is None:
            raise ValueError(
                "Production order not found.",
            )

        await self.repository.delete(
            production_order,
        )

        return production_order