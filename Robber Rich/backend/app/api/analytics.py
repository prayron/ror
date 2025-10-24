from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func, desc, and_
from typing import List, Optional
from datetime import date, datetime, timedelta
from app.core.database import get_db
from app.core.security import get_current_user, require_role
from app.models.user import User, UserRole
from app.models.sales import SalesOrder, Invoice, Payment
from app.models.inventory import InventoryItem, StockMovement
from app.models.batch import Batch
from app.models.accounting import Account, Transaction
from app.schemas.analytics import (
    SalesAnalytics, InventoryAnalytics, FinancialAnalytics,
    DashboardSummary, BatchAnalytics
)

router = APIRouter()

@router.get("/dashboard", response_model=DashboardSummary)
async def get_dashboard_summary(
    date_from: Optional[date] = None,
    date_to: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get dashboard summary with key metrics"""
    if not date_from:
        date_from = date.today() - timedelta(days=30)
    if not date_to:
        date_to = date.today()
    
    # Sales metrics
    total_sales = db.query(func.sum(SalesOrder.total_amount)).filter(
        and_(SalesOrder.order_date >= date_from, SalesOrder.order_date <= date_to)
    ).scalar() or 0
    
    total_orders = db.query(func.count(SalesOrder.id)).filter(
        and_(SalesOrder.order_date >= date_from, SalesOrder.order_date <= date_to)
    ).scalar() or 0
    
    # Inventory metrics
    total_inventory_value = db.query(func.sum(InventoryItem.total_value)).scalar() or 0
    low_stock_items = db.query(func.count(InventoryItem.id)).filter(
        InventoryItem.quantity_available <= InventoryItem.min_stock_level
    ).scalar() or 0
    
    # Financial metrics
    total_revenue = db.query(func.sum(Invoice.total_amount)).filter(
        and_(Invoice.invoice_date >= date_from, Invoice.invoice_date <= date_to)
    ).scalar() or 0
    
    total_payments = db.query(func.sum(Payment.amount)).filter(
        and_(Payment.payment_date >= date_from, Payment.payment_date <= date_to)
    ).scalar() or 0
    
    return DashboardSummary(
        total_sales=float(total_sales),
        total_orders=int(total_orders),
        total_inventory_value=float(total_inventory_value),
        low_stock_items=int(low_stock_items),
        total_revenue=float(total_revenue),
        total_payments=float(total_payments)
    )

@router.get("/sales", response_model=SalesAnalytics)
async def get_sales_analytics(
    date_from: Optional[date] = None,
    date_to: Optional[date] = None,
    group_by: str = "day",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get sales analytics"""
    if not date_from:
        date_from = date.today() - timedelta(days=30)
    if not date_to:
        date_to = date.today()
    
    # Sales over time
    if group_by == "day":
        sales_data = db.query(
            func.date(SalesOrder.order_date).label('date'),
            func.sum(SalesOrder.total_amount).label('total')
        ).filter(
            and_(SalesOrder.order_date >= date_from, SalesOrder.order_date <= date_to)
        ).group_by(func.date(SalesOrder.order_date)).all()
    elif group_by == "week":
        sales_data = db.query(
            func.date_trunc('week', SalesOrder.order_date).label('date'),
            func.sum(SalesOrder.total_amount).label('total')
        ).filter(
            and_(SalesOrder.order_date >= date_from, SalesOrder.order_date <= date_to)
        ).group_by(func.date_trunc('week', SalesOrder.order_date)).all()
    else:  # month
        sales_data = db.query(
            func.date_trunc('month', SalesOrder.order_date).label('date'),
            func.sum(SalesOrder.total_amount).label('total')
        ).filter(
            and_(SalesOrder.order_date >= date_from, SalesOrder.order_date <= date_to)
        ).group_by(func.date_trunc('month', SalesOrder.order_date)).all()
    
    # Top products
    top_products = db.query(
        SalesOrderItem.product_id,
        func.sum(SalesOrderItem.quantity).label('quantity'),
        func.sum(SalesOrderItem.line_total).label('revenue')
    ).join(SalesOrder).filter(
        and_(SalesOrder.order_date >= date_from, SalesOrder.order_date <= date_to)
    ).group_by(SalesOrderItem.product_id).order_by(desc('revenue')).limit(10).all()
    
    return SalesAnalytics(
        sales_over_time=[{"date": str(item.date), "total": float(item.total)} for item in sales_data],
        top_products=[{"product_id": str(item.product_id), "quantity": float(item.quantity), "revenue": float(item.revenue)} for item in top_products]
    )

@router.get("/inventory", response_model=InventoryAnalytics)
async def get_inventory_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get inventory analytics"""
    # Inventory value by warehouse
    warehouse_values = db.query(
        InventoryItem.warehouse_id,
        func.sum(InventoryItem.total_value).label('total_value')
    ).group_by(InventoryItem.warehouse_id).all()
    
    # Low stock items
    low_stock = db.query(InventoryItem).filter(
        InventoryItem.quantity_available <= InventoryItem.min_stock_level
    ).limit(20).all()
    
    # Recent movements
    recent_movements = db.query(StockMovement).order_by(desc(StockMovement.created_at)).limit(20).all()
    
    return InventoryAnalytics(
        warehouse_values=[{"warehouse_id": str(item.warehouse_id), "total_value": float(item.total_value)} for item in warehouse_values],
        low_stock_items=[{"id": str(item.id), "product_id": str(item.product_id), "quantity_available": float(item.quantity_available)} for item in low_stock],
        recent_movements=[{"id": str(item.id), "movement_type": item.movement_type, "quantity": float(item.quantity)} for item in recent_movements]
    )

@router.get("/financial", response_model=FinancialAnalytics)
async def get_financial_analytics(
    date_from: Optional[date] = None,
    date_to: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.ACCOUNTS, UserRole.MANAGER]))
):
    """Get financial analytics"""
    if not date_from:
        date_from = date.today() - timedelta(days=30)
    if not date_to:
        date_to = date.today()
    
    # Revenue vs Expenses
    revenue = db.query(func.sum(Invoice.total_amount)).filter(
        and_(Invoice.invoice_date >= date_from, Invoice.invoice_date <= date_to)
    ).scalar() or 0
    
    # This would need to be calculated based on your expense accounts
    expenses = 0  # Placeholder - implement based on your expense tracking
    
    # Cash flow
    cash_in = db.query(func.sum(Payment.amount)).filter(
        and_(Payment.payment_date >= date_from, Payment.payment_date <= date_to)
    ).scalar() or 0
    
    return FinancialAnalytics(
        revenue=float(revenue),
        expenses=float(expenses),
        profit=float(revenue - expenses),
        cash_in=float(cash_in)
    )

@router.get("/batches", response_model=BatchAnalytics)
async def get_batch_analytics(
    date_from: Optional[date] = None,
    date_to: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get batch analytics"""
    if not date_from:
        date_from = date.today() - timedelta(days=30)
    if not date_to:
        date_to = date.today()
    
    # Batch production summary
    batch_summary = db.query(
        func.count(Batch.id).label('total_batches'),
        func.sum(Batch.quantity_produced).label('total_quantity'),
        func.avg(Batch.unit_cost).label('avg_unit_cost')
    ).filter(
        and_(Batch.production_date >= date_from, Batch.production_date <= date_to)
    ).first()
    
    # Batch status distribution
    status_distribution = db.query(
        Batch.status,
        func.count(Batch.id).label('count')
    ).filter(
        and_(Batch.production_date >= date_from, Batch.production_date <= date_to)
    ).group_by(Batch.status).all()
    
    return BatchAnalytics(
        total_batches=int(batch_summary.total_batches or 0),
        total_quantity=float(batch_summary.total_quantity or 0),
        avg_unit_cost=float(batch_summary.avg_unit_cost or 0),
        status_distribution=[{"status": item.status, "count": int(item.count)} for item in status_distribution]
    )

