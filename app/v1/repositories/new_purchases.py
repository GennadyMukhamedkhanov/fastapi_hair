from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime
from fastapi import HTTPException, status
from sqlalchemy import select, func, case, and_, or_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.common.models import Order, OrderItem, Wallet, User
from app.common.models.hairs import HairProduct, HairTone
from app.v1.enums import ProductStatusEnum, OrderStatus
from app.v1.repositories.common import CommonRepository
from app.v1.schemas.orders import OrderCreateSchema


class NewPurchasesRepository(CommonRepository):
    model = HairProduct

    async def get_all_products(self, session: AsyncSession) -> list[HairProduct]:
        """Получает список всех товаров, отсортированный по остатку (меньший — первый)"""
        stmt = (
            select(self.model)
            .options(selectinload(self.model.tone))
            .order_by(self.model.stock_grams.asc())
        )
        result = await session.execute(stmt)
        return result.scalars().all()