from fastapi import APIRouter, Depends, HTTPException
from fastapi import Request
from fastapi.responses import HTMLResponse, RedirectResponse

from app.common.config import settings
from app.common.services.security import decode_access_token
# from app.v1.services.orders import OrderService
from app.v1.conf.templates import templates
from app.v1.services.new_purchases import get_new_purchases_service
from app.v1.services.wallets import get_wallets_service, get_wallet_user_service

router = APIRouter(
    tags=["new_purchases"]
)


@router.get("/", response_class=HTMLResponse, name="new_purchases")
async def get_new_purchases(
        request: Request,
        data: dict = Depends(get_new_purchases_service)
):

    return templates.TemplateResponse(
        request=request,
        name="new_purchases.html",
        context={
            "new_purchases": data["products"],


        },
    )