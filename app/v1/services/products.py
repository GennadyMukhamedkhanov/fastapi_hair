from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Request

from app.common.db_depends import get_async_db
from app.common.models import HairProduct
from app.common.services.security import get_user_data_from_token
from app.v1.repositories.dependencies import get_product_repository
from app.v1.repositories.products import ProductRepository
from app.v1.schemas.products import ProductUpdateSchema
from app.v1.utils.hair import tone_and_length_sort_key
from app.common.config import settings
from fastapi import HTTPException


async def get_all_products_services(
        session: AsyncSession = Depends(get_async_db),
        products_repo: ProductRepository = Depends(get_product_repository)
):
    products = await products_repo.get_all_products(session)
    products_sorted = sorted(products, key=tone_and_length_sort_key)

    return {
        "products": products_sorted,

    }


async def get_product_services(
        product_id: int,
        session: AsyncSession = Depends(get_async_db),
        products_repo: ProductRepository = Depends(get_product_repository)
):
    product = await products_repo.get_product(session, product_id)
    return product


async def update_product_services(
        request: Request,
        product_id: int,
        data: ProductUpdateSchema,
        session: AsyncSession = Depends(get_async_db),
        products_repo: ProductRepository = Depends(get_product_repository),
) -> HairProduct:
    """Сервис обновления товара"""
    # ✅ Получаем токен из cookie
    token = request.cookies.get(settings.cookie_name)
    if not token:
        raise HTTPException(status_code=401, detail="Не авторизован")
    user_data = get_user_data_from_token(token)
    user_email = user_data.get("email")
    is_target = True if user_email == settings.mail_user_from_backups else False

    product = await products_repo.update_product(session, product_id, data, is_target)
    return product
