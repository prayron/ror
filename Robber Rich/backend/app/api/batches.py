from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from app.core.database import get_db
from app.core.security import get_current_user, require_role
from app.models.user import User, UserRole
from app.models.batch import Batch, ProductionOrder, BatchIngredient
from app.schemas.batch import (
    BatchCreate, BatchUpdate, BatchResponse,
    ProductionOrderCreate, ProductionOrderUpdate, ProductionOrderResponse,
    BatchIngredientCreate, BatchIngredientResponse
)

router = APIRouter()

# Production Orders
@router.get("/production-orders", response_model=List[ProductionOrderResponse])
async def get_production_orders(
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all production orders"""
    query = db.query(ProductionOrder)
    if status:
        query = query.filter(ProductionOrder.status == status)
    
    orders = query.offset(skip).limit(limit).all()
    return orders

@router.get("/production-orders/{order_id}", response_model=ProductionOrderResponse)
async def get_production_order(
    order_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get production order by ID"""
    order = db.query(ProductionOrder).filter(ProductionOrder.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Production order not found")
    return order

@router.post("/production-orders", response_model=ProductionOrderResponse)
async def create_production_order(
    order_data: ProductionOrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.PRODUCTION, UserRole.MANAGER]))
):
    """Create new production order"""
    order = ProductionOrder(created_by=current_user.id, **order_data.dict())
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

@router.put("/production-orders/{order_id}", response_model=ProductionOrderResponse)
async def update_production_order(
    order_id: str,
    order_update: ProductionOrderUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.PRODUCTION, UserRole.MANAGER]))
):
    """Update production order"""
    order = db.query(ProductionOrder).filter(ProductionOrder.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Production order not found")
    
    update_data = order_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(order, field, value)
    
    db.commit()
    db.refresh(order)
    return order

@router.delete("/production-orders/{order_id}")
async def delete_production_order(
    order_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER]))
):
    """Delete production order"""
    order = db.query(ProductionOrder).filter(ProductionOrder.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Production order not found")
    
    db.delete(order)
    db.commit()
    return {"message": "Production order deleted successfully"}

# Batches
@router.get("/", response_model=List[BatchResponse])
async def get_batches(
    skip: int = 0,
    limit: int = 100,
    product_id: Optional[str] = None,
    status: Optional[str] = None,
    production_date_from: Optional[date] = None,
    production_date_to: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all batches with optional filters"""
    query = db.query(Batch)
    
    if product_id:
        query = query.filter(Batch.product_id == product_id)
    if status:
        query = query.filter(Batch.status == status)
    if production_date_from:
        query = query.filter(Batch.production_date >= production_date_from)
    if production_date_to:
        query = query.filter(Batch.production_date <= production_date_to)
    
    batches = query.offset(skip).limit(limit).all()
    return batches

@router.get("/{batch_id}", response_model=BatchResponse)
async def get_batch(
    batch_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get batch by ID"""
    batch = db.query(Batch).filter(Batch.id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Batch not found")
    return batch

@router.post("/", response_model=BatchResponse)
async def create_batch(
    batch_data: BatchCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.PRODUCTION, UserRole.MANAGER]))
):
    """Create new batch"""
    batch = Batch(created_by=current_user.id, **batch_data.dict())
    db.add(batch)
    db.commit()
    db.refresh(batch)
    return batch

@router.put("/{batch_id}", response_model=BatchResponse)
async def update_batch(
    batch_id: str,
    batch_update: BatchUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.PRODUCTION, UserRole.MANAGER]))
):
    """Update batch"""
    batch = db.query(Batch).filter(Batch.id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Batch not found")
    
    update_data = batch_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(batch, field, value)
    
    db.commit()
    db.refresh(batch)
    return batch

@router.delete("/{batch_id}")
async def delete_batch(
    batch_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER]))
):
    """Delete batch"""
    batch = db.query(Batch).filter(Batch.id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Batch not found")
    
    db.delete(batch)
    db.commit()
    return {"message": "Batch deleted successfully"}

# Batch Ingredients
@router.get("/{batch_id}/ingredients", response_model=List[BatchIngredientResponse])
async def get_batch_ingredients(
    batch_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get ingredients for a batch"""
    ingredients = db.query(BatchIngredient).filter(BatchIngredient.batch_id == batch_id).all()
    return ingredients

@router.post("/{batch_id}/ingredients", response_model=BatchIngredientResponse)
async def add_batch_ingredient(
    batch_id: str,
    ingredient_data: BatchIngredientCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.PRODUCTION, UserRole.MANAGER]))
):
    """Add ingredient to batch"""
    batch = db.query(Batch).filter(Batch.id == batch_id).first()
    if not batch:
        raise HTTPException(status_code=404, detail="Batch not found")
    
    ingredient_data_dict = ingredient_data.dict()
    ingredient_data_dict['batch_id'] = batch_id
    ingredient = BatchIngredient(**ingredient_data_dict)
    db.add(ingredient)
    db.commit()
    db.refresh(ingredient)
    return ingredient

@router.put("/ingredients/{ingredient_id}", response_model=BatchIngredientResponse)
async def update_batch_ingredient(
    ingredient_id: str,
    ingredient_data: BatchIngredientCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.PRODUCTION, UserRole.MANAGER]))
):
    """Update batch ingredient"""
    ingredient = db.query(BatchIngredient).filter(BatchIngredient.id == ingredient_id).first()
    if not ingredient:
        raise HTTPException(status_code=404, detail="Batch ingredient not found")
    
    for field, value in ingredient_data.dict().items():
        setattr(ingredient, field, value)
    
    db.commit()
    db.refresh(ingredient)
    return ingredient

@router.delete("/ingredients/{ingredient_id}")
async def delete_batch_ingredient(
    ingredient_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER]))
):
    """Delete batch ingredient"""
    ingredient = db.query(BatchIngredient).filter(BatchIngredient.id == ingredient_id).first()
    if not ingredient:
        raise HTTPException(status_code=404, detail="Batch ingredient not found")
    
    db.delete(ingredient)
    db.commit()
    return {"message": "Batch ingredient deleted successfully"}