from app.exceptions.duplicate_exception import DuplicateException
from app.exceptions.not_found_exception import NotFoundException
from app.models.operator import Operator
from app.repositories.factory_repository import FactoryRepository
from app.repositories.operator_repository import OperatorRepository
from app.schemas.operator import (
    OperatorCreate,
    OperatorUpdate,
)
from app.services.base_service import BaseService


class OperatorService(BaseService[Operator]):

    def __init__(
        self,
        repository: OperatorRepository,
        factory_repository: FactoryRepository,
    ):
        super().__init__(repository)
        self.factory_repository = factory_repository

    async def create(
        self,
        data: OperatorCreate,
    ) -> Operator:

        factory = await self.factory_repository.get_by_id(
            data.factory_id,
        )

        if factory is None:
            raise NotFoundException(
                "Factory not found.",
            )

        employee_code_exists = await self.repository.exists(
            employee_code=data.employee_code,
        )

        if employee_code_exists:
            raise DuplicateException(
                "Employee code already exists.",
            )

        email_exists = await self.repository.exists(
            email=data.email,
        )

        if email_exists:
            raise DuplicateException(
                "Email already exists.",
            )

        phone_exists = await self.repository.exists(
            phone=data.phone,
        )

        if phone_exists:
            raise DuplicateException(
                "Phone already exists.",
            )

        operator = Operator(
            employee_code=data.employee_code,
            full_name=data.full_name,
            email=data.email,
            phone=data.phone,
            position=data.position,
            status=data.status,
            hire_date=data.hire_date,
            factory_id=data.factory_id,
        )

        return await self.repository.create(
            operator,
        )

    async def update(
        self,
        operator_id: int,
        data: OperatorUpdate,
    ) -> Operator | None:

        operator = await self.repository.get_by_id(
            operator_id,
        )

        if operator is None:
            raise NotFoundException(
                "Operator not found.",
            )

        if data.factory_id is not None:

            factory = await self.factory_repository.get_by_id(
                data.factory_id,
            )

            if factory is None:
                raise NotFoundException(
                    "Factory not found.",
                )

        if data.employee_code is not None:

            employee_code_exists = (
                await self.repository.exists_excluding_id(
                    operator.id,
                    employee_code=data.employee_code,
                )
            )

            if employee_code_exists:
                raise DuplicateException(
                    "Employee code already exists.",
                )

        if data.email is not None:

            email_exists = (
                await self.repository.exists_excluding_id(
                    operator.id,
                    email=data.email,
                )
            )

            if email_exists:
                raise DuplicateException(
                    "Email already exists.",
                )

        if data.phone is not None:

            phone_exists = (
                await self.repository.exists_excluding_id(
                    operator.id,
                    phone=data.phone,
                )
            )

            if phone_exists:
                raise DuplicateException(
                    "Phone already exists.",
                )

        update_data = data.model_dump(
            exclude_unset=True,
        )

        for field, value in update_data.items():
            setattr(
                operator,
                field,
                value,
            )

        return await self.repository.update(
            operator,
        )