from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from decimal import Decimal
from app.models.inventory import MovementType

class WarehouseBase(BaseModel):
    name: str
    code: str
    address: Optional[str] = None

class WarehouseCreate(WarehouseBase):
    pass

class WarehouseResponse(WarehouseBase):
    id: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class InventoryItemResponse(BaseModel):
    id: str
    product_id: str
    batch_id: Optional[str] = None
    warehouse_id: str
    quantity_on_hand: Decimal
    quantity_reserved: Decimal
    quantity_available: Decimal
    unit_cost: Decimal
    total_value: Decimal
    location: Optional[str] = None
    last_movement_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class StockMovementBase(BaseModel):
    inventory_item_id: str
    warehouse_id: str
    movement_type: MovementType
    quantity: Decimal
    unit_cost: Decimal = Decimal('0')
    total_cost: Decimal = Decimal('0')
    reference_type: Optional[str] = None
    reference_id: Optional[str] = None
    reference_number: Optional[str] = None
    reason: Optional[str] = None
    notes: Optional[str] = None

class StockMovementCreate(StockMovementBase):
    pass

class StockMovementResponse(StockMovementBase):
    id: str
    created_by: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

