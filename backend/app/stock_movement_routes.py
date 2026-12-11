
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import (
    StockMovement,
    Warehouse,
    WarehouseStock,
    Product
)
from app.schemas import StockMovementCreate, StockMovementResponse
from app.routers.auth import get_current_user, require_manager


router = APIRouter(
    prefix="/api/stock-movements",
    tags=["Stock Movements"],
    dependencies=[Depends(get_current_user)]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# STOK HAREKETLERİNİ LİSTELE
@router.get("/", response_model=list[StockMovementResponse])
def get_movements(
    db: Session = Depends(get_db)
):
    return db.query(StockMovement).order_by(
        StockMovement.id.desc()
    ).all()


# STOK HAREKETİ OLUŞTUR
@router.post(
    "/",
    response_model=StockMovementResponse,
    status_code=201
)
def create_movement(
    movement: StockMovementCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    if movement.movement_type not in ["in", "out"]:
        raise HTTPException(
            status_code=400,
            detail="Hareket türü 'in' veya 'out' olmalıdır."
        )

    if movement.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Miktar sıfırdan büyük olmalıdır."
        )

    # Aynı istek daha önce işlendi mi?
    existing_request = db.query(StockMovement).filter(
        StockMovement.request_id == movement.request_id
    ).first()

    if existing_request:
        same_operation = (
            existing_request.warehouse_id == movement.warehouse_id
            and existing_request.product_id == movement.product_id
            and existing_request.movement_type == movement.movement_type
            and existing_request.quantity == movement.quantity
        )

        if not same_operation:
            raise HTTPException(
                status_code=409,
                detail="Bu işlem kimliği farklı bir işlem için kullanılmış."
            )

        return existing_request

    warehouse = db.query(Warehouse).filter(
        Warehouse.id == movement.warehouse_id
    ).first()

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Depo bulunamadı."
        )

    product = (
        db.query(Product)
        .filter(
            Product.id == movement.product_id,
            Product.is_active == True
        )
        .with_for_update()
        .first()
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Ürün bulunamadı."
        )

    stock = (
        db.query(WarehouseStock)
        .filter(
            WarehouseStock.warehouse_id == movement.warehouse_id,
            WarehouseStock.product_id == movement.product_id
        )
        .with_for_update()
        .first()
    )

    if movement.movement_type == "in":

        if stock:
            stock.quantity += movement.quantity
        else:
            stock = WarehouseStock(
                warehouse_id=movement.warehouse_id,
                product_id=movement.product_id,
                quantity=movement.quantity
            )
            db.add(stock)

        product.stock += movement.quantity

    else:

        if not stock or stock.quantity < movement.quantity:
            raise HTTPException(
                status_code=400,
                detail="Depoda yeterli stok bulunmuyor."
            )

        if product.stock < movement.quantity:
            raise HTTPException(
                status_code=400,
                detail="Ürünün genel stoğu yetersiz."
            )

        stock.quantity -= movement.quantity
        product.stock -= movement.quantity

    new_movement = StockMovement(
        request_id=movement.request_id,
        warehouse_id=movement.warehouse_id,
        product_id=movement.product_id,
        movement_type=movement.movement_type,
        quantity=movement.quantity,
        description=movement.description
    )

    db.add(new_movement)

    try:
        db.commit()
        db.refresh(new_movement)
        return new_movement
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Stok hareketi kaydedilirken bir hata oluştu."
        )
