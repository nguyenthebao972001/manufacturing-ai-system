from sqlalchemy.ext.asyncio import AsyncSession

from app.models.machine import Machine
from app.repositories.base_repository import BaseRepository


class MachineRepository(BaseRepository[Machine]):

    def __init__(
        self,
        session: AsyncSession,
    ):
        super().__init__(
            Machine,
            session,
        )