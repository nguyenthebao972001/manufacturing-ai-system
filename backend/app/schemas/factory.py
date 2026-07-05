from app.schemas.base import (
    BaseSchema,
    EntitySchema,
    TimestampSchema,
)


class FactoryBase(BaseSchema):
    code: str
    name: str
    address: str
    company_id: int


class FactoryCreate(FactoryBase):
    pass


class FactoryUpdate(BaseSchema):
    code: str | None = None
    name: str | None = None
    address: str | None = None
    company_id: int | None = None


class FactoryResponse(
    FactoryBase,
    EntitySchema,
    TimestampSchema,
):
    pass