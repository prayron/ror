from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from app.core.database import get_db
from app.core.security import get_current_user, require_role
from app.models.user import User, UserRole
from app.models.sales import SalesOrder, SalesOrderItem, Invoice, Payment
from app.schemas.sales import (
    SalesOrderCreate, SalesOrderUpdate, SalesOrderResponse,
    SalesOrderItemCreate, SalesOrderItemResponse,
    InvoiceCreate, InvoiceResponse,
    PaymentCreate, PaymentResponse
)

router = APIRouter()

# Sales Orders
@router.get("/orders", response_model=List[SalesOrderResponse])
async def get_sales_orders(
    skip: int = 0,
    limit: int = 100,
    customer_id: Optional[str] = None,
    status: Optional[str] = None,
    order_date_from: Optional[date] = None,
    order_date_to: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all sales orders with optional filters"""
    query = db.query(SalesOrder)
    
    if customer_id:
        query = query.filter(SalesOrder.customer_id == customer_id)
    if status:
        query = query.filter(SalesOrder.status == status)
    if order_date_from:
        query = query.filter(SalesOrder.order_date >= order_date_from)
    if order_date_to:
        query = query.filter(SalesOrder.order_date <= order_date_to)
    
    orders = query.offset(skip).limit(limit).all()
    return orders

@router.get("/orders/{order_id}", response_model=SalesOrderResponse)
async def get_sales_order(
    order_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get sales order by ID"""
    order = db.query(SalesOrder).filter(SalesOrder.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Sales order not found")
    return order

@router.post("/orders", response_model=SalesOrderResponse)
async def create_sales_order(
    order_data: SalesOrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SALES, UserRole.MANAGER]))
):
    """Create new sales order"""
    order = SalesOrder(created_by=current_user.id, **order_data.dict())
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

@router.put("/orders/{order_id}", response_model=SalesOrderResponse)
async def update_sales_order(
    order_id: str,
    order_update: SalesOrderUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SALES, UserRole.MANAGER]))
):
    """Update sales order"""
    order = db.query(SalesOrder).filter(SalesOrder.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Sales order not found")
    
    update_data = order_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(order, field, value)
    
    db.commit()
    db.refresh(order)
    return order

# Sales Order Items
@router.get("/orders/{order_id}/items", response_model=List[SalesOrderItemResponse])
async def get_sales_order_items(
    order_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get items for a sales order"""
    items = db.query(SalesOrderItem).filter(SalesOrderItem.sales_order_id == order_id).all()
    return items

@router.post("/orders/{order_id}/items", response_model=SalesOrderItemResponse)
async def add_sales_order_item(
    order_id: str,
    item_data: SalesOrderItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SALES, UserRole.MANAGER]))
):
    """Add item to sales order"""
    order = db.query(SalesOrder).filter(SalesOrder.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Sales order not found")
    
    item_data_dict = item_data.dict()
    item_data_dict['sales_order_id'] = order_id
    item = SalesOrderItem(**item_data_dict)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.put("/items/{item_id}", response_model=SalesOrderItemResponse)
async def update_sales_order_item(
    item_id: str,
    item_update: SalesOrderItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SALES, UserRole.MANAGER]))
):
    """Update sales order item"""
    item = db.query(SalesOrderItem).filter(SalesOrderItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Sales order item not found")
    
    update_data = item_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)
    
    db.commit()
    db.refresh(item)
    return item

@router.delete("/items/{item_id}")
async def delete_sales_order_item(
    item_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SALES, UserRole.MANAGER]))
):
    """Delete sales order item"""
    item = db.query(SalesOrderItem).filter(SalesOrderItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Sales order item not found")
    
    db.delete(item)
    db.commit()
    return {"message": "Sales order item deleted successfully"}

# Invoices
@router.get("/invoices", response_model=List[InvoiceResponse])
async def get_invoices(
    skip: int = 0,
    limit: int = 100,
    customer_id: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all invoices with optional filters"""
    query = db.query(Invoice)
    
    if customer_id:
        query = query.filter(Invoice.customer_id == customer_id)
    if status:
        query = query.filter(Invoice.status == status)
    
    invoices = query.offset(skip).limit(limit).all()
    return invoices

@router.get("/invoices/{invoice_id}", response_model=InvoiceResponse)
async def get_invoice(
    invoice_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get invoice by ID"""
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice

@router.post("/invoices", response_model=InvoiceResponse)
async def create_invoice(
    invoice_data: InvoiceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SALES, UserRole.MANAGER]))
):
    """Create new invoice"""
    invoice = Invoice(created_by=current_user.id, **invoice_data.dict())
    db.add(invoice)
    db.commit()
    db.refresh(invoice)
    return invoice

# Payments
@router.get("/payments", response_model=List[PaymentResponse])
async def get_payments(
    skip: int = 0,
    limit: int = 100,
    invoice_id: Optional[str] = None,
    customer_id: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all payments with optional filters"""
    query = db.query(Payment)
    
    if invoice_id:
        query = query.filter(Payment.invoice_id == invoice_id)
    if customer_id:
        query = query.filter(Payment.customer_id == customer_id)
    
    payments = query.offset(skip).limit(limit).all()
    return payments

@router.get("/payments/{payment_id}", response_model=PaymentResponse)
async def get_payment(
    payment_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get payment by ID"""
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment

@router.post("/payments", response_model=PaymentResponse)
async def create_payment(
    payment_data: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SALES, UserRole.MANAGER]))
):
    """Create new payment"""
    payment = Payment(created_by=current_user.id, **payment_data.dict())
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment

