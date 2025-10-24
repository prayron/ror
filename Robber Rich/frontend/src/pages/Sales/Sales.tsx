import React from 'react';
import Card from '../../components/UI/Card';

const Sales: React.FC = () => {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
          Sales
        </h1>
        <p className="mt-1 text-sm text-gray-600 dark:text-gray-400">
          Manage sales orders, invoices, and payments
        </p>
      </div>
      
      <Card>
        <div className="p-6">
          <p className="text-gray-500 dark:text-gray-400">
            Sales management functionality will be implemented here.
          </p>
        </div>
      </Card>
    </div>
  );
};

export default Sales;



