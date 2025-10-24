from sqlalchemy import Column, String, Text, Numeric, Boolean, DateTime, ForeignKey, Integer, Enum, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime, date
from app.core.database import Base
import enum

class AccountType(str, enum.Enum):
    ASSET = "asset"
    LIABILITY = "liability"
    EQUITY = "equity"
    REVENUE = "revenue"
    EXPENSE = "expense"

class TransactionType(str, enum.Enum):
    DEBIT = "debit"
    CREDIT = "credit"

class Account(Base):
    __tablename__ = "accounts"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    account_code = Column(String(20), unique=True, nullable=False, index=True)
    account_name = Column(String(200), nullable=False)
    account_type = Column(Enum(AccountType), nullable=False)
    parent_account_id = Column(UUID(as_uuid=True), ForeignKey("accounts.id"), nullable=True)
    
    # Account details
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    is_system_account = Column(Boolean, default=False)
    
    # Balance tracking
    debit_balance = Column(Numeric(15, 2), default=0)
    credit_balance = Column(Numeric(15, 2), default=0)
    current_balance = Column(Numeric(15, 2), default=0)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    parent_account = relationship("Account", remote_side=[id])
    child_accounts = relationship("Account", back_populates="parent_account")
    debit_transactions = relationship("Transaction", foreign_keys="Transaction.debit_account_id", back_populates="debit_account")
    credit_transactions = relationship("Transaction", foreign_keys="Transaction.credit_account_id", back_populates="credit_account")

class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    transaction_number = Column(String(50), unique=True, nullable=False, index=True)
    journal_entry_id = Column(UUID(as_uuid=True), ForeignKey("journal_entries.id"), nullable=False)
    
    # Account references
    debit_account_id = Column(UUID(as_uuid=True), ForeignKey("accounts.id"), nullable=False)
    credit_account_id = Column(UUID(as_uuid=True), ForeignKey("accounts.id"), nullable=False)
    
    # Transaction details
    amount = Column(Numeric(15, 2), nullable=False)
    description = Column(Text, nullable=True)
    reference_type = Column(String(50), nullable=True)  # sales_order, purchase_order, etc.
    reference_id = Column(UUID(as_uuid=True), nullable=True)
    reference_number = Column(String(50), nullable=True)
    
    # Timestamps
    transaction_date = Column(Date, nullable=False, default=date.today)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    journal_entry = relationship("JournalEntry", back_populates="transactions")
    debit_account = relationship("Account", foreign_keys=[debit_account_id], back_populates="debit_transactions")
    credit_account = relationship("Account", foreign_keys=[credit_account_id], back_populates="credit_transactions")

class JournalEntry(Base):
    __tablename__ = "journal_entries"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    entry_number = Column(String(50), unique=True, nullable=False, index=True)
    
    # Entry details
    entry_date = Column(Date, nullable=False, default=date.today)
    description = Column(Text, nullable=False)
    total_debit = Column(Numeric(15, 2), nullable=False, default=0)
    total_credit = Column(Numeric(15, 2), nullable=False, default=0)
    
    # Status
    status = Column(String(20), default="draft")  # draft, posted, reversed
    is_reversed = Column(Boolean, default=False)
    reversed_entry_id = Column(UUID(as_uuid=True), ForeignKey("journal_entries.id"), nullable=True)
    
    # Reference info
    reference_type = Column(String(50), nullable=True)
    reference_id = Column(UUID(as_uuid=True), nullable=True)
    reference_number = Column(String(50), nullable=True)
    
    # Additional info
    notes = Column(Text, nullable=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    posted_at = Column(DateTime, nullable=True)
    
    # Relationships
    created_by_user = relationship("User", back_populates="journal_entries")
    transactions = relationship("Transaction", back_populates="journal_entry", cascade="all, delete-orphan")
    reversed_entry = relationship("JournalEntry", remote_side=[id])

