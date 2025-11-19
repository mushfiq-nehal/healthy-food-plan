import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import Navbar from '../components/common/Navbar';
import LoadingSpinner from '../components/common/LoadingSpinner';
import { 
  analyticsService, 
  inventoryService, 
  recommendationsService,
  consumptionService 
} from '../services';
import { 
  TrendingDown, 
  TrendingUp, 
  Package, 
  AlertTriangle, 
  Target,
  DollarSign,
  Calendar,
  ArrowRight
} from 'lucide-react';
import { 
  LineChart, 
  Line, 
  BarChart, 
  Bar, 
  PieChart, 
  Pie, 
  Cell,
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  Legend, 
  ResponsiveContainer 
} from 'recharts';
import toast from 'react-hot-toast';

const COLORS = ['#22c55e', '#eab308', '#ef4444', '#3b82f6', '#8b5cf6', '#ec4899'];

const DashboardPage = () => {
  const [loading, setLoading] = useState(true);
  const [analytics, setAnalytics] = useState(null);
  const [inventorySummary, setInventorySummary] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [recentLogs, setRecentLogs] = useState([]);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [analyticsData, inventoryData, recsData, logsData] = await Promise.all([
        analyticsService.getDashboard(30),
        inventoryService.getSummary(),
        recommendationsService.get(),
        consumptionService.getAll({ limit: 5 })
      ]);

      setAnalytics(analyticsData);
      setInventorySummary(inventoryData);
      setRecommendations(recsData.slice(0, 3));
      setRecentLogs(logsData);
    } catch (error) {
      toast.error('Failed to load dashboard data');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <>
        <Navbar />
        <LoadingSpinner fullScreen />
      </>
    );
  }

  // Prepare chart data
  const categoryData = Object.entries(analytics.consumption.by_category || {}).map(([name, value]) => ({
    name: name.charAt(0).toUpperCase() + name.slice(1),
    value
  }));

  return (
    <>
      <Navbar />
      <div className="min-h-screen bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          {/* Header */}
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
            <p className="text-gray-600 mt-2">Welcome back! Here's your food sustainability overview.</p>
          </div>

          {/* Stats Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <StatCard
              title="Total Inventory"
              value={inventorySummary.total_items}
              icon={<Package className="text-primary-600" size={24} />}
              trend={`${inventorySummary.expiring_soon_count} expiring soon`}
              trendColor="text-yellow-600"
            />
            
            <StatCard
              title="Items Consumed"
              value={analytics.consumption.total_period}
              icon={<TrendingUp className="text-green-600" size={24} />}
              trend="Last 30 days"
              trendColor="text-gray-600"
            />
            
            <StatCard
              title="Food Waste"
              value={analytics.waste.total_items}
              icon={<AlertTriangle className="text-red-600" size={24} />}
              trend={`৳${analytics.waste.estimated_value.toFixed(0)} value`}
              trendColor="text-red-600"
            />
            
            <StatCard
              title="Active Goals"
              value={analytics.goals.active}
              icon={<Target className="text-blue-600" size={24} />}
              trend={`${analytics.goals.completed} completed`}
              trendColor="text-green-600"
            />
          </div>

          {/* Charts Row */}
          <div className="grid lg:grid-cols-2 gap-6 mb-8">
            {/* Consumption Trend */}
            <div className="card">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">Consumption Trend (7 Days)</h2>
              <ResponsiveContainer width="100%" height={250}>
                <LineChart data={analytics.consumption.trend}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="date" tick={{ fontSize: 12 }} />
                  <YAxis />
                  <Tooltip />
                  <Line type="monotone" dataKey="count" stroke="#22c55e" strokeWidth={2} />
                </LineChart>
              </ResponsiveContainer>
            </div>

            {/* Category Distribution */}
            <div className="card">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">Consumption by Category</h2>
              <ResponsiveContainer width="100%" height={250}>
                <PieChart>
                  <Pie
                    data={categoryData}
                    cx="50%"
                    cy="50%"
                    labelLine={false}
                    label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                    outerRadius={80}
                    fill="#8884d8"
                    dataKey="value"
                  >
                    {categoryData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* Two Column Layout */}
          <div className="grid lg:grid-cols-3 gap-6">
            {/* Recent Activity - 2/3 width */}
            <div className="lg:col-span-2 space-y-6">
              {/* Inventory Status */}
              <div className="card">
                <div className="flex justify-between items-center mb-4">
                  <h2 className="text-xl font-semibold text-gray-900">Inventory Status</h2>
                  <Link to="/inventory" className="text-primary-600 hover:text-primary-700 text-sm font-medium flex items-center">
                    View All <ArrowRight size={16} className="ml-1" />
                  </Link>
                </div>
                
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                  {Object.entries(inventorySummary.by_category || {}).map(([category, count]) => (
                    <div key={category} className="bg-gray-50 rounded-lg p-4">
                      <p className="text-sm text-gray-600 capitalize">{category}</p>
                      <p className="text-2xl font-bold text-gray-900 mt-1">{count}</p>
                    </div>
                  ))}
                </div>

                {inventorySummary.expiring_soon_count > 0 && (
                  <div className="mt-4 bg-yellow-50 border border-yellow-200 rounded-lg p-4">
                    <div className="flex items-start">
                      <AlertTriangle className="text-yellow-600 mt-0.5" size={20} />
                      <div className="ml-3">
                        <p className="text-sm font-medium text-yellow-800">
                          {inventorySummary.expiring_soon_count} items expiring within 3 days
                        </p>
                        <Link to="/inventory" className="text-sm text-yellow-700 hover:text-yellow-800 font-medium mt-1 inline-block">
                          Take action →
                        </Link>
                      </div>
                    </div>
                  </div>
                )}
              </div>

              {/* Recent Consumption Logs */}
              <div className="card">
                <div className="flex justify-between items-center mb-4">
                  <h2 className="text-xl font-semibold text-gray-900">Recent Consumption</h2>
                  <Link to="/consumption" className="text-primary-600 hover:text-primary-700 text-sm font-medium flex items-center">
                    View All <ArrowRight size={16} className="ml-1" />
                  </Link>
                </div>
                
                <div className="space-y-3">
                  {recentLogs.length > 0 ? (
                    recentLogs.map(log => (
                      <div key={log.id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                        <div className="flex-1">
                          <p className="font-medium text-gray-900">
                            {log.food_item?.name || 'Unknown Item'}
                          </p>
                          <p className="text-sm text-gray-600">
                            {log.quantity} {log.food_item?.unit_type} • {log.meal_type || 'N/A'}
                          </p>
                        </div>
                        <div className="text-right">
                          <p className="text-sm text-gray-600">{log.consumption_date}</p>
                        </div>
                      </div>
                    ))
                  ) : (
                    <p className="text-gray-500 text-center py-4">No consumption logs yet</p>
                  )}
                </div>
              </div>
            </div>

            {/* Recommendations - 1/3 width */}
            <div className="space-y-6">
              <div className="card">
                <h2 className="text-xl font-semibold text-gray-900 mb-4">Recommended for You</h2>
                
                <div className="space-y-4">
                  {recommendations.length > 0 ? (
                    recommendations.map(rec => (
                      <div key={rec.id} className="border-l-4 border-primary-500 pl-4 py-2">
                        <h3 className="font-medium text-gray-900 mb-1">{rec.title}</h3>
                        <p className="text-sm text-gray-600 mb-2">{rec.description}</p>
                        <p className="text-xs text-primary-600 font-medium">{rec.reason}</p>
                      </div>
                    ))
                  ) : (
                    <p className="text-gray-500 text-sm">No recommendations available</p>
                  )}
                </div>

                <Link to="/resources" className="btn-outline w-full mt-4">
                  Browse All Resources
                </Link>
              </div>

              {/* Quick Actions */}
              <div className="card">
                <h2 className="text-xl font-semibold text-gray-900 mb-4">Quick Actions</h2>
                <div className="space-y-2">
                  <Link to="/inventory" className="block p-3 bg-primary-50 hover:bg-primary-100 rounded-lg transition-colors">
                    <p className="font-medium text-primary-900">Add Inventory</p>
                    <p className="text-sm text-primary-700">Track new food items</p>
                  </Link>
                  <Link to="/consumption" className="block p-3 bg-green-50 hover:bg-green-100 rounded-lg transition-colors">
                    <p className="font-medium text-green-900">Log Consumption</p>
                    <p className="text-sm text-green-700">Record what you ate</p>
                  </Link>
                  <Link to="/goals" className="block p-3 bg-blue-50 hover:bg-blue-100 rounded-lg transition-colors">
                    <p className="font-medium text-blue-900">Set a Goal</p>
                    <p className="text-sm text-blue-700">Track waste reduction</p>
                  </Link>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </>
  );
};

const StatCard = ({ title, value, icon, trend, trendColor }) => (
  <div className="card">
    <div className="flex items-center justify-between">
      <div>
        <p className="text-sm text-gray-600 mb-1">{title}</p>
        <p className="text-3xl font-bold text-gray-900">{value}</p>
        <p className={`text-sm ${trendColor} mt-1`}>{trend}</p>
      </div>
      <div className="bg-gray-50 p-3 rounded-lg">
        {icon}
      </div>
    </div>
  </div>
);

export default DashboardPage;
