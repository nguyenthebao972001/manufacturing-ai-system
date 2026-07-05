from app.schemas.base import (
    BaseSchema,
    EntitySchema,
    TimestampSchema,
)


class ProductBase(BaseSchema):
    code: str
    name: str
    description: str | None = None
    factory_id: int


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseSchema):
    code: str | None = None
    name: str | None = None
    description: str | None = None
    factory_id: int | None = None


class ProductResponse(
    ProductBase,
    EntitySchema,
    TimestampSchema,
):
    pass