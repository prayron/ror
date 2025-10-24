import React from 'react';
import Card from '../../components/UI/Card';

const HR: React.FC = () => {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
          Human Resources
        </h1>
        <p className="mt-1 text-sm text-gray-600 dark:text-gray-400">
          Manage employees, attendance, and payroll
        </p>
      </div>
      
      <Card>
        <div className="p-6">
          <p className="text-gray-500 dark:text-gray-400">
            HR management functionality will be implemented here.
          </p>
        </div>
      </Card>
    </div>
  );
};

export default HR;



