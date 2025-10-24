// User Types
export interface User {
  id: string;
  username: string;
  email: string;
  full_name: string;
  role: UserRole;
  is_active: boolean;
  is_verified: boolean;
  created_at: string;
  updated_at: string;
  last_login?: string;
  phone?: string;
  address?: string;
}

export enum UserRole {
  ADMIN = 'admin',
  MANAGER = 'manager',
  SALES = 'sales',
  PRODUCTION = 'production',
  INVENTORY = 'inventory',
  ACCOUNTS = 'accounts',
  HR = 'hr'
}

// Product Types
export interface Product {
  id: string;
  sku: string;
  name: string;
  description?: string;
  product_type: ProductType;
  category_id?: string;
  cost_price: number;
  selling_price: number;
  wholesale_price?: number;
  weight?: number;
  dimensions?: string;
  barcode?: string;
  min_stock_level: number;
  max_stock_level: number;
  reorder_point: number;
  is_trackable: boolean;
  is_active: boolean;
  created_at: string;
  updated_at: string;
  category?: ProductCategory;
  variants: ProductVariant[];
}

export enum ProductType {
  FINISHED_GOOD = 'finished_good',
  RAW_MATERIAL = 'raw_material',
  CONSUMABLE = 'consumable'
}

export interface ProductCategory {
  id: string;
  name: string;
  description?: string;
  is_active: boolean;
  created_at: string;
}

export interface ProductVariant {
  id: string;
  product_id: string;
  variant_name: string;
  variant_value: string;
  sku_suffix?: string;
  cost_price?: number;
  selling_price?: number;
  wholesale_price?: number;
  weight?: number;
  barcode?: string;
  is_active: boolean;
  created_at: string;
}

// Inventory Types
export interface InventoryItem {
  id: string;
  product_id: string;
  batch_id?: string;
  warehouse_id: string;
  quantity_on_hand: number;
  quantity_reserved: number;
  quantity_available: number;
  unit_cost: number;
  total_value: number;
  location?: string;
  last_movement_date?: string;
  created_at: string;
  updated_at: string;
}

export interface Warehouse {
  id: string;
  name: string;
  code: string;
  address?: string;
  is_active: boolean;
  created_at: string;
}

export interface StockMovement {
  id: string;
  inventory_item_id: string;
  warehouse_id: string;
  movement_type: MovementType;
  quantity: number;
  unit_cost: number;
  total_cost: number;
  reference_type?: string;
  reference_id?: string;
  reference_number?: string;
  reason?: string;
  notes?: string;
  created_by?: string;
  created_at: string;
}

export enum MovementType {
  IN = 'in',
  OUT = 'out',
  TRANSFER = 'transfer',
  ADJUSTMENT = 'adjustment'
}

// Sales Types
export interface SalesOrder {
  id: string;
  order_number: string;
  customer_id: string;
  order_date: string;
  delivery_date?: string;
  status: OrderStatus;
  payment_status: PaymentStatus;
  subtotal: number;
  discount_amount: number;
  discount_percentage: number;
  tax_amount: number;
  tax_percentage: number;
  shipping_cost: number;
  total_amount: number;
  paid_amount: number;
  due_amount: number;
  payment_method?: PaymentMethod;
  notes?: string;
  internal_notes?: string;
  created_by: string;
  created_at: string;
  updated_at: string;
  items: SalesOrderItem[];
}

export enum OrderStatus {
  DRAFT = 'draft',
  PENDING = 'pending',
  CONFIRMED = 'confirmed',
  IN_PROGRESS = 'in_progress',
  SHIPPED = 'shipped',
  DELIVERED = 'delivered',
  CANCELLED = 'cancelled'
}

export enum PaymentStatus {
  PENDING = 'pending',
  PARTIAL = 'partial',
  PAID = 'paid',
  OVERDUE = 'overdue'
}

export enum PaymentMethod {
  CASH = 'cash',
  CARD = 'card',
  BANK_TRANSFER = 'bank_transfer',
  CHEQUE = 'cheque',
  CREDIT = 'credit'
}

export interface SalesOrderItem {
  id: string;
  sales_order_id: string;
  product_id: string;
  batch_id?: string;
  quantity: number;
  unit_price: number;
  discount_amount: number;
  discount_percentage: number;
  tax_amount: number;
  line_total: number;
  quantity_shipped: number;
  quantity_delivered: number;
  created_at: string;
}

export interface Invoice {
  id: string;
  invoice_number: string;
  sales_order_id?: string;
  customer_id: string;
  invoice_date: string;
  due_date?: string;
  status: PaymentStatus;
  subtotal: number;
  discount_amount: number;
  tax_amount: number;
  shipping_cost: number;
  total_amount: number;
  paid_amount: number;
  due_amount: number;
  notes?: string;
  terms_conditions?: string;
  created_by: string;
  created_at: string;
  updated_at: string;
}

export interface Payment {
  id: string;
  payment_number: string;
  invoice_id?: string;
  customer_id: string;
  payment_date: string;
  amount: number;
  payment_method: PaymentMethod;
  reference_number?: string;
  notes?: string;
  created_by: string;
  created_at: string;
}

// Batch Types
export interface Batch {
  id: string;
  batch_number: string;
  product_id: string;
  production_date: string;
  expiry_date?: string;
  quantity_produced: number;
  quantity_remaining: number;
  unit_cost: number;
  total_cost: number;
  status: BatchStatus;
  notes?: string;
  created_by: string;
  created_at: string;
  updated_at: string;
  ingredients: BatchIngredient[];
}

export enum BatchStatus {
  PENDING = 'pending',
  IN_PROGRESS = 'in_progress',
  COMPLETED = 'completed',
  QUALITY_CHECK = 'quality_check',
  APPROVED = 'approved',
  REJECTED = 'rejected'
}

export interface BatchIngredient {
  id: string;
  batch_id: string;
  ingredient_id: string;
  quantity_required: number;
  quantity_used: number;
  unit_cost: number;
  total_cost: number;
  created_at: string;
}

export interface ProductionOrder {
  id: string;
  order_number: string;
  product_id: string;
  quantity_ordered: number;
  production_date: string;
  due_date?: string;
  status: ProductionStatus;
  quantity_produced: number;
  priority: number;
  notes?: string;
  created_by: string;
  created_at: string;
  updated_at: string;
}

export enum ProductionStatus {
  PENDING = 'pending',
  IN_PROGRESS = 'in_progress',
  COMPLETED = 'completed',
  CANCELLED = 'cancelled'
}

// HR Types
export interface Employee {
  id: string;
  employee_id: string;
  first_name: string;
  last_name: string;
  email: string;
  phone?: string;
  address?: string;
  department_id?: string;
  position?: string;
  hire_date: string;
  salary: number;
  is_active: boolean;
  created_at: string;
  updated_at: string;
  department?: Department;
}

export interface Department {
  id: string;
  name: string;
  description?: string;
  manager_id?: string;
  is_active: boolean;
  created_at: string;
}

export interface Attendance {
  id: string;
  employee_id: string;
  date: string;
  check_in?: string;
  check_out?: string;
  hours_worked: number;
  overtime_hours: number;
  notes?: string;
  created_at: string;
}

export interface Payroll {
  id: string;
  employee_id: string;
  pay_period_start: string;
  pay_period_end: string;
  basic_salary: number;
  overtime_pay: number;
  bonus: number;
  deductions: number;
  gross_pay: number;
  net_pay: number;
  status: string;
  created_at: string;
}

// Accounting Types
export interface Account {
  id: string;
  account_code: string;
  account_name: string;
  account_type: AccountType;
  parent_account_id?: string;
  description?: string;
  balance: number;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export enum AccountType {
  ASSET = 'asset',
  LIABILITY = 'liability',
  EQUITY = 'equity',
  REVENUE = 'revenue',
  EXPENSE = 'expense'
}

export interface Transaction {
  id: string;
  transaction_date: string;
  reference_number: string;
  description: string;
  debit_account_id: string;
  credit_account_id: string;
  amount: number;
  notes?: string;
  created_by: string;
  created_at: string;
}

export interface JournalEntry {
  id: string;
  entry_date: string;
  reference_number: string;
  description: string;
  notes?: string;
  total_debit: number;
  total_credit: number;
  is_balanced: boolean;
  created_by: string;
  created_at: string;
  transactions: Transaction[];
}

// Analytics Types
export interface DashboardSummary {
  total_sales: number;
  total_orders: number;
  total_customers: number;
  total_products: number;
  low_stock_items: number;
  pending_orders: number;
  monthly_revenue: number;
  monthly_profit: number;
  top_selling_products: any[];
  recent_orders: any[];
}

export interface SalesAnalytics {
  period: string;
  total_revenue: number;
  total_orders: number;
  average_order_value: number;
  growth_rate: number;
  top_customers: any[];
  sales_by_product: any[];
  sales_by_month: any[];
}

export interface InventoryAnalytics {
  total_products: number;
  total_value: number;
  low_stock_count: number;
  out_of_stock_count: number;
  fast_moving_items: any[];
  slow_moving_items: any[];
  inventory_turnover: number;
}

export interface FinancialAnalytics {
  total_revenue: number;
  total_costs: number;
  gross_profit: number;
  net_profit: number;
  profit_margin: number;
  cash_flow: number;
  accounts_receivable: number;
  accounts_payable: number;
}

// API Response Types
export interface ApiResponse<T> {
  data: T;
  message?: string;
  success: boolean;
}

export interface PaginatedResponse<T> {
  data: T[];
  total: number;
  page: number;
  limit: number;
  total_pages: number;
}

// Form Types
export interface LoginForm {
  username: string;
  password: string;
}

export interface RegisterForm {
  username: string;
  email: string;
  password: string;
  confirmPassword: string;
  full_name: string;
  role: UserRole;
  phone?: string;
  address?: string;
}

// Common Types
export interface SelectOption {
  value: string;
  label: string;
}

export interface TableColumn {
  key: string;
  label: string;
  sortable?: boolean;
  render?: (value: any, row: any) => React.ReactNode;
}

export interface FilterOption {
  key: string;
  label: string;
  type: 'text' | 'select' | 'date' | 'number';
  options?: SelectOption[];
}

export interface SortOption {
  key: string;
  direction: 'asc' | 'desc';
}



