
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Warehouse, WarehouseStock, Product
from app.schemas import WarehouseStockCreate, WarehouseStockResponse

router = APIRouter(
    prefix="/api/warehouses",
    tags=["Warehouse Stocks"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ==========================================
# DEPODAKİ STOKLARI LİSTELE
# ==========================================

@router.get(
    "/{warehouse_id}/stocks",
    response_model=list[WarehouseStockResponse]
)
def get_warehouse_stocks(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Depo bulunamadı."
        )

    stocks = (
        db.query(WarehouseStock)
        .join(Product, WarehouseStock.product_id == Product.id)
        .filter(
            WarehouseStock.warehouse_id == warehouse_id,
            Product.is_active == True
        )
        .all()
    )

    return stocks


# ==========================================
# DEPOYA ÜRÜN EKLE
# ==========================================

@router.post(
    "/{warehouse_id}/stocks",
    response_model=WarehouseStockResponse,
    status_code=201
)
def add_stock_to_warehouse(
    warehouse_id: int,
    stock: WarehouseStockCreate,
    db: Session = Depends(get_db)
):
    try:
        warehouse = db.query(Warehouse).filter(
            Warehouse.id == warehouse_id
        ).first()

        if not warehouse:
            raise HTTPException(
                status_code=404,
                detail="Depo bulunamadı."
            )

        product = (
            db.query(Product)
            .filter(
                Product.id == stock.product_id,
                Product.is_active == True
            )
            .with_for_update()
            .first()
        )

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Aktif ürün bulunamadı."
            )

        if stock.quantity <= 0:
            raise HTTPException(
                status_code=400,
                detail="Stok miktarı sıfırdan büyük olmalıdır."
            )

        existing = (
            db.query(WarehouseStock)
            .filter(
                WarehouseStock.warehouse_id == warehouse_id,
                WarehouseStock.product_id == stock.product_id
            )
            .with_for_update()
            .first()
        )

        if existing:
            existing.quantity += stock.quantity
            result = existing
        else:
            result = WarehouseStock(
                warehouse_id=warehouse_id,
                product_id=stock.product_id,
                quantity=stock.quantity
            )
            db.add(result)

        # Ürünün genel stok miktarını güncelle
        product.stock += stock.quantity

        db.commit()
        db.refresh(result)

        return result

    except HTTPException:
        db.rollback()
        raise

    except Exception as error:
        db.rollback()
        print("Stok ekleme hatası:", error)

        raise HTTPException(
            status_code=500,
            detail="Stok eklenirken bir hata oluştu."
        )
