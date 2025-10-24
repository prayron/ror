import { UserRole, ProductType, OrderStatus, PaymentStatus, PaymentMethod, BatchStatus, ProductionStatus, AccountType, MovementType } from '../types';

// API Configuration
export const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
export const API_ENDPOINTS = {
  AUTH: {
    LOGIN: '/api/auth/login',
    REGISTER: '/api/auth/register',
    REFRESH: '/api/auth/refresh',
    ME: '/api/auth/me',
  },
  USERS: {
    LIST: '/api/users',
    DETAIL: (id: string) => `/api/users/${id}`,
  },
  PRODUCTS: {
    LIST: '/api/products',
    DETAIL: (id: string) => `/api/products/${id}`,
    CATEGORIES: '/api/products/categories',
    VARIANTS: (id: string) => `/api/products/${id}/variants`,
  },
  INVENTORY: {
    LIST: '/api/inventory',
    WAREHOUSES: '/api/inventory/warehouses',
    MOVEMENTS: '/api/inventory/movements',
  },
  SALES: {
    ORDERS: '/api/sales/orders',
    ORDER_DETAIL: (id: string) => `/api/sales/orders/${id}`,
    INVOICES: '/api/sales/invoices',
    PAYMENTS: '/api/sales/payments',
  },
  BATCHES: {
    LIST: '/api/batches',
    DETAIL: (id: string) => `/api/batches/${id}`,
    PRODUCTION_ORDERS: '/api/batches/production-orders',
    INGREDIENTS: (id: string) => `/api/batches/${id}/ingredients`,
  },
  HR: {
    EMPLOYEES: '/api/hr/employees',
    DEPARTMENTS: '/api/hr/departments',
    ATTENDANCE: '/api/hr/attendance',
    PAYROLL: '/api/hr/payroll',
  },
  ACCOUNTING: {
    ACCOUNTS: '/api/accounting/accounts',
    TRANSACTIONS: '/api/accounting/transactions',
    JOURNAL_ENTRIES: '/api/accounting/journal-entries',
  },
  ANALYTICS: {
    DASHBOARD: '/api/analytics/dashboard',
    SALES: '/api/analytics/sales',
    INVENTORY: '/api/analytics/inventory',
    FINANCIAL: '/api/analytics/financial',
  },
};

// User Roles
export const USER_ROLES = Object.values(UserRole);
export const ROLE_LABELS: Record<UserRole, string> = {
  [UserRole.ADMIN]: 'Administrator',
  [UserRole.MANAGER]: 'Manager',
  [UserRole.SALES]: 'Sales',
  [UserRole.PRODUCTION]: 'Production',
  [UserRole.INVENTORY]: 'Inventory',
  [UserRole.ACCOUNTS]: 'Accounts',
  [UserRole.HR]: 'Human Resources',
};

// Product Types
export const PRODUCT_TYPES = Object.values(ProductType);
export const PRODUCT_TYPE_LABELS: Record<ProductType, string> = {
  [ProductType.FINISHED_GOOD]: 'Finished Good',
  [ProductType.RAW_MATERIAL]: 'Raw Material',
  [ProductType.CONSUMABLE]: 'Consumable',
};

// Order Status
export const ORDER_STATUSES = Object.values(OrderStatus);
export const ORDER_STATUS_LABELS: Record<OrderStatus, string> = {
  [OrderStatus.DRAFT]: 'Draft',
  [OrderStatus.PENDING]: 'Pending',
  [OrderStatus.CONFIRMED]: 'Confirmed',
  [OrderStatus.IN_PROGRESS]: 'In Progress',
  [OrderStatus.SHIPPED]: 'Shipped',
  [OrderStatus.DELIVERED]: 'Delivered',
  [OrderStatus.CANCELLED]: 'Cancelled',
};

// Payment Status
export const PAYMENT_STATUSES = Object.values(PaymentStatus);
export const PAYMENT_STATUS_LABELS: Record<PaymentStatus, string> = {
  [PaymentStatus.PENDING]: 'Pending',
  [PaymentStatus.PARTIAL]: 'Partial',
  [PaymentStatus.PAID]: 'Paid',
  [PaymentStatus.OVERDUE]: 'Overdue',
};

// Payment Methods
export const PAYMENT_METHODS = Object.values(PaymentMethod);
export const PAYMENT_METHOD_LABELS: Record<PaymentMethod, string> = {
  [PaymentMethod.CASH]: 'Cash',
  [PaymentMethod.CARD]: 'Card',
  [PaymentMethod.BANK_TRANSFER]: 'Bank Transfer',
  [PaymentMethod.CHEQUE]: 'Cheque',
  [PaymentMethod.CREDIT]: 'Credit',
};

// Batch Status
export const BATCH_STATUSES = Object.values(BatchStatus);
export const BATCH_STATUS_LABELS: Record<BatchStatus, string> = {
  [BatchStatus.PENDING]: 'Pending',
  [BatchStatus.IN_PROGRESS]: 'In Progress',
  [BatchStatus.COMPLETED]: 'Completed',
  [BatchStatus.QUALITY_CHECK]: 'Quality Check',
  [BatchStatus.APPROVED]: 'Approved',
  [BatchStatus.REJECTED]: 'Rejected',
};

// Production Status
export const PRODUCTION_STATUSES = Object.values(ProductionStatus);
export const PRODUCTION_STATUS_LABELS: Record<ProductionStatus, string> = {
  [ProductionStatus.PENDING]: 'Pending',
  [ProductionStatus.IN_PROGRESS]: 'In Progress',
  [ProductionStatus.COMPLETED]: 'Completed',
  [ProductionStatus.CANCELLED]: 'Cancelled',
};

// Account Types
export const ACCOUNT_TYPES = Object.values(AccountType);
export const ACCOUNT_TYPE_LABELS: Record<AccountType, string> = {
  [AccountType.ASSET]: 'Asset',
  [AccountType.LIABILITY]: 'Liability',
  [AccountType.EQUITY]: 'Equity',
  [AccountType.REVENUE]: 'Revenue',
  [AccountType.EXPENSE]: 'Expense',
};

// Movement Types
export const MOVEMENT_TYPES = Object.values(MovementType);
export const MOVEMENT_TYPE_LABELS: Record<MovementType, string> = {
  [MovementType.IN]: 'In',
  [MovementType.OUT]: 'Out',
  [MovementType.TRANSFER]: 'Transfer',
  [MovementType.ADJUSTMENT]: 'Adjustment',
};

// Status Colors
export const STATUS_COLORS = {
  [OrderStatus.DRAFT]: 'gray',
  [OrderStatus.PENDING]: 'yellow',
  [OrderStatus.CONFIRMED]: 'blue',
  [OrderStatus.IN_PROGRESS]: 'purple',
  [OrderStatus.SHIPPED]: 'indigo',
  [OrderStatus.DELIVERED]: 'green',
  [OrderStatus.CANCELLED]: 'red',
  [PaymentStatus.PENDING]: 'yellow',
  [PaymentStatus.PARTIAL]: 'orange',
  [PaymentStatus.PAID]: 'green',
  [PaymentStatus.OVERDUE]: 'red',
  [BatchStatus.PENDING]: 'yellow',
  [BatchStatus.IN_PROGRESS]: 'blue',
  [BatchStatus.COMPLETED]: 'green',
  [BatchStatus.QUALITY_CHECK]: 'purple',
  [BatchStatus.APPROVED]: 'green',
  [BatchStatus.REJECTED]: 'red',
};

// Table Configuration
export const TABLE_PAGE_SIZES = [10, 25, 50, 100];
export const DEFAULT_PAGE_SIZE = 25;

// Date Formats
export const DATE_FORMAT = 'YYYY-MM-DD';
export const DATETIME_FORMAT = 'YYYY-MM-DD HH:mm:ss';
export const DISPLAY_DATE_FORMAT = 'MMM DD, YYYY';
export const DISPLAY_DATETIME_FORMAT = 'MMM DD, YYYY HH:mm';

// Currency
export const CURRENCY_SYMBOL = '৳';
export const CURRENCY_CODE = 'BDT';

// Validation Rules
export const VALIDATION_RULES = {
  REQUIRED: 'This field is required',
  EMAIL: 'Please enter a valid email address',
  MIN_LENGTH: (min: number) => `Must be at least ${min} characters`,
  MAX_LENGTH: (max: number) => `Must be no more than ${max} characters`,
  PASSWORD_MIN_LENGTH: 8,
  USERNAME_MIN_LENGTH: 3,
  USERNAME_MAX_LENGTH: 30,
  PHONE_PATTERN: /^[+]?[\d\s\-\(\)]+$/,
  SKU_PATTERN: /^[A-Z0-9\-_]+$/,
  BARCODE_PATTERN: /^[0-9]+$/,
};

// Local Storage Keys
export const STORAGE_KEYS = {
  AUTH_TOKEN: 'auth_token',
  USER_DATA: 'user_data',
  THEME: 'theme',
  LANGUAGE: 'language',
  SIDEBAR_COLLAPSED: 'sidebar_collapsed',
};

// Theme Configuration
export const THEMES = {
  LIGHT: 'light',
  DARK: 'dark',
} as const;

// Navigation Items
export const NAVIGATION_ITEMS = [
  {
    key: 'dashboard',
    label: 'Dashboard',
    icon: 'HomeIcon',
    path: '/dashboard',
    roles: [UserRole.ADMIN, UserRole.MANAGER],
  },
  {
    key: 'products',
    label: 'Products',
    icon: 'CubeIcon',
    path: '/products',
    roles: [UserRole.ADMIN, UserRole.MANAGER, UserRole.PRODUCTION, UserRole.INVENTORY],
  },
  {
    key: 'batches',
    label: 'Batches',
    icon: 'BeakerIcon',
    path: '/batches',
    roles: [UserRole.ADMIN, UserRole.MANAGER, UserRole.PRODUCTION],
  },
  {
    key: 'inventory',
    label: 'Inventory',
    icon: 'ArchiveBoxIcon',
    path: '/inventory',
    roles: [UserRole.ADMIN, UserRole.MANAGER, UserRole.INVENTORY],
  },
  {
    key: 'sales',
    label: 'Sales',
    icon: 'ShoppingCartIcon',
    path: '/sales',
    roles: [UserRole.ADMIN, UserRole.MANAGER, UserRole.SALES],
  },
  {
    key: 'customers',
    label: 'Customers',
    icon: 'UsersIcon',
    path: '/customers',
    roles: [UserRole.ADMIN, UserRole.MANAGER, UserRole.SALES],
  },
  {
    key: 'accounting',
    label: 'Accounting',
    icon: 'CalculatorIcon',
    path: '/accounting',
    roles: [UserRole.ADMIN, UserRole.MANAGER, UserRole.ACCOUNTS],
  },
  {
    key: 'hr',
    label: 'HR',
    icon: 'UserGroupIcon',
    path: '/hr',
    roles: [UserRole.ADMIN, UserRole.MANAGER, UserRole.HR],
  },
  {
    key: 'analytics',
    label: 'Analytics',
    icon: 'ChartBarIcon',
    path: '/analytics',
    roles: [UserRole.ADMIN, UserRole.MANAGER],
  },
];

// Error Messages
export const ERROR_MESSAGES = {
  NETWORK_ERROR: 'Network error. Please check your connection.',
  UNAUTHORIZED: 'You are not authorized to perform this action.',
  FORBIDDEN: 'Access denied.',
  NOT_FOUND: 'The requested resource was not found.',
  VALIDATION_ERROR: 'Please check your input and try again.',
  SERVER_ERROR: 'An unexpected error occurred. Please try again.',
  LOGIN_REQUIRED: 'Please log in to continue.',
  SESSION_EXPIRED: 'Your session has expired. Please log in again.',
};

// Success Messages
export const SUCCESS_MESSAGES = {
  CREATED: 'Record created successfully.',
  UPDATED: 'Record updated successfully.',
  DELETED: 'Record deleted successfully.',
  SAVED: 'Changes saved successfully.',
  LOGIN_SUCCESS: 'Welcome back!',
  LOGOUT_SUCCESS: 'You have been logged out successfully.',
  PASSWORD_CHANGED: 'Password changed successfully.',
  PROFILE_UPDATED: 'Profile updated successfully.',
};

// Chart Colors
export const CHART_COLORS = [
  '#3B82F6', // Blue
  '#EF4444', // Red
  '#10B981', // Green
  '#F59E0B', // Yellow
  '#8B5CF6', // Purple
  '#06B6D4', // Cyan
  '#F97316', // Orange
  '#84CC16', // Lime
  '#EC4899', // Pink
  '#6B7280', // Gray
];

// File Upload
export const FILE_UPLOAD = {
  MAX_SIZE: 10 * 1024 * 1024, // 10MB
  ALLOWED_TYPES: ['image/jpeg', 'image/png', 'image/gif', 'application/pdf'],
  ALLOWED_EXTENSIONS: ['.jpg', '.jpeg', '.png', '.gif', '.pdf'],
};

// Pagination
export const PAGINATION = {
  DEFAULT_PAGE: 1,
  DEFAULT_LIMIT: 25,
  MAX_LIMIT: 100,
};

// Search
export const SEARCH = {
  MIN_LENGTH: 2,
  DEBOUNCE_DELAY: 300,
};

// Notifications
export const NOTIFICATION = {
  DURATION: 4000,
  POSITION: 'top-right',
};

// Export
export const EXPORT_FORMATS = {
  CSV: 'csv',
  EXCEL: 'xlsx',
  PDF: 'pdf',
} as const;



