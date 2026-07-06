from sqlalchemy.ext.asyncio import AsyncSession

from app.models.production_order import (
    ProductionOrder,
)
from app.repositories.base_repository import (
    BaseRepository,
)


class ProductionOrderRepository(
    BaseRepository[ProductionOrder],
):

    def __init__(
        self,
        session: AsyncSession,
    ):
        super().__init__(
            ProductionOrder,
            session,
        )