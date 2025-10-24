from sqlalchemy import Column, String, Text, Numeric, Boolean, DateTime, ForeignKey, Integer, Enum, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime, date
from app.core.database import Base
import enum

class BatchStatus(str, enum.Enum):
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    QUALITY_CHECK = "quality_check"
    APPROVED = "approved"
    REJECTED = "rejected"
    RECALLED = "recalled"

class ProductionOrder(Base):
    __tablename__ = "production_orders"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_number = Column(String(50), unique=True, nullable=False, index=True)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    recipe_id = Column(UUID(as_uuid=True), ForeignKey("recipes.id"), nullable=True)
    quantity = Column(Integer, nullable=False)
    planned_start_date = Column(DateTime, nullable=True)
    planned_end_date = Column(DateTime, nullable=True)
    actual_start_date = Column(DateTime, nullable=True)
    actual_end_date = Column(DateTime, nullable=True)
    
    status = Column(Enum(BatchStatus), default=BatchStatus.PLANNED)
    priority = Column(Integer, default=1)  # 1=Low, 2=Medium, 3=High
    
    notes = Column(Text, nullable=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    product = relationship("Product")
    recipe = relationship("Recipe")
    created_by_user = relationship("User", back_populates="production_orders")
    batches = relationship("Batch", back_populates="production_order")

class Batch(Base):
    __tablename__ = "batches"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    batch_number = Column(String(50), unique=True, nullable=False, index=True)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    production_order_id = Column(UUID(as_uuid=True), ForeignKey("production_orders.id"), nullable=True)
    recipe_id = Column(UUID(as_uuid=True), ForeignKey("recipes.id"), nullable=True)
    
    # Batch details
    quantity_produced = Column(Integer, nullable=False)
    quantity_remaining = Column(Integer, nullable=False)
    unit_cost = Column(Numeric(10, 4), nullable=False, default=0)
    total_cost = Column(Numeric(12, 2), nullable=False, default=0)
    
    # Dates
    production_date = Column(Date, nullable=False, default=date.today)
    expiry_date = Column(Date, nullable=True)
    best_before_date = Column(Date, nullable=True)
    
    # Quality control
    status = Column(Enum(BatchStatus), default=BatchStatus.COMPLETED)
    quality_notes = Column(Text, nullable=True)
    quality_checked_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    quality_checked_at = Column(DateTime, nullable=True)
    
    # Traceability
    qr_code = Column(String(100), nullable=True, unique=True)
    recall_reason = Column(Text, nullable=True)
    is_recalled = Column(Boolean, default=False)
    recalled_at = Column(DateTime, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    product = relationship("Product", back_populates="batches")
    production_order = relationship("ProductionOrder", back_populates="batches")
    recipe = relationship("Recipe")
    quality_checker = relationship("User")
    ingredients = relationship("BatchIngredient", back_populates="batch", cascade="all, delete-orphan")
    inventory_items = relationship("InventoryItem", back_populates="batch")

class BatchIngredient(Base):
    __tablename__ = "batch_ingredients"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    batch_id = Column(UUID(as_uuid=True), ForeignKey("batches.id"), nullable=False)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    
    # Ingredient details
    quantity_used = Column(Numeric(10, 4), nullable=False)
    unit = Column(String(20), nullable=False)  # kg, g, ml, etc.
    unit_cost = Column(Numeric(10, 4), nullable=False, default=0)
    total_cost = Column(Numeric(10, 2), nullable=False, default=0)
    
    # Supplier info
    supplier_id = Column(UUID(as_uuid=True), ForeignKey("suppliers.id"), nullable=True)
    supplier_batch = Column(String(50), nullable=True)
    supplier_expiry = Column(Date, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    batch = relationship("Batch", back_populates="ingredients")
    product = relationship("Product")
    supplier = relationship("Supplier")

