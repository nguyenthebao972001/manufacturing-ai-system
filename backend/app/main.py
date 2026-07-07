from fastapi import FastAPI

from app.api.routers.company_router import router as company_router
from app.api.routers.factory_router import router as factory_router
from app.api.routers.product_router import router as product_router
from app.api.routers.machine_router import router as machine_router
from app.core.exception_handler import register_exception_handlers

from app.api.routers.operator_router import (
    router as operator_router,
)
from app.api.routers.production_order_router import (
    router as production_order_router,
)
from app.api.routers.production_log_router import (
    router as production_log_router,
)

from app.api.routers.maintenance_record_router import (
    router as maintenance_record_router,
)

from app.api.routers.machine_sensor_data_router import (
    router as machine_sensor_data_router,
)

app = FastAPI(
    title="Manufacturing Intelligence Platform",
    version="1.0.0",
)

register_exception_handlers(app)

app.include_router(
    company_router,
)

app.include_router(
    factory_router,
)

app.include_router(
    product_router,
)

app.include_router(
    machine_router,
)

app.include_router(
    operator_router,
)

app.include_router(
    production_order_router,
)

app.include_router(
    production_log_router,
)

app.include_router(
    maintenance_record_router,
)

app.include_router(
    machine_sensor_data_router,
)

@app.get("/")
async def home():
    return {
        "message": "Manufacturing Intelligence Platform API"
    }