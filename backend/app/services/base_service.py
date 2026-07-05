from typing import Generic, TypeVar

from app.core.base import Base
from app.repositories.base_repository import BaseRepository
from app.exceptions.duplicate_exception import DuplicateException


ModelType = TypeVar(
    "ModelType",
    bound=Base,
)


class BaseService(Generic[ModelType]):

    def __init__(
        self,
        repository: BaseRepository[ModelType],
    ):
        self.repository = repository

    async def get_all(self) -> list[ModelType]:
        return await self.repository.get_all()

    async def get_by_id(
        self,
        obj_id: int,
    ) -> ModelType | None:
        return await self.repository.get_by_id(
            obj_id,
        )

    async def delete(
        self,
        obj_id: int,
    ) -> ModelType | None:

        obj = await self.repository.get_by_id(
            obj_id,
        )

        if obj is None:
            return None

        await self.repository.delete(
            obj,
        )

        return obj

    async def ensure_unique(
        self,
        message: str,
        **filters,
    ) -> None:

        exists = await self.repository.exists(
            **filters,
        )

        if exists:
            raise DuplicateException(
                message,
            )

    async def ensure_unique_for_update(
        self,
        obj_id: int,
        message: str,
        **filters,
    ) -> None:

        exists = await self.repository.exists_excluding_id(
            obj_id,
            **filters,
        )

        if exists:
            raise DuplicateException(
                message,
            )