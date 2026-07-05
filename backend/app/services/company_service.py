from app.exceptions.duplicate_exception import DuplicateException
from app.exceptions.not_found_exception import NotFoundException
from app.models.company import Company
from app.repositories.company_repository import CompanyRepository
from app.schemas.company import CompanyCreate, CompanyUpdate
from app.services.base_service import BaseService


class CompanyService(BaseService[Company]):

    def __init__(
        self,
        repository: CompanyRepository,
    ):
        super().__init__(repository)

    async def create(
        self,
        data: CompanyCreate,
    ) -> Company:

        exists = await self.repository.exists(
            code=data.code,
        )

        if exists:
            raise DuplicateException(
                "Company code already exists.",
            )

        company = Company(
            code=data.code,
            name=data.name,
        )

        return await self.repository.create(
            company,
        )

    async def update(
        self,
        company_id: int,
        data: CompanyUpdate,
    ) -> Company:

        company = await self.repository.get_by_id(
            company_id,
        )

        if company is None:
            raise NotFoundException(
                "Company not found.",
            )

        if data.code is not None:

            code_exists = await self.repository.exists_excluding_id(
                company.id,
                code=data.code,
            )

            if code_exists:
                raise DuplicateException(
                    "Company code already exists.",
                )

        update_data = data.model_dump(
            exclude_unset=True,
        )

        for field, value in update_data.items():
            setattr(
                company,
                field,
                value,
            )

        return await self.repository.update(
            company,
        )