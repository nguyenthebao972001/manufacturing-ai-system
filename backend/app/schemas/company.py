

from app.schemas.base import (
    BaseSchema,
    EntitySchema,
    TimestampSchema,
)


class CompanyBase(BaseSchema):
    code: str
    name: str


class CompanyCreate(CompanyBase):
    pass


class CompanyUpdate(BaseSchema):
    code: str | None = None
    name: str | None = None


class CompanyResponse(
    CompanyBase,
    EntitySchema,
    TimestampSchema,
):
    pass