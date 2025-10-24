from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import date
from app.models.sales import SalesOrder, SalesOrderItem, Invoice, Payment
from app.schemas.sales import SalesOrderCreate, SalesOrderItemCreate, InvoiceCreate, PaymentCreate

class SalesService:
    def __init__(self, db: Session):
        self.db = db
    
    # Sales Orders
    def get_sales_orders(self, skip: int = 0, limit: int = 100, customer_id: Optional[str] = None, 
                        status: Optional[str] = None, date_from: Optional[date] = None, 
                        date_to: Optional[date] = None) -> List[SalesOrder]:
        """Get sales orders with filters"""
        query = self.db.query(SalesOrder)
        
        if customer_id:
            query = query.filter(SalesOrder.customer_id == customer_id)
        if status:
            query = query.filter(SalesOrder.status == status)
        if date_from:
            query = query.filter(SalesOrder.order_date >= date_from)
        if date_to:
            query = query.filter(SalesOrder.order_date <= date_to)
        
        return query.offset(skip).limit(limit).all()
    
    def get_sales_order_by_id(self, order_id: str) -> Optional[SalesOrder]:
        """Get sales order by ID"""
        return self.db.query(SalesOrder).filter(SalesOrder.id == order_id).first()
    
    def create_sales_order(self, order_data: SalesOrderCreate) -> SalesOrder:
        """Create new sales order"""
        db_order = SalesOrder(**order_data.dict())
        self.db.add(db_order)
        self.db.commit()
        self.db.refresh(db_order)
        return db_order
    
    def update_sales_order(self, order_id: str, order_data: dict) -> SalesOrder:
        """Update sales order"""
        order = self.get_sales_order_by_id(order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Sales order not found")
        
        for field, value in order_data.items():
            setattr(order, field, value)
        
        self.db.commit()
        self.db.refresh(order)
        return order
    
    def add_order_item(self, order_id: str, item_data: SalesOrderItemCreate) -> SalesOrderItem:
        """Add item to sales order"""
        order = self.get_sales_order_by_id(order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Sales order not found")
        
        item_data_dict = item_data.dict()
        item_data_dict['order_id'] = order_id
        db_item = SalesOrderItem(**item_data_dict)
        self.db.add(db_item)
        self.db.commit()
        self.db.refresh(db_item)
        return db_item
    
    def remove_order_item(self, item_id: str) -> bool:
        """Remove item from sales order"""
        item = self.db.query(SalesOrderItem).filter(SalesOrderItem.id == item_id).first()
        if not item:
            raise HTTPException(status_code=404, detail="Order item not found")
        
        self.db.delete(item)
        self.db.commit()
        return True
    
    # Invoices
    def create_invoice(self, invoice_data: InvoiceCreate) -> Invoice:
        """Create invoice from sales order"""
        db_invoice = Invoice(**invoice_data.dict())
        self.db.add(db_invoice)
        self.db.commit()
        self.db.refresh(db_invoice)
        return db_invoice
    
    def get_invoices(self, skip: int = 0, limit: int = 100, customer_id: Optional[str] = None) -> List[Invoice]:
        """Get invoices with optional customer filter"""
        query = self.db.query(Invoice)
        if customer_id:
            query = query.filter(Invoice.customer_id == customer_id)
        return query.offset(skip).limit(limit).all()
    
    def get_invoice_by_id(self, invoice_id: str) -> Optional[Invoice]:
        """Get invoice by ID"""
        return self.db.query(Invoice).filter(Invoice.id == invoice_id).first()
    
    # Payments
    def create_payment(self, payment_data: PaymentCreate) -> Payment:
        """Create payment record"""
        db_payment = Payment(**payment_data.dict())
        self.db.add(db_payment)
        self.db.commit()
        self.db.refresh(db_payment)
        return db_payment
    
    def get_payments(self, skip: int = 0, limit: int = 100, invoice_id: Optional[str] = None) -> List[Payment]:
        """Get payments with optional invoice filter"""
        query = self.db.query(Payment)
        if invoice_id:
            query = query.filter(Payment.invoice_id == invoice_id)
        return query.offset(skip).limit(limit).all()



