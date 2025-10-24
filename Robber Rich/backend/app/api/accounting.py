from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from app.core.database import get_db
from app.core.security import get_current_user, require_role
from app.models.user import User, UserRole
from app.models.accounting import Account, Transaction, JournalEntry
from app.schemas.accounting import (
    AccountCreate, AccountResponse,
    JournalEntryCreate, JournalEntryResponse,
    TransactionCreate, TransactionResponse
)

router = APIRouter()

# Accounts
@router.get("/accounts", response_model=List[AccountResponse])
async def get_accounts(
    skip: int = 0,
    limit: int = 100,
    account_type: Optional[str] = None,
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all accounts with optional filters"""
    query = db.query(Account)
    
    if account_type:
        query = query.filter(Account.account_type == account_type)
    if is_active is not None:
        query = query.filter(Account.is_active == is_active)
    
    accounts = query.offset(skip).limit(limit).all()
    return accounts

@router.post("/accounts", response_model=AccountResponse)
async def create_account(
    account_data: AccountCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.ACCOUNTS, UserRole.MANAGER]))
):
    """Create new account"""
    account = Account(**account_data.dict())
    db.add(account)
    db.commit()
    db.refresh(account)
    return account

# Journal Entries
@router.get("/journal-entries", response_model=List[JournalEntryResponse])
async def get_journal_entries(
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    entry_date_from: Optional[date] = None,
    entry_date_to: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all journal entries with optional filters"""
    query = db.query(JournalEntry)
    
    if status:
        query = query.filter(JournalEntry.status == status)
    if entry_date_from:
        query = query.filter(JournalEntry.entry_date >= entry_date_from)
    if entry_date_to:
        query = query.filter(JournalEntry.entry_date <= entry_date_to)
    
    entries = query.offset(skip).limit(limit).all()
    return entries

@router.post("/journal-entries", response_model=JournalEntryResponse)
async def create_journal_entry(
    entry_data: JournalEntryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.ACCOUNTS, UserRole.MANAGER]))
):
    """Create new journal entry"""
    entry = JournalEntry(created_by=current_user.id, **entry_data.dict())
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry

# Transactions
@router.get("/transactions", response_model=List[TransactionResponse])
async def get_transactions(
    skip: int = 0,
    limit: int = 100,
    journal_entry_id: Optional[str] = None,
    account_id: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all transactions with optional filters"""
    query = db.query(Transaction)
    
    if journal_entry_id:
        query = query.filter(Transaction.journal_entry_id == journal_entry_id)
    if account_id:
        query = query.filter(
            (Transaction.debit_account_id == account_id) | 
            (Transaction.credit_account_id == account_id)
        )
    
    transactions = query.offset(skip).limit(limit).all()
    return transactions

@router.get("/accounts/{account_id}", response_model=AccountResponse)
async def get_account(
    account_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get account by ID"""
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account

@router.put("/accounts/{account_id}", response_model=AccountResponse)
async def update_account(
    account_id: str,
    account_data: AccountCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.ACCOUNTS, UserRole.MANAGER]))
):
    """Update account"""
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    
    for field, value in account_data.dict().items():
        setattr(account, field, value)
    
    db.commit()
    db.refresh(account)
    return account

@router.delete("/accounts/{account_id}")
async def delete_account(
    account_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER]))
):
    """Delete account (soft delete)"""
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    
    account.is_active = False
    db.commit()
    return {"message": "Account deactivated successfully"}

@router.get("/journal-entries/{entry_id}", response_model=JournalEntryResponse)
async def get_journal_entry(
    entry_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get journal entry by ID"""
    entry = db.query(JournalEntry).filter(JournalEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Journal entry not found")
    return entry

@router.put("/journal-entries/{entry_id}", response_model=JournalEntryResponse)
async def update_journal_entry(
    entry_id: str,
    entry_data: JournalEntryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.ACCOUNTS, UserRole.MANAGER]))
):
    """Update journal entry"""
    entry = db.query(JournalEntry).filter(JournalEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Journal entry not found")
    
    for field, value in entry_data.dict().items():
        setattr(entry, field, value)
    
    db.commit()
    db.refresh(entry)
    return entry

@router.delete("/journal-entries/{entry_id}")
async def delete_journal_entry(
    entry_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER]))
):
    """Delete journal entry"""
    entry = db.query(JournalEntry).filter(JournalEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Journal entry not found")
    
    db.delete(entry)
    db.commit()
    return {"message": "Journal entry deleted successfully"}

