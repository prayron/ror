import React, { useState } from 'react';
import { PlusIcon, MagnifyingGlassIcon } from '@heroicons/react/24/outline';
import Card from '../../components/UI/Card';
import Button from '../../components/UI/Button';
import Input from '../../components/UI/Input';
import Table from '../../components/UI/Table';
import { TableColumn } from '../../../shared/types';

const Products: React.FC = () => {
  const [searchTerm, setSearchTerm] = useState('');

  // Mock data - replace with actual API call
  const products = [
    {
      id: '1',
      sku: 'DCB-001',
      name: 'Dark Chocolate Bar',
      category: 'Chocolate Bars',
      price: 150,
      stock: 25,
      status: 'Active'
    },
    {
      id: '2',
      sku: 'MC-002',
      name: 'Milk Chocolate',
      category: 'Chocolate Bars',
      price: 120,
      stock: 15,
      status: 'Active'
    },
    {
      id: '3',
      sku: 'WC-003',
      name: 'White Chocolate',
      category: 'Chocolate Bars',
      price: 130,
      stock: 8,
      status: 'Active'
    },
  ];

  const columns: TableColumn[] = [
    {
      key: 'sku',
      label: 'SKU',
      sortable: true,
    },
    {
      key: 'name',
      label: 'Name',
      sortable: true,
    },
    {
      key: 'category',
      label: 'Category',
      sortable: true,
    },
    {
      key: 'price',
      label: 'Price',
      sortable: true,
      render: (value) => `৳${value}`,
    },
    {
      key: 'stock',
      label: 'Stock',
      sortable: true,
      render: (value) => (
        <span className={value < 10 ? 'text-red-600 font-medium' : ''}>
          {value}
        </span>
      ),
    },
    {
      key: 'status',
      label: 'Status',
      render: (value) => (
        <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${
          value === 'Active' ? 'bg-green-100 text-green-800' : 'bg-gray-100 text-gray-800'
        }`}>
          {value}
        </span>
      ),
    },
    {
      key: 'actions',
      label: 'Actions',
      render: (_, row) => (
        <div className="flex space-x-2">
          <Button size="sm" variant="outline">
            Edit
          </Button>
          <Button size="sm" variant="danger">
            Delete
          </Button>
        </div>
      ),
    },
  ];

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
            Products
          </h1>
          <p className="mt-1 text-sm text-gray-600 dark:text-gray-400">
            Manage your product catalog
          </p>
        </div>
        <Button leftIcon={<PlusIcon className="h-4 w-4" />}>
          Add Product
        </Button>
      </div>

      {/* Filters */}
      <Card>
        <div className="p-4">
          <div className="flex flex-col sm:flex-row gap-4">
            <div className="flex-1">
              <Input
                placeholder="Search products..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                leftIcon={<MagnifyingGlassIcon className="h-5 w-5" />}
              />
            </div>
            <div className="flex gap-2">
              <Button variant="outline">Filter</Button>
              <Button variant="outline">Export</Button>
            </div>
          </div>
        </div>
      </Card>

      {/* Products Table */}
      <Card padding="none">
        <Table
          data={products}
          columns={columns}
          emptyMessage="No products found"
        />
      </Card>
    </div>
  );
};

export default Products;



