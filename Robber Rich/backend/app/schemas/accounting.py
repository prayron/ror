from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional, List
from decimal import Decimal
from app.models.accounting import AccountType, TransactionType

class AccountBase(BaseModel):
    account_code: str
    account_name: str
    account_type: AccountType
    parent_account_id: Optional[str] = None
    description: Optional[str] = None
    is_active: bool = True

class AccountCreate(AccountBase):
    pass

class AccountUpdate(BaseModel):
    account_name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None

class AccountResponse(AccountBase):
    id: str
    balance: Decimal = Decimal('0')
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class TransactionBase(BaseModel):
    transaction_date: date
    reference_number: str
    description: str
    debit_account_id: str
    credit_account_id: str
    amount: Decimal
    notes: Optional[str] = None

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    id: str
    created_by: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class JournalEntryBase(BaseModel):
    entry_date: date
    reference_number: str
    description: str
    notes: Optional[str] = None

class JournalEntryCreate(JournalEntryBase):
    transactions: List[TransactionCreate]

class JournalEntryResponse(JournalEntryBase):
    id: str
    total_debit: Decimal
    total_credit: Decimal
    is_balanced: bool
    created_by: str
    created_at: datetime
    transactions: List[TransactionResponse] = []
    
    class Config:
        from_attributes = True