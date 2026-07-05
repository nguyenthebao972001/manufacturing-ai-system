from app.exceptions.duplicate_exception import DuplicateException
from app.exceptions.not_found_exception import NotFoundException
from app.models.factory import Factory
from app.repositories.company_repository import CompanyRepository
from app.repositories.factory_repository import FactoryRepository
from app.schemas.factory import FactoryCreate, FactoryUpdate
from app.services.base_service import BaseService


class FactoryService(BaseService[Factory]):

    def __init__(
        self,
        repository: FactoryRepository,
        company_repository: CompanyRepository,
    ):
        super().__init__(repository)
        self.company_repository = company_repository

    async def create(
        self,
        data: FactoryCreate,
    ) -> Factory:

        company = await self.company_repository.get_by_id(
            data.company_id,
        )

        if company is None:
            raise NotFoundException(
                "Company not found.",
            )

        exists = await self.repository.exists(
            code=data.code,
        )

        if exists:
            raise DuplicateException(
                "Factory code already exists.",
            )

        factory = Factory(
            code=data.code,
            name=data.name,
            address=data.address,
            company_id=data.company_id,
        )

        return await self.repository.create(
            factory,
        )

    async def update(
        self,
        factory_id: int,
        data: FactoryUpdate,
    ) -> Factory:

        factory = await self.repository.get_by_id(
            factory_id,
        )

        if factory is None:
            raise NotFoundException(
                "Factory not found.",
            )

        if data.code is not None:

            code_exists = await self.repository.exists_excluding_id(
                factory.id,
                code=data.code,
            )

            if code_exists:
                raise DuplicateException(
                    "Factory code already exists.",
                )

        if data.company_id is not None:

            company = await self.company_repository.get_by_id(
                data.company_id,
            )

            if company is None:
                raise NotFoundException(
                    "Company not found.",
                )

        update_data = data.model_dump(
            exclude_unset=True,
        )

        for field, value in update_data.items():
            setattr(
                factory,
                field,
                value,
            )

        return await self.repository.update(
            factory,
        )