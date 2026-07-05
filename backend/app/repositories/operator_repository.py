from sqlalchemy.ext.asyncio import AsyncSession

from app.models.operator import Operator
from app.repositories.base_repository import BaseRepository


class OperatorRepository(
    BaseRepository[Operator],
):

    def __init__(
        self,
        session: AsyncSession,
    ):
        super().__init__(
            Operator,
            session,
        )