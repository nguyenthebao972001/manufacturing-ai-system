from sqlalchemy.ext.asyncio import AsyncSession

from app.models.production_log import (
    ProductionLog,
)
from app.repositories.base_repository import (
    BaseRepository,
)


class ProductionLogRepository(
    BaseRepository[ProductionLog],
):

    def __init__(
        self,
        session: AsyncSession,
    ):
        super().__init__(
            ProductionLog,
            session,
        )