import json
import os
from typing import Dict, List, Any

from config.settings import settings
from config.prompts import prompts


class ContentGenerator:
    """
    Generates comprehensive, meaningful content for different types of web projects.
    Creates rich page content, component descriptions, and proper website structure.
    """

    def __init__(self):
        self.project_type_content = self._initialize_project_content()

    def generate_comprehensive_content(self, project_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate comprehensive content for a project based on its analysis
        """
        project_type = project_analysis.get("project_type", "web_application")
        project_name = project_analysis.get("project_name", "Project")
        
        # Get content templates for the project type
        content_template = self.project_type_content.get(
            project_type, 
            self.project_type_content.get("web_application", {})
        )
        
        # Generate enhanced structure
        enhanced_content = {
            "website_structure": self._generate_website_structure(project_type, project_name),
            "page_content": self._generate_page_content(project_type, content_template),
            "component_specs": self._generate_component_specs(project_type),
            "content_data": self._generate_content_data(project_type),
            "images": self._generate_image_specs(project_type),
            "navigation": self._generate_navigation(project_type),
            "seo_content": self._generate_seo_content(project_type, project_name)
        }
        
        return enhanced_content

    def _generate_website_structure(self, project_type: str, project_name: str) -> Dict[str, Any]:
        """Generate comprehensive website structure"""
        
        structures = {
            "analytics": {
                "pages": [
                    {"name": "Dashboard", "route": "/", "priority": "high", "description": "Main analytics dashboard with key metrics and charts"},
                    {"name": "Reports", "route": "/reports", "priority": "high", "description": "Detailed analytics reports and insights"},
                    {"name": "Data Sources", "route": "/data-sources", "priority": "medium", "description": "Manage data connections and integrations"},
                    {"name": "Users", "route": "/users", "priority": "medium", "description": "User management and access control"},
                    {"name": "Settings", "route": "/settings", "priority": "low", "description": "Application settings and configuration"},
                    {"name": "Help", "route": "/help", "priority": "low", "description": "Documentation and support"}
                ],
                "layout": "dashboard",
                "theme": "modern"
            },
            
            "ecommerce": {
                "pages": [
                    {"name": "Home", "route": "/", "priority": "high", "description": "Landing page with featured products and promotions"},
                    {"name": "Products", "route": "/products", "priority": "high", "description": "Product catalog with filtering and search"},
                    {"name": "Product Detail", "route": "/product/:id", "priority": "high", "description": "Individual product page with details and reviews"},
                    {"name": "Cart", "route": "/cart", "priority": "high", "description": "Shopping cart and checkout process"},
                    {"name": "Checkout", "route": "/checkout", "priority": "high", "description": "Order placement and payment"},
                    {"name": "Orders", "route": "/orders", "priority": "medium", "description": "Order history and tracking"},
                    {"name": "Profile", "route": "/profile", "priority": "medium", "description": "User profile and account management"},
                    {"name": "Wishlist", "route": "/wishlist", "priority": "medium", "description": "Saved products and favorites"},
                    {"name": "About", "route": "/about", "priority": "low", "description": "About us and company information"},
                    {"name": "Contact", "route": "/contact", "priority": "low", "description": "Contact information and support"}
                ],
                "layout": "ecommerce",
                "theme": "modern"
            },
            
            "portfolio": {
                "pages": [
                    {"name": "Home", "route": "/", "priority": "high", "description": "Hero section with portfolio overview"},
                    {"name": "About", "route": "/about", "priority": "high", "description": "About me section with bio and skills"},
                    {"name": "Projects", "route": "/projects", "priority": "high", "description": "Portfolio projects showcase"},
                    {"name": "Project Detail", "route": "/project/:id", "priority": "medium", "description": "Individual project showcase"},
                    {"name": "Skills", "route": "/skills", "priority": "medium", "description": "Technical skills and expertise"},
                    {"name": "Experience", "route": "/experience", "priority": "medium", "description": "Work experience and education"},
                    {"name": "Contact", "route": "/contact", "priority": "high", "description": "Contact form and information"},
                    {"name": "Blog", "route": "/blog", "priority": "low", "description": "Blog posts and articles"},
                    {"name": "Resume", "route": "/resume", "priority": "low", "description": "Downloadable resume"}
                ],
                "layout": "portfolio",
                "theme": "creative"
            },
            
            "blog": {
                "pages": [
                    {"name": "Home", "route": "/", "priority": "high", "description": "Blog homepage with latest posts"},
                    {"name": "Posts", "route": "/posts", "priority": "high", "description": "All blog posts with filtering"},
                    {"name": "Post Detail", "route": "/post/:slug", "priority": "high", "description": "Individual blog post with comments"},
                    {"name": "Categories", "route": "/categories", "priority": "medium", "description": "Posts organized by categories"},
                    {"name": "Tags", "route": "/tags", "priority": "medium", "description": "Posts organized by tags"},
                    {"name": "Archive", "route": "/archive", "priority": "medium", "description": "Posts organized by date"},
                    {"name": "About", "route": "/about", "priority": "low", "description": "About the blog and author"},
                    {"name": "Contact", "route": "/contact", "priority": "low", "description": "Contact form and information"},
                    {"name": "Search", "route": "/search", "priority": "medium", "description": "Search functionality"}
                ],
                "layout": "blog",
                "theme": "clean"
            },
            
            "saas": {
                "pages": [
                    {"name": "Home", "route": "/", "priority": "high", "description": "Landing page with value proposition"},
                    {"name": "Features", "route": "/features", "priority": "high", "description": "Product features and benefits"},
                    {"name": "Pricing", "route": "/pricing", "priority": "high", "description": "Pricing plans and comparison"},
                    {"name": "Dashboard", "route": "/dashboard", "priority": "high", "description": "User dashboard and app interface"},
                    {"name": "Sign Up", "route": "/signup", "priority": "high", "description": "User registration"},
                    {"name": "Sign In", "route": "/signin", "priority": "high", "description": "User login"},
                    {"name": "About", "route": "/about", "priority": "medium", "description": "About the company"},
                    {"name": "Contact", "route": "/contact", "priority": "medium", "description": "Contact and support"},
                    {"name": "Privacy", "route": "/privacy", "priority": "low", "description": "Privacy policy"},
                    {"name": "Terms", "route": "/terms", "priority": "low", "description": "Terms of service"}
                ],
                "layout": "saas",
                "theme": "professional"
            },
            
            "social_media": {
                "pages": [
                    {"name": "Home", "route": "/", "priority": "high", "description": "Main feed with posts and updates"},
                    {"name": "Profile", "route": "/profile/:username", "priority": "high", "description": "User profile and bio"},
                    {"name": "Feed", "route": "/feed", "priority": "high", "description": "Personalized content feed"},
                    {"name": "Explore", "route": "/explore", "priority": "medium", "description": "Discover new content and users"},
                    {"name": "Messages", "route": "/messages", "priority": "high", "description": "Direct messaging system"},
                    {"name": "Notifications", "route": "/notifications", "priority": "medium", "description": "User notifications"},
                    {"name": "Settings", "route": "/settings", "priority": "low", "description": "Account settings and preferences"},
                    {"name": "Search", "route": "/search", "priority": "medium", "description": "Search for users and content"}
                ],
                "layout": "social",
                "theme": "modern"
            },
            
            "web_application": {
                "pages": [
                    {"name": "Home", "route": "/", "priority": "high", "description": "Welcome page and application overview"},
                    {"name": "Dashboard", "route": "/dashboard", "priority": "high", "description": "Main application dashboard"},
                    {"name": "Features", "route": "/features", "priority": "medium", "description": "Application features and capabilities"},
                    {"name": "About", "route": "/about", "priority": "low", "description": "About the application"},
                    {"name": "Contact", "route": "/contact", "priority": "low", "description": "Contact information"},
                    {"name": "Login", "route": "/login", "priority": "high", "description": "User authentication"},
                    {"name": "Register", "route": "/register", "priority": "high", "description": "User registration"}
                ],
                "layout": "application",
                "theme": "modern"
            }
        }
        
        return structures.get(project_type, structures["web_application"])

    def _generate_page_content(self, project_type: str, content_template: Dict) -> Dict[str, str]:
        """Generate detailed content for each page"""
        
        content_templates = {
            "analytics": {
                "Dashboard": """
                <div className="space-y-6">
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                        <div className="bg-white rounded-lg shadow p-6">
                            <div className="flex items-center">
                                <div className="flex-shrink-0">
                                    <div className="w-8 h-8 bg-blue-500 rounded-full flex items-center justify-center">
                                        <svg className="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z"/>
                                        </svg>
                                    </div>
                                </div>
                                <div className="ml-4">
                                    <p className="text-sm font-medium text-gray-500">Total Users</p>
                                    <p className="text-2xl font-semibold text-gray-900">2,847</p>
                                </div>
                            </div>
                        </div>
                        
                        <div className="bg-white rounded-lg shadow p-6">
                            <div className="flex items-center">
                                <div className="flex-shrink-0">
                                    <div className="w-8 h-8 bg-green-500 rounded-full flex items-center justify-center">
                                        <svg className="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 20 20">
                                            <path fillRule="evenodd" d="M12 7a1 1 0 110-2h5a1 1 0 011 1v5a1 1 0 11-2 0V8.414l-4.293 4.293a1 1 0 01-1.414 0L8 10.414l-4.293 4.293a1 1 0 01-1.414-1.414l5-5a1 1 0 011.414 0L11 10.586 14.586 7H12z" clipRule="evenodd"/>
                                        </svg>
                                    </div>
                                </div>
                                <div className="ml-4">
                                    <p className="text-sm font-medium text-gray-500">Revenue</p>
                                    <p className="text-2xl font-semibold text-gray-900">$45,231</p>
                                </div>
                            </div>
                        </div>
                        
                        <div className="bg-white rounded-lg shadow p-6">
                            <div className="flex items-center">
                                <div className="flex-shrink-0">
                                    <div className="w-8 h-8 bg-purple-500 rounded-full flex items-center justify-center">
                                        <svg className="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                                        </svg>
                                    </div>
                                </div>
                                <div className="ml-4">
                                    <p className="text-sm font-medium text-gray-500">Conversion Rate</p>
                                    <p className="text-2xl font-semibold text-gray-900">3.24%</p>
                                </div>
                            </div>
                        </div>
                        
                        <div className="bg-white rounded-lg shadow p-6">
                            <div className="flex items-center">
                                <div className="flex-shrink-0">
                                    <div className="w-8 h-8 bg-yellow-500 rounded-full flex items-center justify-center">
                                        <svg className="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M13 6a3 3 0 11-6 0 3 3 0 016 0zM18 8a2 2 0 11-4 0 2 2 0 014 0zM14 15a4 4 0 00-8 0v3h8v-3z"/>
                                        </svg>
                                    </div>
                                </div>
                                <div className="ml-4">
                                    <p className="text-sm font-medium text-gray-500">Active Sessions</p>
                                    <p className="text-2xl font-semibold text-gray-891">1,247</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                        <div className="bg-white rounded-lg shadow">
                            <div className="px-6 py-4 border-b border-gray-200">
                                <h3 className="text-lg font-medium text-gray-900">Traffic Overview</h3>
                            </div>
                            <div className="p-6">
                                <div className="h-64 flex items-center justify-center text-gray-400">
                                    <svg className="w-16 h-16" fill="currentColor" viewBox="0 0 20 20">
                                        <path d="M2 11a1 1 0 011-1h2a1 1 0 011 1v5a1 1 0 01-1 1H3a1 1 0 01-1-1v-5zM8 7a1 1 0 011-1h2a1 1 0 011 1v9a1 1 0 01-1 1H9a1 1 0 01-1-1V7zM14 4a1 1 0 011-1h2a1 1 0 011 1v12a1 1 0 01-1 1h-2a1 1 0 01-1-1V4z"/>
                                    </svg>
                                </div>
                            </div>
                        </div>
                        
                        <div className="bg-white rounded-lg shadow">
                            <div className="px-6 py-4 border-b border-gray-200">
                                <h3 className="text-lg font-medium text-gray-900">Recent Activity</h3>
                            </div>
                            <div className="p-6">
                                <div className="space-y-4">
                                    <div className="flex items-center space-x-3">
                                        <div className="w-2 h-2 bg-green-400 rounded-full"></div>
                                        <div>
                                            <p className="text-sm text-gray-900">New user registration</p>
                                            <p className="text-xs text-gray-500">2 minutes ago</p>
                                        </div>
                                    </div>
                                    <div className="flex items-center space-x-3">
                                        <div className="w-2 h-2 bg-blue-400 rounded-full"></div>
                                        <div>
                                            <p className="text-sm text-gray-900">Payment processed</p>
                                            <p className="text-xs text-gray-500">5 minutes ago</p>
                                        </div>
                                    </div>
                                    <div className="flex items-center space-x-3">
                                        <div className="w-2 h-2 bg-yellow-400 rounded-full"></div>
                                        <div>
                                            <p className="text-sm text-gray-900">Report generated</p>
                                            <p className="text-xs text-gray-500">10 minutes ago</p>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                """,
                
                "Reports": """
                <div className="space-y-6">
                    <div className="flex justify-between items-center">
                        <h1 className="text-2xl font-bold text-gray-900">Analytics Reports</h1>
                        <button className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700">
                            Generate New Report
                        </button>
                    </div>
                    
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                        <div className="bg-white rounded-lg shadow p-6">
                            <div className="flex items-center justify-between mb-4">
                                <h3 className="text-lg font-medium text-gray-900">Monthly Summary</h3>
                                <span className="bg-green-100 text-green-800 text-xs px-2 py-1 rounded-full">Latest</span>
                            </div>
                            <p className="text-gray-600 mb-4">Comprehensive overview of monthly performance metrics and trends.</p>
                            <div className="flex space-x-2">
                                <button className="text-blue-600 hover:text-blue-800 text-sm">View</button>
                                <button className="text-gray-600 hover:text-gray-800 text-sm">Download</button>
                            </div>
                        </div>
                        
                        <div className="bg-white rounded-lg shadow p-6">
                            <div className="flex items-center justify-between mb-4">
                                <h3 className="text-lg font-medium text-gray-900">User Behavior</h3>
                                <span className="bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded-full">Weekly</span>
                            </div>
                            <p className="text-gray-600 mb-4">Detailed analysis of user interactions and engagement patterns.</p>
                            <div className="flex space-x-2">
                                <button className="text-blue-600 hover:text-blue-800 text-sm">View</button>
                                <button className="text-gray-600 hover:text-gray-800 text-sm">Download</button>
                            </div>
                        </div>
                        
                        <div className="bg-white rounded-lg shadow p-6">
                            <div className="flex items-center justify-between mb-4">
                                <h3 className="text-lg font-medium text-gray-900">Revenue Analysis</h3>
                                <span className="bg-purple-100 text-purple-800 text-xs px-2 py-1 rounded-full">Daily</span>
                            </div>
                            <p className="text-gray-600 mb-4">Financial performance tracking and revenue optimization insights.</p>
                            <div className="flex space-x-2">
                                <button className="text-blue-600 hover:text-blue-800 text-sm">View</button>
                                <button className="text-gray-600 hover:text-gray-800 text-sm">Download</button>
                            </div>
                        </div>
                    </div>
                    
                    <div className="bg-white rounded-lg shadow">
                        <div className="px-6 py-4 border-b border-gray-200">
                            <h3 className="text-lg font-medium text-gray-900">Report History</h3>
                        </div>
                        <div className="overflow-x-auto">
                            <table className="min-w-full divide-y divide-gray-200">
                                <thead className="bg-gray-50">
                                    <tr>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Report Name</th>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Type</th>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Generated</th>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Size</th>
                                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
                                    </tr>
                                </thead>
                                <tbody className="bg-white divide-y divide-gray-200">
                                    <tr>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">Monthly Performance Report</td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">Summary</td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">Dec 15, 2024</td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">2.4 MB</td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                            <button className="text-blue-600 hover:text-blue-900 mr-3">Download</button>
                                            <button className="text-red-600 hover:text-red-900">Delete</button>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">User Engagement Analysis</td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">Detailed</td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">Dec 14, 2024</td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">1.8 MB</td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                            <button className="text-blue-600 hover:text-blue-900 mr-3">Download</button>
                                            <button className="text-red-600 hover:text-red-900">Delete</button>
                                        </td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
                """
            },
            
            "ecommerce": {
                "Home": """
                <div className="space-y-8">
                    <!-- Hero Section -->
                    <section className="relative bg-gradient-to-r from-blue-600 to-purple-600 text-white py-20">
                        <div className="container mx-auto px-4">
                            <div className="max-w-3xl">
                                <h1 className="text-5xl font-bold mb-6">Discover Amazing Products</h1>
                                <p className="text-xl mb-8">Shop the latest trends and find everything you need in one place.</p>
                                <div className="flex space-x-4">
                                    <button className="bg-white text-blue-600 px-8 py-3 rounded-lg font-semibold hover:bg-gray-100">
                                        Shop Now
                                    </button>
                                    <button className="border-2 border-white text-white px-8 py-3 rounded-lg font-semibold hover:bg-white hover:text-blue-600">
                                        Learn More
                                    </button>
                                </div>
                            </div>
                        </div>
                    </section>
                    
                    <!-- Featured Products -->
                    <section className="container mx-auto px-4">
                        <div className="text-center mb-12">
                            <h2 className="text-3xl font-bold text-gray-900 mb-4">Featured Products</h2>
                            <p className="text-gray-600">Check out our most popular items</p>
                        </div>
                        
                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                            <div className="bg-white rounded-lg shadow-md overflow-hidden">
                                <div className="h-48 bg-gray-200 flex items-center justify-center">
                                    <svg className="w-16 h-16 text-gray-400" fill="currentColor" viewBox="0 0 20 20">
                                        <path fillRule="evenodd" d="M4 3a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V5a2 2 0 00-2-2H4zm12 12H4l4-8 3 6 2-4 3 6z" clipRule="evenodd"/>
                                    </svg>
                                </div>
                                <div className="p-4">
                                    <h3 className="text-lg font-semibold text-gray-900 mb-2">Premium Headphones</h3>
                                    <p className="text-gray-600 text-sm mb-2">High-quality wireless headphones</p>
                                    <div className="flex justify-between items-center">
                                        <span className="text-xl font-bold text-blue-600">$199.99</span>
                                        <button className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700">
                                            Add to Cart
                                        </button>
                                    </div>
                                </div>
                            </div>
                            
                            <div className="bg-white rounded-lg shadow-md overflow-hidden">
                                <div className="h-48 bg-gray-200 flex items-center justify-center">
                                    <svg className="w-16 h-16 text-gray-400" fill="currentColor" viewBox="0 0 20 20">
                                        <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z"/>
                                    </svg>
                                </div>
                                <div className="p-4">
                                    <h3 className="text-lg font-semibold text-gray-900 mb-2">Smart Watch</h3>
                                    <p className="text-gray-600 text-sm mb-2">Fitness tracking smartwatch</p>
                                    <div className="flex justify-between items-center">
                                        <span className="text-xl font-bold text-blue-600">$299.99</span>
                                        <button className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700">
                                            Add to Cart
                                        </button>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </section>
                    
                    <!-- Categories -->
                    <section className="bg-gray-50 py-16">
                        <div className="container mx-auto px-4">
                            <div className="text-center mb-12">
                                <h2 className="text-3xl font-bold text-gray-900 mb-4">Shop by Category</h2>
                                <p className="text-gray-600">Find products in your favorite categories</p>
                            </div>
                            
                            <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
                                <div className="bg-white rounded-lg p-6 text-center shadow-md hover:shadow-lg transition-shadow">
                                    <div className="w-16 h-16 bg-blue-100 rounded-full flex items-center justify-center mx-auto mb-4">
                                        <svg className="w-8 h-8 text-blue-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-lg font-semibold text-gray-900">Electronics</h3>
                                </div>
                                
                                <div className="bg-white rounded-lg p-6 text-center shadow-md hover:shadow-lg transition-shadow">
                                    <div className="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4">
                                        <svg className="w-8 h-8 text-green-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-lg font-semibold text-gray-900">Fashion</h3>
                                </div>
                                
                                <div className="bg-white rounded-lg p-6 text-center shadow-md hover:shadow-lg transition-shadow">
                                    <div className="w-16 h-16 bg-purple-100 rounded-full flex items-center justify-center mx-auto mb-4">
                                        <svg className="w-8 h-8 text-purple-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M13 6a3 3 0 11-6 0 3 3 0 016 0zM18 8a2 2 0 11-4 0 2 2 0 014 0zM14 15a4 4 0 00-8 0v3h8v-3z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-lg font-semibold text-gray-900">Home & Garden</h3>
                                </div>
                                
                                <div className="bg-white rounded-lg p-6 text-center shadow-md hover:shadow-lg transition-shadow">
                                    <div className="w-16 h-16 bg-red-100 rounded-full flex items-center justify-center mx-auto mb-4">
                                        <svg className="w-8 h-8 text-red-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-lg font-semibold text-gray-900">Sports</h3>
                                </div>
                            </div>
                        </div>
                    </section>
                </div>
                """
            },
            
            "portfolio": {
                "Home": """
                <div className="space-y-16">
                    <!-- Hero Section -->
                    <section className="relative min-h-screen flex items-center">
                        <div className="container mx-auto px-4">
                            <div className="max-w-4xl mx-auto text-center">
                                <h1 className="text-5xl md:text-7xl font-bold text-gray-900 mb-6">
                                    Creative <span className="text-blue-600">Developer</span>
                                </h1>
                                <p className="text-xl md:text-2xl text-gray-600 mb-8 max-w-3xl mx-auto">
                                    I design and build exceptional digital experiences that combine 
                                    beautiful aesthetics with powerful functionality.
                                </p>
                                <div className="flex flex-col sm:flex-row gap-4 justify-center">
                                    <button className="bg-blue-600 text-white px-8 py-4 rounded-lg font-semibold hover:bg-blue-700 transition-colors">
                                        View My Work
                                    </button>
                                    <button className="border-2 border-blue-600 text-blue-600 px-8 py-4 rounded-lg font-semibold hover:bg-blue-600 hover:text-white transition-colors">
                                        Get In Touch
                                    </button>
                                </div>
                            </div>
                        </div>
                    </section>
                    
                    <!-- About Preview -->
                    <section className="py-16">
                        <div className="container mx-auto px-4">
                            <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
                                <div>
                                    <h2 className="text-4xl font-bold text-gray-900 mb-6">About Me</h2>
                                    <p className="text-lg text-gray-600 mb-6">
                                        With over 5 years of experience in web development, I specialize in creating 
                                        modern, responsive applications using the latest technologies.
                                    </p>
                                    <p className="text-lg text-gray-600 mb-8">
                                        I'm passionate about clean code, user experience, and turning ideas into 
                                        reality through innovative design and development.
                                    </p>
                                    <button className="bg-blue-600 text-white px-6 py-3 rounded-lg font-semibold hover:bg-blue-700">
                                        Learn More About Me
                                    </button>
                                </div>
                                <div className="relative">
                                    <div className="w-full h-96 bg-gradient-to-br from-blue-400 to-purple-600 rounded-2xl flex items-center justify-center">
                                        <svg className="w-24 h-24 text-white" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                                        </svg>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </section>
                    
                    <!-- Featured Projects -->
                    <section className="py-16 bg-gray-50">
                        <div className="container mx-auto px-4">
                            <div className="text-center mb-12">
                                <h2 className="text-4xl font-bold text-gray-900 mb-4">Featured Projects</h2>
                                <p className="text-lg text-gray-600">Check out some of my recent work</p>
                            </div>
                            
                            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
                                <div className="bg-white rounded-lg shadow-lg overflow-hidden hover:shadow-xl transition-shadow">
                                    <div className="h-48 bg-gradient-to-r from-blue-500 to-purple-600 flex items-center justify-center">
                                        <svg className="w-16 h-16 text-white" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z"/>
                                        </svg>
                                    </div>
                                    <div className="p-6">
                                        <h3 className="text-xl font-semibold text-gray-900 mb-2">E-commerce Platform</h3>
                                        <p className="text-gray-600 mb-4">Full-stack e-commerce solution with React and Node.js</p>
                                        <div className="flex space-x-2 mb-4">
                                            <span className="bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded-full">React</span>
                                            <span className="bg-green-100 text-green-800 text-xs px-2 py-1 rounded-full">Node.js</span>
                                            <span className="bg-purple-100 text-purple-800 text-xs px-2 py-1 rounded-full">MongoDB</span>
                                        </div>
                                        <button className="text-blue-600 hover:text-blue-800 font-semibold">
                                            View Project →
                                        </button>
                                    </div>
                                </div>
                                
                                <div className="bg-white rounded-lg shadow-lg overflow-hidden hover:shadow-xl transition-shadow">
                                    <div className="h-48 bg-gradient-to-r from-green-500 to-blue-600 flex items-center justify-center">
                                        <svg className="w-16 h-16 text-white" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                                        </svg>
                                    </div>
                                    <div className="p-6">
                                        <h3 className="text-xl font-semibold text-gray-900 mb-2">Task Management App</h3>
                                        <p className="text-gray-600 mb-4">Collaborative project management with real-time updates</p>
                                        <div className="flex space-x-2 mb-4">
                                            <span className="bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded-full">Vue.js</span>
                                            <span className="bg-yellow-100 text-yellow-800 text-xs px-2 py-1 rounded-full">Firebase</span>
                                        </div>
                                        <button className="text-blue-600 hover:text-blue-800 font-semibold">
                                            View Project →
                                        </button>
                                    </div>
                                </div>
                                
                                <div className="bg-white rounded-lg shadow-lg overflow-hidden hover:shadow-xl transition-shadow">
                                    <div className="h-48 bg-gradient-to-r from-purple-500 to-pink-600 flex items-center justify-center">
                                        <svg className="w-16 h-16 text-white" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M13 6a3 3 0 11-6 0 3 3 0 016 0zM18 8a2 2 0 11-4 0 2 2 0 014 0zM14 15a4 4 0 00-8 0v3h8v-3z"/>
                                        </svg>
                                    </div>
                                    <div className="p-6">
                                        <h3 className="text-xl font-semibold text-gray-900 mb-2">Social Media Dashboard</h3>
                                        <p className="text-gray-600 mb-4">Analytics dashboard for social media management</p>
                                        <div className="flex space-x-2 mb-4">
                                            <span className="bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded-full">React</span>
                                            <span className="bg-red-100 text-red-800 text-xs px-2 py-1 rounded-full">D3.js</span>
                                        </div>
                                        <button className="text-blue-600 hover:text-blue-800 font-semibold">
                                            View Project →
                                        </button>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </section>
                    
                    <!-- Skills -->
                    <section className="py-16">
                        <div className="container mx-auto px-4">
                            <div className="text-center mb-12">
                                <h2 className="text-4xl font-bold text-gray-900 mb-4">Skills & Technologies</h2>
                                <p className="text-lg text-gray-600">Technologies I work with</p>
                            </div>
                            
                            <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-6 gap-8">
                                <div className="text-center">
                                    <div className="w-16 h-16 bg-blue-100 rounded-full flex items-center justify-center mx-auto mb-3">
                                        <svg className="w-8 h-8 text-blue-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-sm font-semibold text-gray-900">React</h3>
                                </div>
                                
                                <div className="text-center">
                                    <div className="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-3">
                                        <svg className="w-8 h-8 text-green-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-sm font-semibold text-gray-900">Node.js</h3>
                                </div>
                                
                                <div className="text-center">
                                    <div className="w-16 h-16 bg-purple-100 rounded-full flex items-center justify-center mx-auto mb-3">
                                        <svg className="w-8 h-8 text-purple-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M13 6a3 3 0 11-6 0 3 3 0 016 0zM18 8a2 2 0 11-4 0 2 2 0 014 0zM14 15a4 4 0 00-8 0v3h8v-3z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-sm font-semibold text-gray-900">MongoDB</h3>
                                </div>
                                
                                <div className="text-center">
                                    <div className="w-16 h-16 bg-yellow-100 rounded-full flex items-center justify-center mx-auto mb-3">
                                        <svg className="w-8 h-8 text-yellow-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-sm font-semibold text-gray-900">JavaScript</h3>
                                </div>
                                
                                <div className="text-center">
                                    <div className="w-16 h-16 bg-red-100 rounded-full flex items-center justify-center mx-auto mb-3">
                                        <svg className="w-8 h-8 text-red-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-sm font-semibold text-gray-900">Python</h3>
                                </div>
                                
                                <div className="text-center">
                                    <div className="w-16 h-16 bg-indigo-100 rounded-full flex items-center justify-center mx-auto mb-3">
                                        <svg className="w-8 h-8 text-indigo-600" fill="currentColor" viewBox="0 0 20 20">
                                            <path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                                        </svg>
                                    </div>
                                    <h3 className="text-sm font-semibold text-gray-900">AWS</h3>
                                </div>
                            </div>
                        </div>
                    </section>
                </div>
                """
            }
        }
        
        return content_templates.get(project_type, {})

    def _generate_component_specs(self, project_type: str) -> Dict[str, Any]:
        """Generate specifications for reusable components"""
        
        return {
            "cards": {
                "stat_card": {
                    "description": "Display key metrics and statistics",
                    "props": ["title", "value", "change", "icon", "color"],
                    "example": {
                        "title": "Total Revenue",
                        "value": "$45,231",
                        "change": "+12.5%",
                        "icon": "revenue",
                        "color": "green"
                    }
                },
                "product_card": {
                    "description": "Display product information with image and actions",
                    "props": ["name", "price", "image", "rating", "actions"],
                    "example": {
                        "name": "Premium Headphones",
                        "price": "$199.99",
                        "image": "headphones.jpg",
                        "rating": 4.5,
                        "actions": ["add_to_cart", "wishlist"]
                    }
                },
                "feature_card": {
                    "description": "Display features or services",
                    "props": ["title", "description", "icon", "link"],
                    "example": {
                        "title": "Fast Delivery",
                        "description": "Get your orders delivered within 24 hours",
                        "icon": "truck",
                        "link": "/shipping"
                    }
                }
            },
            "forms": {
                "contact_form": {
                    "description": "Contact form with validation",
                    "fields": ["name", "email", "message", "subject"],
                    "validation": "email_required, message_min_length"
                },
                "search_form": {
                    "description": "Search form with filters",
                    "fields": ["query", "category", "price_range", "sort"],
                    "validation": "query_required"
                }
            },
            "navigation": {
                "main_nav": {
                    "description": "Primary navigation menu",
                    "items": ["Home", "Products", "About", "Contact"],
                    "style": "horizontal"
                },
                "sidebar_nav": {
                    "description": "Sidebar navigation for dashboards",
                    "items": ["Dashboard", "Reports", "Settings", "Users"],
                    "style": "vertical"
                }
            }
        }

    def _generate_content_data(self, project_type: str) -> Dict[str, Any]:
        """Generate sample data for the project"""
        
        sample_data = {
            "analytics": {
                "metrics": [
                    {"name": "Total Users", "value": 2847, "change": "+12.5%", "trend": "up"},
                    {"name": "Revenue", "value": "$45,231", "change": "+8.2%", "trend": "up"},
                    {"name": "Conversion Rate", "value": "3.24%", "change": "-0.5%", "trend": "down"},
                    {"name": "Active Sessions", "value": 1247, "change": "+15.8%", "trend": "up"}
                ],
                "chart_data": {
                    "monthly": [1200, 1350, 1480, 1620, 1750, 1890, 2100, 2250, 2400, 2580, 2750, 2847],
                    "revenue": [32000, 35000, 35000, 42000, 45000, 45000, 52000, 55000, 55000, 62000, 65000, 68400]
                }
            },
            "ecommerce": {
                "products": [
                    {
                        "id": 1,
                        "name": "Premium Wireless Headphones",
                        "price": 199.99,
                        "original_price": 249.99,
                        "image": "headphones.jpg",
                        "rating": 4.5,
                        "reviews": 128,
                        "category": "Electronics",
                        "tags": ["audio", "wireless", "premium"]
                    },
                    {
                        "id": 2,
                        "name": "Smart Fitness Watch",
                        "price": 299.99,
                        "original_price": 349.99,
                        "image": "smartwatch.jpg",
                        "rating": 4.3,
                        "reviews": 89,
                        "category": "Wearables",
                        "tags": ["fitness", "smart", "health"]
                    }
                ],
                "categories": [
                    {"name": "Electronics", "count": 245, "image": "electronics.jpg"},
                    {"name": "Fashion", "count": 189, "image": "fashion.jpg"},
                    {"name": "Home & Garden", "count": 156, "image": "home.jpg"},
                    {"name": "Sports", "count": 98, "image": "sports.jpg"}
                ]
            },
            "portfolio": {
                "projects": [
                    {
                        "id": 1,
                        "title": "E-commerce Platform",
                        "description": "Full-stack e-commerce solution with React and Node.js",
                        "image": "ecommerce-project.jpg",
                        "technologies": ["React", "Node.js", "MongoDB", "Stripe"],
                        "demo_url": "https://demo-ecommerce.com",
                        "github_url": "https://github.com/user/ecommerce",
                        "featured": True
                    },
                    {
                        "id": 2,
                        "title": "Task Management App",
                        "description": "Collaborative project management with real-time updates",
                        "image": "task-app.jpg",
                        "technologies": ["Vue.js", "Firebase", "Socket.io"],
                        "demo_url": "https://demo-taskapp.com",
                        "github_url": "https://github.com/user/taskapp",
                        "featured": True
                    }
                ],
                "skills": [
                    {"name": "React", "level": 90},
                    {"name": "Node.js", "level": 85},
                    {"name": "Python", "level": 80},
                    {"name": "MongoDB", "level": 85},
                    {"name": "AWS", "level": 75}
                ]
            }
        }
        
        return sample_data.get(project_type, {})

    def _generate_image_specs(self, project_type: str) -> Dict[str, Any]:
        """Generate image specifications and placeholder URLs"""
        
        return {
            "categories": ["hero", "feature", "product", "team", "testimonial", "background"],
            "sizes": {
                "hero": "1920x1080",
                "feature": "800x600",
                "product": "400x400",
                "thumbnail": "200x200"
            },
            "placeholder_service": "https://via.placeholder.com",
            "stock_photos": {
                "electronics": "https://images.unsplash.com/photo-1498049794561-7780e7231661?w=800",
                "fashion": "https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=800",
                "technology": "https://images.unsplash.com/photo-1518709268805-4e9042af2176?w=800",
                "business": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=800"
            }
        }

    def _generate_navigation(self, project_type: str) -> Dict[str, Any]:
        """Generate navigation structure"""
        
        navigation_templates = {
            "analytics": {
                "main_menu": [
                    {"name": "Dashboard", "path": "/", "icon": "dashboard"},
                    {"name": "Reports", "path": "/reports", "icon": "chart"},
                    {"name": "Data Sources", "path": "/data-sources", "icon": "database"},
                    {"name": "Users", "path": "/users", "icon": "users"}
                ],
                "user_menu": [
                    {"name": "Profile", "path": "/profile"},
                    {"name": "Settings", "path": "/settings"},
                    {"name": "Logout", "path": "/logout"}
                ]
            },
            "ecommerce": {
                "main_menu": [
                    {"name": "Home", "path": "/", "icon": "home"},
                    {"name": "Products", "path": "/products", "icon": "grid"},
                    {"name": "Categories", "path": "/categories", "icon": "folder"},
                    {"name": "About", "path": "/about", "icon": "info"},
                    {"name": "Contact", "path": "/contact", "icon": "mail"}
                ],
                "user_menu": [
                    {"name": "Profile", "path": "/profile"},
                    {"name": "Orders", "path": "/orders"},
                    {"name": "Wishlist", "path": "/wishlist"},
                    {"name": "Cart", "path": "/cart", "badge": "cart_count"}
                ]
            }
        }
        
        return navigation_templates.get(project_type, {})

    def _generate_seo_content(self, project_type: str, project_name: str) -> Dict[str, Any]:
        """Generate SEO content for better search visibility"""
        
        seo_templates = {
            "analytics": {
                "meta_title": f"{project_name} - Advanced Analytics Dashboard",
                "meta_description": "Powerful analytics dashboard for data-driven insights and business intelligence.",
                "keywords": ["analytics", "dashboard", "data visualization", "business intelligence"],
                "og_title": f"{project_name} - Analytics Platform",
                "og_description": "Transform your data into actionable insights with our advanced analytics platform."
            },
            "ecommerce": {
                "meta_title": f"{project_name} - Premium Online Store",
                "meta_description": "Shop the latest products with fast delivery and exceptional customer service.",
                "keywords": ["online shopping", "ecommerce", "store", "products", "buy online"],
                "og_title": f"{project_name} - Your Online Store",
                "og_description": "Discover amazing products and enjoy a seamless shopping experience."
            },
            "portfolio": {
                "meta_title": f"{project_name} - Full Stack Developer",
                "meta_description": "Professional portfolio showcasing web development projects and skills.",
                "keywords": ["web developer", "portfolio", "full stack", "react", "node.js"],
                "og_title": f"{project_name} - Developer Portfolio",
                "og_description": "Check out my latest web development projects and get in touch."
            }
        }
        
        return seo_templates.get(project_type, {
            "meta_title": f"{project_name} - Modern Web Application",
            "meta_description": f"Experience the power of {project_name} - a modern web application.",
            "keywords": ["web application", "modern", "responsive", "user-friendly"],
            "og_title": f"{project_name} - Web Application",
            "og_description": f"Discover what {project_name} can do for you."
        })

    def _initialize_project_content(self) -> Dict[str, Any]:
        """Initialize project-specific content templates"""
        
        return {
            "analytics": {
                "theme": "dark",
                "primary_color": "#3B82F6",
                "secondary_color": "#1E293B",
                "accent_color": "#06B6D4"
            },
            "ecommerce": {
                "theme": "light",
                "primary_color": "#EF4444",
                "secondary_color": "#F9FAFB",
                "accent_color": "#10B981"
            },
            "portfolio": {
                "theme": "modern",
                "primary_color": "#6366F1",
                "secondary_color": "#F8FAFC",
                "accent_color": "#8B5CF6"
            }
        }


# Singleton instance
content_generator = ContentGenerator()