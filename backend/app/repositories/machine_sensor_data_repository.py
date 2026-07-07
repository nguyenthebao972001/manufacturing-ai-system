from sqlalchemy.ext.asyncio import AsyncSession

from app.models.machine_sensor_data import (
    MachineSensorData,
)

from app.repositories.base_repository import (
    BaseRepository,
)


class MachineSensorDataRepository(
    BaseRepository[MachineSensorData],
):

    def __init__(
        self,
        session: AsyncSession,
    ):
        super().__init__(
            MachineSensorData,
            session,
        )