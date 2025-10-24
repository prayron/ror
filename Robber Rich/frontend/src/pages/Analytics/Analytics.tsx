import React from 'react';
import Card from '../../components/UI/Card';

const Analytics: React.FC = () => {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
          Analytics
        </h1>
        <p className="mt-1 text-sm text-gray-600 dark:text-gray-400">
          View business insights and reports
        </p>
      </div>
      
      <Card>
        <div className="p-6">
          <p className="text-gray-500 dark:text-gray-400">
            Analytics and reporting functionality will be implemented here.
          </p>
        </div>
      </Card>
    </div>
  );
};

export default Analytics;



