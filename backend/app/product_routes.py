
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Product, Category, WarehouseStock
from app.schemas import ProductCreate, ProductResponse

router = APIRouter(
    prefix="/api/products",
    tags=["Products"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ==========================================
# GET ALL PRODUCTS
# ==========================================

@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return (
        db.query(Product)
        .filter(Product.is_active == True)
        .order_by(Product.id.desc())
        .all()
    )


# ==========================================
# GET PRODUCT
# ==========================================

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Ürün bulunamadı."
        )

    return product


# ==========================================
# CREATE PRODUCT
# ==========================================

@router.post("/", response_model=ProductResponse, status_code=201)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Product).filter(
        Product.sku == product.sku
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Bu stok kodu zaten kullanılıyor."
        )

    if product.category_id is not None:
        category = db.query(Category).filter(
            Category.id == product.category_id
        ).first()

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Kategori bulunamadı."
            )

    if product.price < 0 or product.min_stock < 0:
        raise HTTPException(
            status_code=400,
            detail="Fiyat ve minimum stok negatif olamaz."
        )

    # Stok başlangıçta sıfırdır.
    # İlk stok depo üzerinden ayrıca eklenecektir.
    product_data = product.model_dump(exclude={"stock"})

    new_product = Product(
        **product_data,
        stock=0
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


# ==========================================
# UPDATE PRODUCT
# ==========================================

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Ürün bulunamadı."
        )

    if product.price < 0 or product.min_stock < 0:
        raise HTTPException(
            status_code=400,
            detail="Fiyat ve minimum stok negatif olamaz."
        )

    if product.category_id is not None:
        category = db.query(Category).filter(
            Category.id == product.category_id
        ).first()

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Kategori bulunamadı."
            )

    duplicate_sku = db.query(Product).filter(
        Product.sku == product.sku,
        Product.id != product_id
    ).first()

    if duplicate_sku:
        raise HTTPException(
            status_code=400,
            detail="Bu stok kodu başka bir üründe kullanılıyor."
        )

    # Stok miktarını doğrudan değiştirmiyoruz.
    product_data = product.model_dump(exclude={"stock"})

    for key, value in product_data.items():
        setattr(existing, key, value)

    db.commit()
    db.refresh(existing)

    return existing


# ==========================================
# DELETE PRODUCT (SOFT DELETE)
# ==========================================

# ==========================================
# DELETE PRODUCT (SOFT DELETE)
# ==========================================

@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    try:
        product = db.query(Product).filter(
            Product.id == product_id,
            Product.is_active == True
        ).first()

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Ürün bulunamadı."
            )

        # Ürünün depolardaki stok kayıtlarını kontrol et
        warehouse_stocks = db.query(WarehouseStock).filter(
            WarehouseStock.product_id == product_id
        ).all()

        total_stock = sum(
            stock.quantity for stock in warehouse_stocks
        )

        # Stok varsa ürünün pasife alınmasını engelle
        if total_stock > 0:
            raise HTTPException(
                status_code=400,
                detail=f"Bu ürünün depolarda toplam {total_stock} adet stoğu var. Önce stokları sıfırlamalısınız."
            )

        # Stok yoksa ürünü pasife al
        product.is_active = False

        db.commit()

        return {
            "message": "Ürün başarıyla pasife alındı."
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception as error:
        db.rollback()
        print("Ürün silme hatası:", error)

        raise HTTPException(
            status_code=500,
            detail="Ürün silinirken bir hata oluştu."
        )
