from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from decimal import Decimal
from app.models.product import ProductType

class ProductCategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class ProductCategoryCreate(ProductCategoryBase):
    pass

class ProductCategoryResponse(ProductCategoryBase):
    id: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class ProductVariantBase(BaseModel):
    variant_name: str
    variant_value: str
    sku_suffix: Optional[str] = None
    cost_price: Optional[Decimal] = None
    selling_price: Optional[Decimal] = None
    wholesale_price: Optional[Decimal] = None
    weight: Optional[Decimal] = None
    barcode: Optional[str] = None

class ProductVariantCreate(ProductVariantBase):
    pass

class ProductVariantResponse(ProductVariantBase):
    id: str
    product_id: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class ProductBase(BaseModel):
    sku: str
    name: str
    description: Optional[str] = None
    product_type: ProductType
    category_id: Optional[str] = None
    cost_price: Decimal = Decimal('0')
    selling_price: Decimal = Decimal('0')
    wholesale_price: Optional[Decimal] = None
    weight: Optional[Decimal] = None
    dimensions: Optional[str] = None
    barcode: Optional[str] = None
    min_stock_level: int = 0
    max_stock_level: int = 1000
    reorder_point: int = 10
    is_trackable: bool = True

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    sku: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    product_type: Optional[ProductType] = None
    category_id: Optional[str] = None
    cost_price: Optional[Decimal] = None
    selling_price: Optional[Decimal] = None
    wholesale_price: Optional[Decimal] = None
    weight: Optional[Decimal] = None
    dimensions: Optional[str] = None
    barcode: Optional[str] = None
    min_stock_level: Optional[int] = None
    max_stock_level: Optional[int] = None
    reorder_point: Optional[int] = None
    is_trackable: Optional[bool] = None
    is_active: Optional[bool] = None

class ProductResponse(ProductBase):
    id: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
    category: Optional[ProductCategoryResponse] = None
    variants: List[ProductVariantResponse] = []
    
    class Config:
        from_attributes = True

