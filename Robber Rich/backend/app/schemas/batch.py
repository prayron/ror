from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional, List
from decimal import Decimal
from app.models.batch import BatchStatus, ProductionStatus

class BatchIngredientBase(BaseModel):
    ingredient_id: str
    quantity_required: Decimal
    quantity_used: Decimal = Decimal('0')
    unit_cost: Decimal = Decimal('0')
    total_cost: Decimal = Decimal('0')

class BatchIngredientCreate(BatchIngredientBase):
    pass

class BatchIngredientResponse(BatchIngredientBase):
    id: str
    batch_id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class BatchBase(BaseModel):
    batch_number: str
    product_id: str
    production_date: date
    expiry_date: Optional[date] = None
    quantity_produced: Decimal
    quantity_remaining: Decimal
    unit_cost: Decimal = Decimal('0')
    total_cost: Decimal = Decimal('0')
    status: BatchStatus = BatchStatus.PENDING
    notes: Optional[str] = None

class BatchCreate(BatchBase):
    ingredients: List[BatchIngredientCreate] = []

class BatchUpdate(BaseModel):
    status: Optional[BatchStatus] = None
    quantity_remaining: Optional[Decimal] = None
    notes: Optional[str] = None

class BatchResponse(BatchBase):
    id: str
    created_by: str
    created_at: datetime
    updated_at: datetime
    ingredients: List[BatchIngredientResponse] = []
    
    class Config:
        from_attributes = True

class ProductionOrderBase(BaseModel):
    order_number: str
    product_id: str
    quantity_ordered: Decimal
    production_date: date
    due_date: Optional[date] = None
    priority: int = 1
    notes: Optional[str] = None

class ProductionOrderCreate(ProductionOrderBase):
    pass

class ProductionOrderUpdate(BaseModel):
    status: Optional[ProductionStatus] = None
    quantity_produced: Optional[Decimal] = None
    notes: Optional[str] = None

class ProductionOrderResponse(ProductionOrderBase):
    id: str
    status: ProductionStatus
    quantity_produced: Decimal = Decimal('0')
    created_by: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True