from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Category, Product
from app.schemas import CategoryCreate, CategoryResponse
from app.routers.auth import get_current_user, require_manager, require_admin

router = APIRouter(
    prefix="/api/categories",
    tags=["Categories"],
    dependencies=[Depends(get_current_user)]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    return db.query(Category).order_by(Category.id.desc()).all()


@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if not category:
        raise HTTPException(status_code=404, detail="Kategori bulunamadı.")

    return category


@router.post("/", response_model=CategoryResponse, status_code=201)
def create_category(
    data: CategoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    existing = db.query(Category).filter(
        Category.name == data.name
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Bu kategori zaten mevcut.")

    category = Category(
        name=data.name,
        description=data.description
    )

    db.add(category)
    db.commit()
    db.refresh(category)

    return category


@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int,
    data: CategoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if not category:
        raise HTTPException(status_code=404, detail="Kategori bulunamadı.")

    duplicate = db.query(Category).filter(
        Category.name == data.name,
        Category.id != category_id
    ).first()

    if duplicate:
        raise HTTPException(status_code=400, detail="Bu kategori adı kullanılıyor.")

    category.name = data.name
    category.description = data.description

    db.commit()
    db.refresh(category)

    return category


@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if not category:
        raise HTTPException(status_code=404, detail="Kategori bulunamadı.")

    products = db.query(Product).filter(
        Product.category_id == category_id
    ).first()

    if products:
        raise HTTPException(
            status_code=400,
            detail="Bu kategoriye bağlı ürünler var. Önce ürünlerin kategorisini değiştirin."
        )

    db.delete(category)
    db.commit()

    return {"message": "Kategori başarıyla silindi."}
