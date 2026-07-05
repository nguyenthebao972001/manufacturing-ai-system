from fastapi import APIRouter, Depends

from app.schemas.company import (
    CompanyCreate,
    CompanyUpdate,
    CompanyResponse,
)

from app.services.company_service import CompanyService

from app.api.deps import get_company_service
from app.schemas.company import CompanyCreate, CompanyResponse
from app.services.company_service import CompanyService

from fastapi import HTTPException

router = APIRouter(
    prefix="/companies",
    tags=["Companies"],
)


@router.get(
    "/",
    response_model=list[CompanyResponse],
)
async def get_companies(
    service: CompanyService = Depends(
        get_company_service,
    ),
):
    return await service.get_all()

@router.get(
    "/{company_id}",
    response_model=CompanyResponse,
)
async def get_company(
    company_id: int,
    service: CompanyService = Depends(
        get_company_service,
    ),
):
    company = await service.get_by_id(company_id)

    if company is None:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=404,
            detail="Company not found.",
        )

    return company


@router.post(
    "/",
    response_model=CompanyResponse,
)
async def create_company(
    data: CompanyCreate,
    service: CompanyService = Depends(
        get_company_service,
    ),
):
    return await service.create(data)
@router.put(
    "/{company_id}",
    response_model=CompanyResponse,
)
async def update_company(
    company_id: int,
    company_update: CompanyUpdate,
    service: CompanyService = Depends(get_company_service),
):

    company = await service.update(
        company_id,
        company_update,
    )

    if company is None:
        raise HTTPException(
            status_code=404,
            detail="Company not found.",
        )

    return company
@router.delete(
    "/{company_id}",
    status_code=204,
)
async def delete_company(
    company_id: int,
    service: CompanyService = Depends(
        get_company_service,
    ),
):

    deleted = await service.delete(
        company_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Company not found.",
        )
