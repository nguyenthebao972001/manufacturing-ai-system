from sqlalchemy.ext.asyncio import AsyncSession

from app.models.factory import Factory
from app.repositories.base_repository import BaseRepository


class FactoryRepository(BaseRepository[Factory]):

    def __init__(
        self,
        session: AsyncSession,
    ):
        super().__init__(
            Factory,
            session,
        )