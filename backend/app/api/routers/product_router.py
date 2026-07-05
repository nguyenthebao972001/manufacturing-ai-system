from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_product_service
from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse,
)
from app.services.product_service import ProductService

router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


@router.get(
    "/",
    response_model=list[ProductResponse]
)
async def get_products(
    service: ProductService = Depends(
        get_product_service,
    ),
):
    return await service.get_all()


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
)
async def get_product(
    product_id: int,
    service: ProductService = Depends(
        get_product_service,
    ),
):
    product = await service.get_by_id(product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found.",
        )

    return product


@router.post(
    "/",
    response_model=ProductResponse,
)
async def create_product(
    data: ProductCreate,
    service: ProductService = Depends(
        get_product_service,
    ),
):
    return await service.create(data)


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
)
async def update_product(
    product_id: int,
    data: ProductUpdate,
    service: ProductService = Depends(
        get_product_service,
    ),
):
    product = await service.update(
        product_id,
        data,
    )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found.",
        )

    return product


@router.delete(
    "/{product_id}",
    status_code=204,
)
async def delete_product(
    product_id: int,
    service: ProductService = Depends(
        get_product_service,
    ),
):
    deleted = await service.delete(product_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Product not found.",
        )