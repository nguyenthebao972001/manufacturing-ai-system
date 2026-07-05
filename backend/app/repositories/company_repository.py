from sqlalchemy.ext.asyncio import AsyncSession

from app.models.company import Company
from app.repositories.base_repository import BaseRepository


class CompanyRepository(
    BaseRepository[Company]
):

    def __init__(
        self,
        session: AsyncSession,
    ):
        super().__init__(
            Company,
            session,
        )