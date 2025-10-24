from sqlalchemy import Column, String, Text, Numeric, Boolean, DateTime, ForeignKey, Integer, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
from app.core.database import Base
import enum

class ProductCategory(Base):
    __tablename__ = "product_categories"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    products = relationship("Product", back_populates="category")

class ProductType(str, enum.Enum):
    FINISHED_GOOD = "finished_good"
    RAW_MATERIAL = "raw_material"
    PACKAGING = "packaging"
    CONSUMABLE = "consumable"

class Product(Base):
    __tablename__ = "products"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    sku = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    product_type = Column(Enum(ProductType), nullable=False)
    category_id = Column(UUID(as_uuid=True), ForeignKey("product_categories.id"))
    
    # Pricing
    cost_price = Column(Numeric(10, 2), nullable=False, default=0)
    selling_price = Column(Numeric(10, 2), nullable=False, default=0)
    wholesale_price = Column(Numeric(10, 2), nullable=True)
    
    # Physical properties
    weight = Column(Numeric(8, 3), nullable=True)  # in grams
    dimensions = Column(String(50), nullable=True)  # LxWxH
    barcode = Column(String(50), nullable=True, unique=True)
    
    # Inventory
    min_stock_level = Column(Integer, default=0)
    max_stock_level = Column(Integer, default=1000)
    reorder_point = Column(Integer, default=10)
    
    # Status
    is_active = Column(Boolean, default=True)
    is_trackable = Column(Boolean, default=True)  # For batch tracking
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    category = relationship("ProductCategory", back_populates="products")
    variants = relationship("ProductVariant", back_populates="product", cascade="all, delete-orphan")
    batches = relationship("Batch", back_populates="product")
    inventory_items = relationship("InventoryItem", back_populates="product")
    sales_order_items = relationship("SalesOrderItem", back_populates="product")
    purchase_order_items = relationship("PurchaseOrderItem", back_populates="product")
    recipe_ingredients = relationship("RecipeIngredient", back_populates="product")

class ProductVariant(Base):
    __tablename__ = "product_variants"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    variant_name = Column(String(100), nullable=False)  # e.g., "Dark Chocolate 70%"
    variant_value = Column(String(100), nullable=False)  # e.g., "70%"
    sku_suffix = Column(String(20), nullable=True)  # e.g., "-70"
    
    # Pricing overrides
    cost_price = Column(Numeric(10, 2), nullable=True)
    selling_price = Column(Numeric(10, 2), nullable=True)
    wholesale_price = Column(Numeric(10, 2), nullable=True)
    
    # Physical properties
    weight = Column(Numeric(8, 3), nullable=True)
    barcode = Column(String(50), nullable=True, unique=True)
    
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    product = relationship("Product", back_populates="variants")

