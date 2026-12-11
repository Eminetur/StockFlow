
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app import models

from app.category_routes import router as category_router
from app.product_routes import router as product_router
from app.warehouse_routes import router as warehouse_router
from app.warehouse_stock_routes import router as warehouse_stock_router
from app.stock_movement_routes import router as stock_movement_router
from app.order_routes import router as order_router
from app.routers import users
from app.routers import auth
from app.company_settings_routes import router as company_settings_router


# Veritabanı tablolarını oluştur
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="StockFlow API",
    description="StockFlow stok ve envanter yönetim sistemi",
    version="1.0.0"
)


# Frontend adreslerini ortam değişkeninden al
frontend_origins = os.getenv(
    "FRONTEND_ORIGINS",
    "http://localhost:8087,http://localhost:8088"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip()
        for origin in frontend_origins.split(",")
        if origin.strip()
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# API rotaları
app.include_router(category_router)
app.include_router(product_router)
app.include_router(warehouse_router)
app.include_router(warehouse_stock_router)
app.include_router(stock_movement_router)
app.include_router(order_router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(company_settings_router)


@app.get("/")
def home():
    return {
        "message": "StockFlow API çalışıyor!",
        "status": "success"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "application": "StockFlow"
    }
