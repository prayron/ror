from pydantic import BaseModel
from datetime import date
from typing import Optional, List, Dict, Any
from decimal import Decimal

class DashboardSummary(BaseModel):
    total_sales: Decimal
    total_orders: int
    total_customers: int
    total_products: int
    low_stock_items: int
    pending_orders: int
    monthly_revenue: Decimal
    monthly_profit: Decimal
    top_selling_products: List[Dict[str, Any]]
    recent_orders: List[Dict[str, Any]]

class SalesAnalytics(BaseModel):
    period: str
    total_revenue: Decimal
    total_orders: int
    average_order_value: Decimal
    growth_rate: Decimal
    top_customers: List[Dict[str, Any]]
    sales_by_product: List[Dict[str, Any]]
    sales_by_month: List[Dict[str, Any]]

class InventoryAnalytics(BaseModel):
    total_products: int
    total_value: Decimal
    low_stock_count: int
    out_of_stock_count: int
    fast_moving_items: List[Dict[str, Any]]
    slow_moving_items: List[Dict[str, Any]]
    inventory_turnover: Decimal

class FinancialAnalytics(BaseModel):
    total_revenue: Decimal
    total_costs: Decimal
    gross_profit: Decimal
    net_profit: Decimal
    profit_margin: Decimal
    cash_flow: Decimal
    accounts_receivable: Decimal
    accounts_payable: Decimal

class ReportRequest(BaseModel):
    start_date: date
    end_date: date
    report_type: str
    filters: Optional[Dict[str, Any]] = None