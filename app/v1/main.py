from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.v1.middlewares.auth_middleware import AuthMiddleware
from app.v1.routers import auth_pages, statistics, warehouse, new_purchases
from app.v1.routers import index
from app.v1.routers import orders
from app.v1.routers import products
from app.v1.routers import site_pages
from app.v1.routers import wallets
from app.v1.routers import transactions
from app.v1.routers import backups

app_v1 = FastAPI(title="CRM hair API v1", version="1.0.0")

app_v1.mount("/static", StaticFiles(directory="app/v1/static"), name="static")

app_v1.add_middleware(AuthMiddleware)

app_v1.include_router(auth_pages.router, prefix="/auth_pages", tags=["auth_pages"])
app_v1.include_router(site_pages.router, prefix="/site_pages", tags=["site_pages"])
app_v1.include_router(products.router, prefix="/hairs", tags=["hairs"])
app_v1.include_router(orders.router, prefix="/orders", tags=["orders"])
app_v1.include_router(index.router, prefix="/index", tags=["index"])
app_v1.include_router(wallets.router, prefix="/wallets", tags=["wallets"])
app_v1.include_router(transactions.router, prefix="/transactions", tags=["transactions"])
app_v1.include_router(statistics.router, prefix="/statistics", tags=["statistics"])
app_v1.include_router(backups.router, prefix="/backups", tags=["backups"])
# Сверка товаров на складе
app_v1.include_router(warehouse.router, prefix="/warehouse", tags=["warehouse"])
# Новая закупка товара
app_v1.include_router(new_purchases.router, prefix="/new_purchases", tags=["new_purchases"])

