import React from 'react';
import { Link } from 'react-router-dom';
import { TrendingDown, Target, Users, Leaf, BarChart3, Bell } from 'lucide-react';

const LandingPage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 via-white to-secondary-50">
      {/* Hero Section */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <div className="text-center">
          <div className="flex justify-center mb-6">
            <div className="w-20 h-20 bg-gradient-to-br from-primary-500 to-primary-700 rounded-2xl flex items-center justify-center shadow-lg">
              <span className="text-4xl">🥗</span>
            </div>
          </div>
          
          <h1 className="text-5xl sm:text-6xl font-bold text-gray-900 mb-6">
            Healthy Food Plan
          </h1>
          
          <p className="text-xl text-gray-600 mb-4 max-w-2xl mx-auto">
            AI-Powered Food Management & Sustainability Platform
          </p>
          
          <p className="text-lg text-gray-500 mb-10 max-w-3xl mx-auto">
            Reduce waste, save money, and eat healthier. Track your food inventory, 
            plan meals, and achieve your sustainability goals with smart insights.
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link to="/register" className="btn-primary px-8 py-3 text-lg">
              Get Started Free
            </Link>
            <Link to="/login" className="btn-outline px-8 py-3 text-lg">
              Login
            </Link>
          </div>

          {/* SDG Badges */}
          <div className="mt-12 flex justify-center gap-4 flex-wrap">
            <div className="badge-success text-sm px-4 py-2">
              🎯 SDG 2: Zero Hunger
            </div>
            <div className="badge-info text-sm px-4 py-2">
              ♻️ SDG 12: Responsible Consumption
            </div>
          </div>
        </div>

        {/* Features Grid */}
        <div className="mt-24 grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          <FeatureCard
            icon={<TrendingDown className="text-primary-600" size={32} />}
            title="Reduce Food Waste"
            description="Track expiration dates and get notifications before food goes bad. Save money and help the environment."
          />
          
          <FeatureCard
            icon={<Target className="text-primary-600" size={32} />}
            title="Set & Track Goals"
            description="Create waste reduction goals and monitor your progress with detailed analytics and insights."
          />
          
          <FeatureCard
            icon={<Users className="text-primary-600" size={32} />}
            title="Family Sharing"
            description="Collaborate with household members to manage shared inventory and meal planning."
          />
          
          <FeatureCard
            icon={<Leaf className="text-primary-600" size={32} />}
            title="Meal Planning"
            description="Get smart meal suggestions based on your available ingredients and dietary preferences."
          />
          
          <FeatureCard
            icon={<BarChart3 className="text-primary-600" size={32} />}
            title="Advanced Analytics"
            description="Visual dashboards showing consumption patterns, waste metrics, and cost savings."
          />
          
          <FeatureCard
            icon={<Bell className="text-primary-600" size={32} />}
            title="Smart Notifications"
            description="Receive timely alerts for expiring items and personalized sustainability tips."
          />
        </div>

        {/* CTA Section */}
        <div className="mt-24 bg-gradient-to-r from-primary-600 to-primary-700 rounded-2xl p-12 text-center shadow-xl">
          <h2 className="text-3xl font-bold text-white mb-4">
            Join the Sustainability Movement
          </h2>
          <p className="text-primary-100 text-lg mb-8 max-w-2xl mx-auto">
            Start making a difference today. Track your food, reduce waste, and contribute to a sustainable future.
          </p>
          <Link to="/register" className="bg-white text-primary-700 px-8 py-3 rounded-lg font-semibold hover:bg-gray-100 transition-colors inline-block">
            Create Your Free Account
          </Link>
        </div>
      </div>

      {/* Footer */}
      <footer className="border-t border-gray-200 mt-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 text-center text-gray-600">
          <p>&copy; 2025 Healthy Food Plan. Built for INNOVATEX Hackathon.</p>
        </div>
      </footer>
    </div>
  );
};

const FeatureCard = ({ icon, title, description }) => (
  <div className="card hover:shadow-lg transition-shadow">
    <div className="mb-4">{icon}</div>
    <h3 className="text-xl font-semibold text-gray-900 mb-2">{title}</h3>
    <p className="text-gray-600">{description}</p>
  </div>
);

export default LandingPage;
