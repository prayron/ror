-- Initialize the database with basic data
-- This file is executed when the PostgreSQL container starts

-- Create extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Insert default admin user (password: admin123)
INSERT INTO users (id, username, email, hashed_password, full_name, role, is_active, is_verified, created_at, updated_at)
VALUES (
    uuid_generate_v4(),
    'admin',
    'admin@robberrich.com',
    '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8KzKz2K', -- admin123
    'Administrator',
    'admin',
    true,
    true,
    NOW(),
    NOW()
) ON CONFLICT (username) DO NOTHING;

-- Insert default product categories
INSERT INTO product_categories (id, name, description, is_active, created_at)
VALUES 
    (uuid_generate_v4(), 'Chocolate Bars', 'Various chocolate bar products', true, NOW()),
    (uuid_generate_v4(), 'Truffles', 'Premium chocolate truffles', true, NOW()),
    (uuid_generate_v4(), 'Gift Boxes', 'Chocolate gift boxes and assortments', true, NOW())
ON CONFLICT (name) DO NOTHING;

-- Insert default warehouses
INSERT INTO warehouses (id, name, code, address, is_active, created_at)
VALUES 
    (uuid_generate_v4(), 'Main Warehouse', 'MW-001', '123 Main Street, Dhaka', true, NOW()),
    (uuid_generate_v4(), 'Cold Storage', 'CS-001', '456 Cold Street, Dhaka', true, NOW())
ON CONFLICT (code) DO NOTHING;

-- Insert default departments
INSERT INTO departments (id, name, description, is_active, created_at)
VALUES 
    (uuid_generate_v4(), 'Production', 'Chocolate production department', true, NOW()),
    (uuid_generate_v4(), 'Sales', 'Sales and marketing department', true, NOW()),
    (uuid_generate_v4(), 'Quality Control', 'Quality assurance department', true, NOW()),
    (uuid_generate_v4(), 'Administration', 'Administrative department', true, NOW())
ON CONFLICT (name) DO NOTHING;

-- Insert default chart of accounts
INSERT INTO accounts (id, account_code, account_name, account_type, description, is_active, created_at, updated_at)
VALUES 
    (uuid_generate_v4(), '1000', 'Cash', 'asset', 'Cash on hand and in bank', true, NOW(), NOW()),
    (uuid_generate_v4(), '1100', 'Accounts Receivable', 'asset', 'Money owed by customers', true, NOW(), NOW()),
    (uuid_generate_v4(), '1200', 'Inventory', 'asset', 'Raw materials and finished goods', true, NOW(), NOW()),
    (uuid_generate_v4(), '2000', 'Accounts Payable', 'liability', 'Money owed to suppliers', true, NOW(), NOW()),
    (uuid_generate_v4(), '3000', 'Owner Equity', 'equity', 'Owner investment in business', true, NOW(), NOW()),
    (uuid_generate_v4(), '4000', 'Sales Revenue', 'revenue', 'Revenue from sales', true, NOW(), NOW()),
    (uuid_generate_v4(), '5000', 'Cost of Goods Sold', 'expense', 'Direct costs of production', true, NOW(), NOW()),
    (uuid_generate_v4(), '6000', 'Operating Expenses', 'expense', 'General operating expenses', true, NOW(), NOW())
ON CONFLICT (account_code) DO NOTHING;



