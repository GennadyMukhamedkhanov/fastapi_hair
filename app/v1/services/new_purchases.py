from fastapi import Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.common.config import settings
from app.common.db_depends import get_async_db
from app.common.models import HairProduct
from app.common.services.security import decode_access_token
from app.v1.repositories.dependencies import get_product_repository, get_wallet_repository, get_new_purchases_repository
from app.v1.repositories.new_purchases import NewPurchasesRepository
from app.v1.repositories.products import ProductRepository
from app.v1.repositories.wallets import WalletRepository
from app.v1.schemas.products import ProductUpdateSchema
from app.v1.utils.hair import tone_and_length_sort_key
from fastapi import APIRouter, Depends, status, HTTPException


async def get_new_purchases_service(
        session: AsyncSession = Depends(get_async_db),
        new_purchases_repo: NewPurchasesRepository = Depends(get_new_purchases_repository)
):
    products = await new_purchases_repo.get_all_products(session)

    return {
        "products": products,

    }
