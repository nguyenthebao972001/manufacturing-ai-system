from collections.abc import AsyncGenerator

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.repositories.company_repository import CompanyRepository
from app.repositories.factory_repository import FactoryRepository
from app.repositories.machine_repository import MachineRepository
from app.repositories.operator_repository import OperatorRepository
from app.repositories.product_repository import ProductRepository

from app.services.company_service import CompanyService
from app.services.factory_service import FactoryService
from app.services.machine_service import MachineService
from app.services.operator_service import OperatorService
from app.services.product_service import ProductService

from app.repositories.production_order_repository import (
    ProductionOrderRepository,
)

from app.services.production_order_service import (
    ProductionOrderService,
)

from app.repositories.production_log_repository import (
    ProductionLogRepository,
)

from app.services.production_log_service import (
    ProductionLogService,
)

from app.repositories.maintenance_record_repository import (
    MaintenanceRecordRepository,
)

from app.services.maintenance_record_service import (
    MaintenanceRecordService,
)

from app.repositories.machine_sensor_data_repository import (
    MachineSensorDataRepository,
)

from app.services.machine_sensor_data_service import (
    MachineSensorDataService,
)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async for session in get_db():
        yield session


# ==========================
# Company
# ==========================

def get_company_repository(
    session: AsyncSession = Depends(
        get_db_session,
    ),
) -> CompanyRepository:
    return CompanyRepository(
        session=session,
    )


def get_company_service(
    repository: CompanyRepository = Depends(
        get_company_repository,
    ),
) -> CompanyService:
    return CompanyService(
        repository,
    )


# ==========================
# Factory
# ==========================

def get_factory_repository(
    session: AsyncSession = Depends(
        get_db_session,
    ),
) -> FactoryRepository:
    return FactoryRepository(
        session=session,
    )


def get_factory_service(
    repository: FactoryRepository = Depends(
        get_factory_repository,
    ),
    company_repository: CompanyRepository = Depends(
        get_company_repository,
    ),
) -> FactoryService:
    return FactoryService(
        repository,
        company_repository,
    )


# ==========================
# Product
# ==========================

def get_product_repository(
    session: AsyncSession = Depends(
        get_db_session,
    ),
) -> ProductRepository:
    return ProductRepository(
        session=session,
    )


def get_product_service(
    repository: ProductRepository = Depends(
        get_product_repository,
    ),
    factory_repository: FactoryRepository = Depends(
        get_factory_repository,
    ),
) -> ProductService:
    return ProductService(
        repository,
        factory_repository,
    )


# ==========================
# Machine
# ==========================

def get_machine_repository(
    session: AsyncSession = Depends(
        get_db_session,
    ),
) -> MachineRepository:
    return MachineRepository(
        session=session,
    )


def get_machine_service(
    repository: MachineRepository = Depends(
        get_machine_repository,
    ),
    factory_repository: FactoryRepository = Depends(
        get_factory_repository,
    ),
) -> MachineService:
    return MachineService(
        repository,
        factory_repository,
    )


# ==========================
# Operator
# ==========================

def get_operator_repository(
    session: AsyncSession = Depends(
        get_db_session,
    ),
) -> OperatorRepository:
    return OperatorRepository(
        session=session,
    )


def get_operator_service(
    repository: OperatorRepository = Depends(
        get_operator_repository,
    ),
    factory_repository: FactoryRepository = Depends(
        get_factory_repository,
    ),
) -> OperatorService:
    return OperatorService(
        repository,
        factory_repository,
    )

def get_production_order_repository(
    session: AsyncSession = Depends(
        get_db_session,
    ),
) -> ProductionOrderRepository:
    return ProductionOrderRepository(
        session=session,
    )

def get_production_order_service(
    repository: ProductionOrderRepository = Depends(
        get_production_order_repository,
    ),
    product_repository: ProductRepository = Depends(
        get_product_repository,
    ),
    machine_repository: MachineRepository = Depends(
        get_machine_repository,
    ),
    operator_repository: OperatorRepository = Depends(
        get_operator_repository,
    ),
) -> ProductionOrderService:
    return ProductionOrderService(
        repository,
        product_repository,
        machine_repository,
        operator_repository,
    )

# ==========================
# Production Log
# ==========================

def get_production_log_repository(
    session: AsyncSession = Depends(
        get_db_session,
    ),
) -> ProductionLogRepository:
    return ProductionLogRepository(
        session=session,
    )


def get_production_log_service(
    repository: ProductionLogRepository = Depends(
        get_production_log_repository,
    ),
    production_order_repository: ProductionOrderRepository = Depends(
        get_production_order_repository,
    ),
    machine_repository: MachineRepository = Depends(
        get_machine_repository,
    ),
    operator_repository: OperatorRepository = Depends(
        get_operator_repository,
    ),
) -> ProductionLogService:
    return ProductionLogService(
        repository,
        production_order_repository,
        machine_repository,
        operator_repository,
    )

# ==========================
# Maintenance Record
# ==========================

def get_maintenance_record_repository(
    session: AsyncSession = Depends(
        get_db_session,
    ),
) -> MaintenanceRecordRepository:
    return MaintenanceRecordRepository(
        session=session,
    )

def get_maintenance_record_service(
    repository: MaintenanceRecordRepository = Depends(
        get_maintenance_record_repository,
    ),
    machine_repository: MachineRepository = Depends(
        get_machine_repository,
    ),
) -> MaintenanceRecordService:
    return MaintenanceRecordService(
        repository,
        machine_repository,
    )

def get_machine_sensor_data_repository(
    session: AsyncSession = Depends(
        get_db_session,
    ),
) -> MachineSensorDataRepository:
    return MachineSensorDataRepository(
        session=session,
    )

def get_machine_sensor_data_service(
    repository: MachineSensorDataRepository = Depends(
        get_machine_sensor_data_repository,
    ),
    machine_repository: MachineRepository = Depends(
        get_machine_repository,
    ),
) -> MachineSensorDataService:
    return MachineSensorDataService(
        repository,
        machine_repository,
    )