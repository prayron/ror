from sqlalchemy import Column, String, Text, Numeric, Boolean, DateTime, ForeignKey, Integer, Enum, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime, date
from app.core.database import Base
import enum

class CustomerType(str, enum.Enum):
    RETAIL = "retail"
    WHOLESALE = "wholesale"
    EXPORT = "export"
    CAFE = "cafe"
    CORPORATE = "corporate"

class CustomerGroup(Base):
    __tablename__ = "customer_groups"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    discount_percentage = Column(Numeric(5, 2), default=0)  # Default discount for group
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    customers = relationship("Customer", back_populates="group")

class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    customer_code = Column(String(20), unique=True, nullable=False, index=True)
    customer_type = Column(Enum(CustomerType), nullable=False)
    group_id = Column(UUID(as_uuid=True), ForeignKey("customer_groups.id"), nullable=True)
    
    # Basic info
    company_name = Column(String(200), nullable=True)
    contact_person = Column(String(100), nullable=True)
    email = Column(String(100), nullable=True, index=True)
    phone = Column(String(20), nullable=True)
    mobile = Column(String(20), nullable=True)
    
    # Address
    billing_address = Column(Text, nullable=True)
    shipping_address = Column(Text, nullable=True)
    city = Column(String(50), nullable=True)
    state = Column(String(50), nullable=True)
    postal_code = Column(String(20), nullable=True)
    country = Column(String(50), default="Bangladesh")
    
    # Business details
    tax_id = Column(String(50), nullable=True)
    credit_limit = Column(Numeric(12, 2), default=0)
    payment_terms = Column(Integer, default=30)  # Days
    currency = Column(String(3), default="BDT")
    
    # Status and preferences
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    preferred_contact_method = Column(String(20), default="phone")  # phone, email, whatsapp
    notes = Column(Text, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_order_date = Column(DateTime, nullable=True)
    
    # Relationships
    group = relationship("CustomerGroup", back_populates="customers")
    sales_orders = relationship("SalesOrder", back_populates="customer")
    invoices = relationship("Invoice", back_populates="customer")
    payments = relationship("Payment", back_populates="customer")

