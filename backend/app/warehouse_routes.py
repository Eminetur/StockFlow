
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Warehouse
from app.schemas import WarehouseCreate, WarehouseResponse
from app.routers.auth import get_current_user, require_manager, require_admin


router = APIRouter(
    prefix="/api/warehouses",
    tags=["Warehouses"],
    dependencies=[Depends(get_current_user)]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# DEPO LİSTELE
@router.get("/", response_model=list[WarehouseResponse])
def get_warehouses(
    db: Session = Depends(get_db)
):
    return db.query(Warehouse).order_by(
        Warehouse.id.desc()
    ).all()


# DEPO DETAY
@router.get("/{warehouse_id}", response_model=WarehouseResponse)
def get_warehouse(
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

    return warehouse


# DEPO EKLE
@router.post("/", response_model=WarehouseResponse, status_code=201)
def create_warehouse(
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    existing = db.query(Warehouse).filter(
        Warehouse.name == warehouse.name
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Bu depo adı zaten kullanılıyor."
        )

    new_warehouse = Warehouse(**warehouse.model_dump())

    db.add(new_warehouse)
    db.commit()
    db.refresh(new_warehouse)

    return new_warehouse


# DEPO GÜNCELLE
@router.put("/{warehouse_id}", response_model=WarehouseResponse)
def update_warehouse(
    warehouse_id: int,
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    existing = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Depo bulunamadı."
        )

    duplicate = db.query(Warehouse).filter(
        Warehouse.name == warehouse.name,
        Warehouse.id != warehouse_id
    ).first()

    if duplicate:
        raise HTTPException(
            status_code=400,
            detail="Bu depo adı başka bir depoda kullanılıyor."
        )

    existing.name = warehouse.name
    existing.address = warehouse.address
    existing.description = warehouse.description

    db.commit()
    db.refresh(existing)

    return existing


# DEPO SİL
@router.delete("/{warehouse_id}")
def delete_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Depo bulunamadı."
        )

    if warehouse.stocks:
        raise HTTPException(
            status_code=400,
            detail="Bu depoda stok kayıtları var. Önce stokları taşımalısın."
        )

    db.delete(warehouse)
    db.commit()

    return {"message": "Depo başarıyla silindi."}
