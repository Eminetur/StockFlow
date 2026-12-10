
from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional


class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None


class CategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class ProductCreate(BaseModel):
    name: str
    sku: str
    description: Optional[str] = None
    price: float = 0
    stock: int = 0
    min_stock: int = 0
    unit: str = "Adet"
    category_id: Optional[int] = None


class ProductResponse(BaseModel):
    id: int
    name: str
    sku: str
    description: Optional[str] = None
    price: float
    stock: int
    min_stock: int
    unit: str
    is_active: bool
    category_id: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


# ==========================================
# WAREHOUSE SCHEMAS
# ==========================================

class WarehouseCreate(BaseModel):
    name: str
    address: Optional[str] = None
    description: Optional[str] = None


class WarehouseResponse(BaseModel):
    id: int
    name: str
    address: Optional[str] = None
    description: Optional[str] = None
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


# ==========================================
# WAREHOUSE STOCK SCHEMAS
# ==========================================

class WarehouseStockCreate(BaseModel):
    product_id: int
    quantity: int


class WarehouseStockResponse(BaseModel):
    id: int
    warehouse_id: int
    product_id: int
    quantity: int

    model_config = ConfigDict(from_attributes=True)


# ==========================================
# STOCK MOVEMENT SCHEMAS
# ==========================================

class StockMovementCreate(BaseModel):
    request_id: str
    warehouse_id: int
    product_id: int
    movement_type: str
    quantity: int
    destination_warehouse_id: Optional[int] = None
    description: Optional[str] = None


class StockMovementResponse(BaseModel):
    id: int
    request_id: Optional[str] = None
    warehouse_id: int
    destination_warehouse_id: Optional[int] = None
    product_id: int
    movement_type: str
    quantity: int
    description: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


# ==========================================
# ORDER SCHEMAS
# ==========================================

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int


class OrderCreate(BaseModel):
    order_no: str
    customer_name: str
    customer_phone: Optional[str] = None
    customer_email: Optional[str] = None
    status: str = "pending"
    payment_status: str = "pending"
    notes: Optional[str] = None
    warehouse_id: int
    items: list[OrderItemCreate]


class OrderItemResponse(BaseModel):
    id: int
    product_id: Optional[int] = None
    product_name: str
    quantity: int
    unit_price: float
    line_total: float

    model_config = ConfigDict(from_attributes=True)

class OrderResponse(BaseModel):
    id: int
    order_no: str
    customer_name: str
    customer_phone: Optional[str] = None
    customer_email: Optional[str] = None
    warehouse_id: int
    status: str
    payment_status: str
    total_amount: float
    notes: Optional[str] = None
    created_at: Optional[datetime] = None
    items: list[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)


class OrderStatusUpdate(BaseModel):
    status: str
    payment_status: Optional[str] = None

class UserCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    password: str
    role: str = "employee"
    status: str = "active"


class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    role: str
    status: str
    last_login: Optional[datetime] = None
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
