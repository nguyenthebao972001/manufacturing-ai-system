from app.exceptions.duplicate_exception import DuplicateException
from app.exceptions.not_found_exception import NotFoundException
from app.models.product import Product
from app.repositories.factory_repository import FactoryRepository
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate
from app.services.base_service import BaseService


class ProductService(BaseService[Product]):

    def __init__(
        self,
        repository: ProductRepository,
        factory_repository: FactoryRepository,
    ):
        super().__init__(repository)
        self.factory_repository = factory_repository

    async def create(
        self,
        data: ProductCreate,
    ) -> Product:

        factory = await self.factory_repository.get_by_id(
            data.factory_id,
        )

        if factory is None:
            raise NotFoundException(
                "Factory not found.",
            )

        exists = await self.repository.exists(
            code=data.code,
        )

        if exists:
            raise DuplicateException(
                "Product code already exists.",
            )

        product = Product(
            code=data.code,
            name=data.name,
            description=data.description,
            factory_id=data.factory_id,
        )

        return await self.repository.create(
            product,
        )

    async def update(
        self,
        product_id: int,
        data: ProductUpdate,
    ) -> Product:

        product = await self.repository.get_by_id(
            product_id,
        )

        if product is None:
            raise NotFoundException(
                "Product not found.",
            )

        if data.code is not None:

            code_exists = await self.repository.exists_excluding_id(
                product.id,
                code=data.code,
            )

            if code_exists:
                raise DuplicateException(
                    "Product code already exists.",
                )

        if data.factory_id is not None:

            factory = await self.factory_repository.get_by_id(
                data.factory_id,
            )

            if factory is None:
                raise NotFoundException(
                    "Factory not found.",
                )

        update_data = data.model_dump(
            exclude_unset=True,
        )

        for field, value in update_data.items():
            setattr(
                product,
                field,
                value,
            )

        return await self.repository.update(
            product,
        )