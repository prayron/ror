import React from 'react';
import { 
  ShoppingCartIcon, 
  CubeIcon, 
  ArchiveBoxIcon, 
  CurrencyDollarIcon,
  TrendingUpIcon,
  ExclamationTriangleIcon
} from '@heroicons/react/24/outline';
import Card from '../../components/UI/Card';
import { useAuth } from '../../hooks/useAuth';

const Dashboard: React.FC = () => {
  const { user } = useAuth();

  const stats = [
    {
      name: 'Total Sales',
      value: '৳125,000',
      change: '+12%',
      changeType: 'positive',
      icon: ShoppingCartIcon,
    },
    {
      name: 'Products',
      value: '1,234',
      change: '+5%',
      changeType: 'positive',
      icon: CubeIcon,
    },
    {
      name: 'Inventory Value',
      value: '৳89,500',
      change: '-2%',
      changeType: 'negative',
      icon: ArchiveBoxIcon,
    },
    {
      name: 'Revenue',
      value: '৳156,000',
      change: '+8%',
      changeType: 'positive',
      icon: CurrencyDollarIcon,
    },
  ];

  const recentOrders = [
    { id: 'ORD-001', customer: 'ABC Company', amount: '৳15,000', status: 'Pending' },
    { id: 'ORD-002', customer: 'XYZ Ltd', amount: '৳25,000', status: 'Confirmed' },
    { id: 'ORD-003', customer: 'DEF Corp', amount: '৳8,500', status: 'Shipped' },
    { id: 'ORD-004', customer: 'GHI Inc', amount: '৳12,000', status: 'Delivered' },
  ];

  const lowStockItems = [
    { name: 'Dark Chocolate Bar', sku: 'DCB-001', stock: 5, minLevel: 10 },
    { name: 'Milk Chocolate', sku: 'MC-002', stock: 3, minLevel: 15 },
    { name: 'White Chocolate', sku: 'WC-003', stock: 7, minLevel: 12 },
  ];

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
          Welcome back, {user?.full_name}!
        </h1>
        <p className="mt-1 text-sm text-gray-600 dark:text-gray-400">
          Here's what's happening with your business today.
        </p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat) => (
          <Card key={stat.name} padding="lg">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <stat.icon className="h-8 w-8 text-primary-600" />
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 dark:text-gray-400 truncate">
                    {stat.name}
                  </dt>
                  <dd className="flex items-baseline">
                    <div className="text-2xl font-semibold text-gray-900 dark:text-white">
                      {stat.value}
                    </div>
                    <div className={`ml-2 flex items-baseline text-sm font-semibold ${
                      stat.changeType === 'positive' ? 'text-green-600' : 'text-red-600'
                    }`}>
                      <TrendingUpIcon className={`h-4 w-4 ${
                        stat.changeType === 'positive' ? '' : 'rotate-180'
                      }`} />
                      <span className="ml-1">{stat.change}</span>
                    </div>
                  </dd>
                </dl>
              </div>
            </div>
          </Card>
        ))}
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        {/* Recent Orders */}
        <Card>
          <div className="px-4 py-5 sm:p-6">
            <h3 className="text-lg font-medium text-gray-900 dark:text-white">
              Recent Orders
            </h3>
            <div className="mt-5">
              <div className="overflow-hidden">
                <table className="min-w-full divide-y divide-gray-200 dark:divide-gray-700">
                  <thead className="bg-gray-50 dark:bg-gray-800">
                    <tr>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                        Order
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                        Customer
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                        Amount
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                        Status
                      </th>
                    </tr>
                  </thead>
                  <tbody className="bg-white dark:bg-gray-900 divide-y divide-gray-200 dark:divide-gray-700">
                    {recentOrders.map((order) => (
                      <tr key={order.id}>
                        <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900 dark:text-white">
                          {order.id}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-400">
                          {order.customer}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-400">
                          {order.amount}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${
                            order.status === 'Delivered' ? 'bg-green-100 text-green-800' :
                            order.status === 'Shipped' ? 'bg-blue-100 text-blue-800' :
                            order.status === 'Confirmed' ? 'bg-yellow-100 text-yellow-800' :
                            'bg-gray-100 text-gray-800'
                          }`}>
                            {order.status}
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </Card>

        {/* Low Stock Items */}
        <Card>
          <div className="px-4 py-5 sm:p-6">
            <div className="flex items-center">
              <ExclamationTriangleIcon className="h-5 w-5 text-yellow-400" />
              <h3 className="ml-2 text-lg font-medium text-gray-900 dark:text-white">
                Low Stock Items
              </h3>
            </div>
            <div className="mt-5">
              <div className="space-y-3">
                {lowStockItems.map((item) => (
                  <div key={item.sku} className="flex items-center justify-between">
                    <div>
                      <p className="text-sm font-medium text-gray-900 dark:text-white">
                        {item.name}
                      </p>
                      <p className="text-sm text-gray-500 dark:text-gray-400">
                        SKU: {item.sku}
                      </p>
                    </div>
                    <div className="text-right">
                      <p className="text-sm font-medium text-red-600">
                        {item.stock} left
                      </p>
                      <p className="text-xs text-gray-500 dark:text-gray-400">
                        Min: {item.minLevel}
                      </p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </Card>
      </div>
    </div>
  );
};

export default Dashboard;



