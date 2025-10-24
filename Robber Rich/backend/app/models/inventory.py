from sqlalchemy import Column, String, Text, Numeric, Boolean, DateTime, ForeignKey, Integer, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
from app.core.database import Base
import enum

class MovementType(str, enum.Enum):
    IN = "in"
    OUT = "out"
    TRANSFER = "transfer"
    ADJUSTMENT = "adjustment"
    RETURN = "return"

class Warehouse(Base):
    __tablename__ = "warehouses"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False, unique=True)
    code = Column(String(20), nullable=False, unique=True)
    address = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    inventory_items = relationship("InventoryItem", back_populates="warehouse")
    stock_movements = relationship("StockMovement", back_populates="warehouse")

class InventoryItem(Base):
    __tablename__ = "inventory_items"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    batch_id = Column(UUID(as_uuid=True), ForeignKey("batches.id"), nullable=True)
    warehouse_id = Column(UUID(as_uuid=True), ForeignKey("warehouses.id"), nullable=False)
    
    # Stock levels
    quantity_on_hand = Column(Numeric(10, 4), nullable=False, default=0)
    quantity_reserved = Column(Numeric(10, 4), nullable=False, default=0)
    quantity_available = Column(Numeric(10, 4), nullable=False, default=0)
    
    # Cost tracking
    unit_cost = Column(Numeric(10, 4), nullable=False, default=0)
    total_value = Column(Numeric(12, 2), nullable=False, default=0)
    
    # Location within warehouse
    location = Column(String(50), nullable=True)  # A1-B2, Shelf 3, etc.
    
    # Timestamps
    last_movement_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    product = relationship("Product", back_populates="inventory_items")
    batch = relationship("Batch", back_populates="inventory_items")
    warehouse = relationship("Warehouse", back_populates="inventory_items")
    stock_movements = relationship("StockMovement", back_populates="inventory_item")

class StockMovement(Base):
    __tablename__ = "stock_movements"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    inventory_item_id = Column(UUID(as_uuid=True), ForeignKey("inventory_items.id"), nullable=False)
    warehouse_id = Column(UUID(as_uuid=True), ForeignKey("warehouses.id"), nullable=False)
    
    # Movement details
    movement_type = Column(Enum(MovementType), nullable=False)
    quantity = Column(Numeric(10, 4), nullable=False)
    unit_cost = Column(Numeric(10, 4), nullable=False, default=0)
    total_cost = Column(Numeric(10, 2), nullable=False, default=0)
    
    # Reference documents
    reference_type = Column(String(50), nullable=True)  # sales_order, purchase_order, production_order, etc.
    reference_id = Column(UUID(as_uuid=True), nullable=True)
    reference_number = Column(String(50), nullable=True)
    
    # Additional info
    reason = Column(String(200), nullable=True)
    notes = Column(Text, nullable=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    inventory_item = relationship("InventoryItem", back_populates="stock_movements")
    warehouse = relationship("Warehouse", back_populates="stock_movements")
    created_by_user = relationship("User")

