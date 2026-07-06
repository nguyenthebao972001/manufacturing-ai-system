from typing import Generic, Type, TypeVar

from sqlalchemy import and_, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.base import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):

    def __init__(
        self,
        model: Type[ModelType],
        session: AsyncSession,
    ):
        self.model = model
        self.session = session

    async def get_by_id(
        self,
        id: int,
    ) -> ModelType | None:

        result = await self.session.execute(
            select(self.model).where(
                self.model.id == id
            )
        )

        return result.scalar_one_or_none()

    async def get_all(
        self,
    ) -> list[ModelType]:

        result = await self.session.execute(
            select(self.model)
        )

        return list(result.scalars().all())

    async def create(
        self,
        obj: ModelType,
    ) -> ModelType:

        self.session.add(obj)

        await self.session.commit()

        await self.session.refresh(obj)

        return obj

    async def update(
        self,
        obj: ModelType,
        update_data: dict,
    ) -> ModelType:

        for key, value in update_data.items():
            setattr(
                obj,
                key,
                value,
            )

        await self.session.commit()

        await self.session.refresh(obj)

        return obj

    async def delete(
        self,
        obj: ModelType,
    ) -> None:

        await self.session.delete(obj)

        await self.session.commit()

    async def exists(
        self,
        **filters,
    ) -> bool:

        stmt = select(self.model)

        for key, value in filters.items():
            stmt = stmt.where(
                getattr(self.model, key) == value
            )

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none() is not None

    async def exists_excluding_id(
        self,
        object_id: int,
        **filters,
    ) -> bool:

        stmt = select(self.model)

        conditions = [
            self.model.id != object_id,
        ]

        for key, value in filters.items():
            conditions.append(
                getattr(self.model, key) == value,
            )

        stmt = stmt.where(
            and_(*conditions),
        )

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none() is not None

    async def count(
        self,
    ) -> int:

        result = await self.session.execute(
            select(func.count()).select_from(
                self.model
            )
        )

        return result.scalar_one()