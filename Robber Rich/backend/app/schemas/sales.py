from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional, List
from decimal import Decimal
from app.models.sales import OrderStatus, PaymentStatus, PaymentMethod

class SalesOrderItemBase(BaseModel):
    product_id: str
    batch_id: Optional[str] = None
    quantity: Decimal
    unit_price: Decimal
    discount_amount: Decimal = Decimal('0')
    discount_percentage: Decimal = Decimal('0')
    tax_amount: Decimal = Decimal('0')

class SalesOrderItemCreate(SalesOrderItemBase):
    pass

class SalesOrderItemResponse(SalesOrderItemBase):
    id: str
    sales_order_id: str
    line_total: Decimal
    quantity_shipped: Decimal = Decimal('0')
    quantity_delivered: Decimal = Decimal('0')
    created_at: datetime
    
    class Config:
        from_attributes = True

class SalesOrderBase(BaseModel):
    order_number: str
    customer_id: str
    order_date: date
    delivery_date: Optional[date] = None
    subtotal: Decimal = Decimal('0')
    discount_amount: Decimal = Decimal('0')
    discount_percentage: Decimal = Decimal('0')
    tax_amount: Decimal = Decimal('0')
    tax_percentage: Decimal = Decimal('0')
    shipping_cost: Decimal = Decimal('0')
    payment_method: Optional[PaymentMethod] = None
    notes: Optional[str] = None
    internal_notes: Optional[str] = None

class SalesOrderCreate(SalesOrderBase):
    pass

class SalesOrderUpdate(BaseModel):
    delivery_date: Optional[date] = None
    status: Optional[OrderStatus] = None
    payment_status: Optional[PaymentStatus] = None
    subtotal: Optional[Decimal] = None
    discount_amount: Optional[Decimal] = None
    discount_percentage: Optional[Decimal] = None
    tax_amount: Optional[Decimal] = None
    tax_percentage: Optional[Decimal] = None
    shipping_cost: Optional[Decimal] = None
    payment_method: Optional[PaymentMethod] = None
    notes: Optional[str] = None
    internal_notes: Optional[str] = None

class SalesOrderResponse(SalesOrderBase):
    id: str
    status: OrderStatus
    payment_status: PaymentStatus
    total_amount: Decimal
    paid_amount: Decimal = Decimal('0')
    due_amount: Decimal = Decimal('0')
    created_by: str
    created_at: datetime
    updated_at: datetime
    items: List[SalesOrderItemResponse] = []
    
    class Config:
        from_attributes = True

class InvoiceBase(BaseModel):
    invoice_number: str
    sales_order_id: Optional[str] = None
    customer_id: str
    invoice_date: date
    due_date: Optional[date] = None
    subtotal: Decimal = Decimal('0')
    discount_amount: Decimal = Decimal('0')
    tax_amount: Decimal = Decimal('0')
    shipping_cost: Decimal = Decimal('0')
    notes: Optional[str] = None
    terms_conditions: Optional[str] = None

class InvoiceCreate(InvoiceBase):
    pass

class InvoiceResponse(InvoiceBase):
    id: str
    status: PaymentStatus
    total_amount: Decimal
    paid_amount: Decimal = Decimal('0')
    due_amount: Decimal = Decimal('0')
    created_by: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class PaymentBase(BaseModel):
    payment_number: str
    invoice_id: Optional[str] = None
    customer_id: str
    payment_date: date
    amount: Decimal
    payment_method: PaymentMethod
    reference_number: Optional[str] = None
    notes: Optional[str] = None

class PaymentCreate(PaymentBase):
    pass

class PaymentResponse(PaymentBase):
    id: str
    created_by: str
    created_at: datetime
    
    class Config:
        from_attributes = True

