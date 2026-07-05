from app.models.machine import Machine
from app.repositories.factory_repository import FactoryRepository
from app.repositories.machine_repository import MachineRepository
from app.schemas.machine import MachineCreate, MachineUpdate
from app.services.base_service import BaseService
from app.exceptions.not_found_exception import NotFoundException
from app.exceptions.duplicate_exception import DuplicateException
from app.exceptions.business_exception import BusinessException


class MachineService(BaseService[Machine]):

    def __init__(
        self,
        repository: MachineRepository,
        factory_repository: FactoryRepository,
    ):
        super().__init__(repository)
        self.factory_repository = factory_repository
    
    async def create(
        self,
        data: MachineCreate,
    ) -> Machine:
        
        factory = await self.factory_repository.get_by_id(
            data.factory_id,
        )

        if factory is None:
            raise NotFoundException(
                "Factory not found.",
            )
        
        code_exists = await self.repository.exists(
            code=data.code,
        )

        if code_exists:
            raise DuplicateException(
                "Machine code already exists.",
            )
        
        serial_exists = await self.repository.exists(
            serial_number=data.serial_number,
        )

        if serial_exists:
            raise DuplicateException(
                "Machine serial number already exists.",
            )
        
        if (
            data.installation_date is not None
            and data.installation_date < data.purchase_date
        ):
            raise BusinessException(
                "Installation date cannot be before purchase date.",
            )
        
        machine = Machine(
            code=data.code,
            name=data.name,
            machine_type=data.machine_type,
            manufacturer=data.manufacturer,
            model=data.model,
            serial_number=data.serial_number,
            status=data.status,
            purchase_date=data.purchase_date,
            installation_date=data.installation_date,
            factory_id=data.factory_id,
        )

        return await self.repository.create(
            machine,
        )
    
    async def update(
        self,
        machine_id: int,
        data: MachineUpdate,
    ) -> Machine | None:
        
        machine = await self.repository.get_by_id(
            machine_id,
        )

        if machine is None:
            raise NotFoundException(
                "Machine not found.",
            )
        
        if data.factory_id is not None:

            factory = await self.factory_repository.get_by_id(
                data.factory_id,
            )

            if factory is None:
                raise NotFoundException(
                    "Factory not found.",
                )
            
        if data.code is not None:

            code_exists = await self.repository.exists_excluding_id(
                machine.id,
                code=data.code,
            )

            if code_exists:
                raise DuplicateException(
                    "Machine code already exists.",
                )
        if data.serial_number is not None:

            serial_exists = await self.repository.exists_excluding_id(
                machine.id,
                serial_number=data.serial_number,
            )

            if serial_exists:
                raise DuplicateException(
                    "Machine serial number already exists.",
                )
            
        purchase_date = (
            data.purchase_date
            if data.purchase_date is not None
            else machine.purchase_date
        )

        installation_date = (
            data.installation_date
            if data.installation_date is not None
            else machine.installation_date
        )

        if (
            installation_date is not None
            and installation_date < purchase_date
        ):
            raise BusinessException(
                "Installation date cannot be before purchase date.",
            )
        
        update_data = data.model_dump(
            exclude_unset=True,
        )

        for field, value in update_data.items():
            setattr(
                machine,
                field,
                value,
            )

        return await self.repository.update(
            machine,
        )
