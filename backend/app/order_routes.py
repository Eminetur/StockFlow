
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Order, OrderItem, Product, WarehouseStock, Warehouse
from app.schemas import OrderCreate, OrderResponse, OrderStatusUpdate
from app.routers.auth import get_current_user, require_manager, require_admin


router = APIRouter(
    prefix="/api/orders",
    tags=["Orders"],
    dependencies=[Depends(get_current_user)]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# SİPARİŞLERİ LİSTELE
@router.get("/", response_model=list[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).order_by(Order.id.desc()).all()


# SİPARİŞ DETAYI
@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Sipariş bulunamadı."
        )

    return order


# SİPARİŞ OLUŞTUR
@router.post("/", response_model=OrderResponse, status_code=201)
def create_order(
    order_data: OrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    if not order_data.items:
        raise HTTPException(
            status_code=400,
            detail="Sipariş en az bir ürün içermelidir."
        )

    if order_data.status not in ["pending", "processing"]:
        raise HTTPException(
            status_code=400,
            detail="Yeni sipariş yalnızca beklemede veya hazırlanıyor durumunda oluşturulabilir."
        )

    if db.query(Order).filter(
        Order.order_no == order_data.order_no
    ).first():
        raise HTTPException(
            status_code=409,
            detail="Bu sipariş numarası zaten kullanılıyor."
        )

    warehouse = db.query(Warehouse).filter(
        Warehouse.id == order_data.warehouse_id
    ).first()

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Depo bulunamadı."
        )

    try:
        total_amount = 0
        order_items = []

        for item in order_data.items:

            if item.quantity <= 0:
                raise HTTPException(
                    status_code=400,
                    detail="Ürün miktarı sıfırdan büyük olmalıdır."
                )

            product = (
                db.query(Product)
                .filter(Product.id == item.product_id)
                .with_for_update()
                .first()
            )

            if not product:
                raise HTTPException(
                    status_code=404,
                    detail=f"Ürün bulunamadı: {item.product_id}"
                )

            stock = (
                db.query(WarehouseStock)
                .filter(
                    WarehouseStock.warehouse_id == order_data.warehouse_id,
                    WarehouseStock.product_id == item.product_id
                )
                .with_for_update()
                .first()
            )

            if not stock or stock.quantity < item.quantity:
                raise HTTPException(
                    status_code=400,
                    detail=f"{product.name} için yeterli depo stoğu yok."
                )

            if product.stock < item.quantity:
                raise HTTPException(
                    status_code=400,
                    detail=f"{product.name} için yeterli genel stok yok."
                )

            stock.quantity -= item.quantity
            product.stock -= item.quantity

            line_total = product.price * item.quantity
            total_amount += line_total

            order_items.append(
                OrderItem(
                    product_id=product.id,
                    product_name=product.name,
                    quantity=item.quantity,
                    unit_price=product.price,
                    line_total=line_total
                )
            )

        new_order = Order(
            order_no=order_data.order_no,
            customer_name=order_data.customer_name,
            customer_phone=order_data.customer_phone,
            customer_email=order_data.customer_email,
            warehouse_id=order_data.warehouse_id,
            status=order_data.status,
            payment_status=order_data.payment_status,
            notes=order_data.notes,
            total_amount=total_amount,
            items=order_items
        )

        db.add(new_order)
        db.commit()
        db.refresh(new_order)

        return new_order

    except Exception:
        db.rollback()
        raise


# SİPARİŞ DURUMU GÜNCELLE
@router.patch("/{order_id}/status", response_model=OrderResponse)
def update_order_status(
    order_id: int,
    status_data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    try:
        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .with_for_update()
            .first()
        )

        if not order:
            raise HTTPException(
                status_code=404,
                detail="Sipariş bulunamadı."
            )

        allowed_statuses = [
            "pending",
            "processing",
            "shipped",
            "delivered",
            "cancelled"
        ]

        allowed_payments = [
            "pending",
            "paid",
            "failed",
            "refunded"
        ]

        if status_data.status not in allowed_statuses:
            raise HTTPException(
                status_code=400,
                detail="Geçersiz sipariş durumu."
            )

        if (
            status_data.payment_status is not None
            and status_data.payment_status not in allowed_payments
        ):
            raise HTTPException(
                status_code=400,
                detail="Geçersiz ödeme durumu."
            )

        # İlk kez iptal ediliyorsa stokları geri yükle.
        if order.status != "cancelled" and status_data.status == "cancelled":

            for item in order.items:
                if item.product_id is None:
                    continue

                stock = (
                    db.query(WarehouseStock)
                    .filter(
                        WarehouseStock.warehouse_id == order.warehouse_id,
                        WarehouseStock.product_id == item.product_id
                    )
                    .with_for_update()
                    .first()
                )

                if stock:
                    stock.quantity += item.quantity
                else:
                    db.add(
                        WarehouseStock(
                            warehouse_id=order.warehouse_id,
                            product_id=item.product_id,
                            quantity=item.quantity
                        )
                    )

                product = (
                    db.query(Product)
                    .filter(Product.id == item.product_id)
                    .with_for_update()
                    .first()
                )

                if product:
                    product.stock += item.quantity

        # İptal edilmiş sipariş yeniden aktif ediliyorsa stokları düş.
        if order.status == "cancelled" and status_data.status != "cancelled":

            for item in order.items:
                if item.product_id is None:
                    continue

                stock = (
                    db.query(WarehouseStock)
                    .filter(
                        WarehouseStock.warehouse_id == order.warehouse_id,
                        WarehouseStock.product_id == item.product_id
                    )
                    .with_for_update()
                    .first()
                )

                product = (
                    db.query(Product)
                    .filter(Product.id == item.product_id)
                    .with_for_update()
                    .first()
                )

                if not stock or stock.quantity < item.quantity:
                    raise HTTPException(
                        status_code=400,
                        detail="Depoda yeterli stok bulunmuyor."
                    )

                if not product or product.stock < item.quantity:
                    raise HTTPException(
                        status_code=400,
                        detail="Ürün stok miktarı yetersiz."
                    )

                stock.quantity -= item.quantity
                product.stock -= item.quantity

        order.status = status_data.status

        if status_data.payment_status is not None:
            order.payment_status = status_data.payment_status

        db.commit()
        db.refresh(order)

        return order

    except Exception:
        db.rollback()
        raise


# SİPARİŞ SİL
@router.delete("/{order_id}")
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    try:
        order = (
            db.query(Order)
            .filter(Order.id == order_id)
            .with_for_update()
            .first()
        )

        if not order:
            raise HTTPException(
                status_code=404,
                detail="Sipariş bulunamadı."
            )

        # İptal edilmiş siparişin stoğu zaten iade edildi.
        # Bu nedenle tekrar stok eklemiyoruz.
        if order.status != "cancelled":

            for item in order.items:

                if item.product_id is None:
                    continue

                stock = (
                    db.query(WarehouseStock)
                    .filter(
                        WarehouseStock.warehouse_id == order.warehouse_id,
                        WarehouseStock.product_id == item.product_id
                    )
                    .with_for_update()
                    .first()
                )

                if stock:
                    stock.quantity += item.quantity
                else:
                    stock = WarehouseStock(
                        warehouse_id=order.warehouse_id,
                        product_id=item.product_id,
                        quantity=item.quantity
                    )
                    db.add(stock)

                product = (
                    db.query(Product)
                    .filter(Product.id == item.product_id)
                    .with_for_update()
                    .first()
                )

                if product:
                    product.stock += item.quantity

        db.delete(order)
        db.commit()

        return {
            "message": "Sipariş silindi. Gerekli stok iadeleri tamamlandı."
        }

    except Exception:
        db.rollback()
        raise
