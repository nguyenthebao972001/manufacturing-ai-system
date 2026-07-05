from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.base_exception import AppException
from app.exceptions.business_exception import BusinessException
from app.exceptions.duplicate_exception import DuplicateException
from app.exceptions.not_found_exception import NotFoundException

def register_exception_handlers(
    app: FastAPI,
):

    @app.exception_handler(
        NotFoundException,
    )
    async def not_found_exception_handler(
        request: Request,
        exc: NotFoundException,
    ):
        return JSONResponse(
            status_code=404,
            content={
                "detail": exc.message,
            },
        )
    
    @app.exception_handler(
        DuplicateException,
    )
    async def duplicate_exception_handler(
        request: Request,
        exc: DuplicateException,
    ):
        return JSONResponse(
            status_code=409,
            content={
                "detail": exc.message,
            },
        )
    
    @app.exception_handler(
        BusinessException,
    )
    async def business_exception_handler(
        request: Request,
        exc: BusinessException,
    ):
        return JSONResponse(
            status_code=400,
            content={
                "detail": exc.message,
            },
        )