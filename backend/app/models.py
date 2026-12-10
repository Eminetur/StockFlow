
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Boolean,
    ForeignKey,
    DateTime,
    UniqueConstraint
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


# ==========================================
# CATEGORY MODEL
# ==========================================

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(String(255), nullable=True)

    products = relationship(
        "Product",
        back_populates="category"
    )


# ==========================================
# PRODUCT MODEL
# ==========================================

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    sku = Column(String(100), unique=True, nullable=False)
    description = Column(String(500), nullable=True)

    price = Column(Float, default=0, nullable=False)
    stock = Column(Integer, default=0, nullable=False)
    min_stock = Column(Integer, default=0, nullable=False)
    unit = Column(String(30), default="Adet", nullable=False)

    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.id"),
        nullable=True
    )

    category = relationship(
        "Category",
        back_populates="products"
    )

    warehouse_stocks = relationship(
        "WarehouseStock",
        back_populates="product"
    )


# ==========================================
# WAREHOUSE MODEL
# ==========================================

class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), unique=True, nullable=False)
    address = Column(String(255), nullable=True)
    description = Column(String(500), nullable=True)

    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    stocks = relationship(
        "WarehouseStock",
        back_populates="warehouse"
    )


# ==========================================
# WAREHOUSE STOCK MODEL
# ==========================================

class WarehouseStock(Base):
    __tablename__ = "warehouse_stocks"

    __table_args__ = (
        UniqueConstraint(
            "warehouse_id",
            "product_id",
            name="uq_warehouse_product"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.id"),
        nullable=False
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )

    quantity = Column(Integer, default=0, nullable=False)

    warehouse = relationship(
        "Warehouse",
        back_populates="stocks"
    )

    product = relationship(
        "Product",
        back_populates="warehouse_stocks"
    )


# ==========================================
# STOCK MOVEMENT MODEL
# ==========================================

class StockMovement(Base):
    __tablename__ = "stock_movements"

    id = Column(Integer, primary_key=True, index=True)
    request_id = Column(String(36), unique=True, nullable=True)

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.id"),
        nullable=False
    )

    destination_warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.id"),
        nullable=True
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )

    movement_type = Column(String(20), nullable=False)
    quantity = Column(Integer, nullable=False)
    description = Column(String(500), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    warehouse = relationship(
        "Warehouse",
        foreign_keys=[warehouse_id]
    )

    destination_warehouse = relationship(
        "Warehouse",
        foreign_keys=[destination_warehouse_id]
    )

    product = relationship("Product")


# ==========================================
# ORDER MODEL
# ==========================================

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_no = Column(String(50), unique=True, nullable=False)

    customer_name = Column(String(150), nullable=False)
    customer_phone = Column(String(30), nullable=True)
    customer_email = Column(String(150), nullable=True)

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.id"),
        nullable=False
    )

    warehouse = relationship("Warehouse")

    status = Column(
        String(30),
        default="pending",
        nullable=False
    )

    payment_status = Column(
        String(30),
        default="pending",
        nullable=False
    )

    total_amount = Column(Float, default=0, nullable=False)
    notes = Column(String(500), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    items = relationship(
        "OrderItem",
        back_populates="order",
        cascade="all, delete-orphan"
    )


# ==========================================
# ORDER ITEM MODEL
# ==========================================

class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.id"),
        nullable=False
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id", ondelete="SET NULL"),
        nullable=True
    )

    # Sipariş anındaki ürün bilgilerini korur
    product_name = Column(String(150), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    line_total = Column(Float, nullable=False)

    order = relationship(
        "Order",
        back_populates="items"
    )

    product = relationship("Product")

# ==========================================
# USER MODEL
# ==========================================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    phone = Column(String(30), nullable=True)

    # Şifre düz metin tutulmayacak.
    password_hash = Column(String(255), nullable=True)

    role = Column(String(30), default="employee", nullable=False)
    status = Column(String(20), default="active", nullable=False)

    last_login = Column(DateTime(timezone=True), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    # ==========================================
# COMPANY SETTINGS MODEL
# ==========================================

class CompanySettings(Base):
    __tablename__ = "company_settings"

    id = Column(Integer, primary_key=True, index=True)

    company_name = Column(String(150), nullable=False, default="")
    company_email = Column(String(150), nullable=True)
    company_phone = Column(String(30), nullable=True)
    tax_number = Column(String(50), nullable=True)
    address = Column(String(500), nullable=True)

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )


class UserSession(Base):
    __tablename__ = "user_sessions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    token_jti = Column(String(100), unique=True, nullable=False, index=True)
    device_name = Column(String(150), nullable=True)
    user_agent = Column(String(500), nullable=True)
    ip_address = Column(String(50), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    expires_at = Column(DateTime(timezone=True), nullable=False)
    revoked_at = Column(DateTime(timezone=True), nullable=True)
