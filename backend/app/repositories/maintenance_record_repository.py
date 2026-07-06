from sqlalchemy.ext.asyncio import AsyncSession

from app.models.maintenance_record import (
    MaintenanceRecord,
)
from app.repositories.base_repository import (
    BaseRepository,
)


class MaintenanceRecordRepository(
    BaseRepository[MaintenanceRecord],
):

    def __init__(
        self,
        session: AsyncSession,
    ):
        super().__init__(
            MaintenanceRecord,
            session,
        )