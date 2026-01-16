#!/usr/bin/env python3
"""
Interactive Chat Interface Agent
Provides ChatGPT-like conversation system for follow-up questions and modifications
"""

import os
import json
import uuid
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path
import re

class InteractiveChatAgent:
    """
    Advanced Interactive Chat Agent
    Features:
    - ChatGPT-like conversation interface
    - Context-aware follow-up questions
    - Project modification capabilities
    - Intelligent suggestions and recommendations
    - Conversation history management
    - Real-time chat with WebSocket support
    - Multi-project chat sessions
    - Code modification and analysis
    """
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.active_sessions = {}
        self.conversation_history = {}
        self.project_contexts = {}
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
    
    def create_chat_session(self, project_path: str = None, user_id: str = None) -> Dict:
        """
        Create a new chat session for a project
        
        Args:
            project_path: Path to the project (optional)
            user_id: User identifier (optional)
            
        Returns:
            Dictionary with session information
        """
        session_id = str(uuid.uuid4())[:8]
        
        # Create session
        session = {
            'id': session_id,
            'project_path': project_path,
            'user_id': user_id or 'anonymous',
            'created_at': datetime.now(),
            'messages': [],
            'context': {
                'project_type': None,
                'current_page': None,
                'recent_changes': [],
                'user_preferences': {}
            },
            'status': 'active'
        }
        
        # Load project context if provided
        if project_path and os.path.exists(project_path):
            session['context'] = self._load_project_context(project_path)
        
        self.active_sessions[session_id] = session
        self.conversation_history[session_id] = []
        
        self.logger.info(f"Created chat session {session_id} for project: {project_path}")
        
        return {
            'success': True,
            'session_id': session_id,
            'message': 'Chat session created successfully',
            'welcome_message': self._generate_welcome_message(session)
        }
    
    def _load_project_context(self, project_path: str) -> Dict:
        """Load project context for chat"""
        context = {
            'project_type': 'unknown',
            'technologies': [],
            'pages': [],
            'components': [],
            'features': [],
            'structure': {},
            'last_modified': datetime.now()
        }
        
        try:
            # Analyze frontend structure
            frontend_path = os.path.join(project_path, "frontend", "src")
            if os.path.exists(frontend_path):
                # Get pages
                pages_path = os.path.join(frontend_path, "pages")
                if os.path.exists(pages_path):
                    context['pages'] = [f.replace('.jsx', '') for f in os.listdir(pages_path) if f.endswith('.jsx')]
                
                # Get components
                components_path = os.path.join(frontend_path, "components")
                if os.path.exists(components_path):
                    components = []
                    for root, dirs, files in os.walk(components_path):
                        for file in files:
                            if file.endswith('.jsx'):
                                relative_path = os.path.relpath(os.path.join(root, file), components_path)
                                components.append(relative_path)
                    context['components'] = components
                
                # Get package.json info
                package_json_path = os.path.join(project_path, "frontend", "package.json")
                if os.path.exists(package_json_path):
                    with open(package_json_path, 'r') as f:
                        package_data = json.load(f)
                        context['technologies'] = list(package_data.get("dependencies", {}).keys())
            
            # Determine project type
            context['project_type'] = self._determine_project_type(context)
            
        except Exception as e:
            self.logger.error(f"Error loading project context: {e}")
        
        return context
    
    def _determine_project_type(self, context: Dict) -> str:
        """Determine project type from context"""
        pages = [p.lower() for p in context.get('pages', [])]
        components = [c.lower() for c in context.get('components', [])]
        
        # Analytics dashboard indicators
        if any(keyword in ' '.join(pages + components) for keyword in ['dashboard', 'analytics', 'reports', 'chart']):
            return "analytics_dashboard"
        
        # E-commerce indicators
        elif any(keyword in ' '.join(pages + components) for keyword in ['product', 'cart', 'shop', 'order', 'checkout']):
            return "ecommerce_platform"
        
        # Portfolio indicators
        elif any(keyword in ' '.join(pages + components) for keyword in ['portfolio', 'project', 'about', 'skills']):
            return "portfolio_website"
        
        # Blog indicators
        elif any(keyword in ' '.join(pages + components) for keyword in ['blog', 'post', 'article']):
            return "blog_platform"
        
        # Chat application indicators
        elif any(keyword in ' '.join(pages + components) for keyword in ['chat', 'message', 'conversation']):
            return "chat_application"
        
        # Video streaming indicators
        elif any(keyword in ' '.join(pages + components) for keyword in ['video', 'watch', 'stream']):
            return "video_streaming"
        
        else:
            return "web_application"
    
    def _generate_welcome_message(self, session: Dict) -> str:
        """Generate contextual welcome message"""
        project_type = session['context']['project_type']
        
        welcome_messages = {
            "analytics_dashboard": """🎉 Welcome to your Analytics Dashboard Chat!

I'm your AI assistant for this analytics project. I can help you with:
• Adding new charts and visualizations
• Modifying dashboard layouts
• Adding new data sources
• Customizing themes and colors
• Adding user management features
• Creating custom reports

What would you like to modify or improve in your dashboard?""",
            
            "ecommerce_platform": """🛒 Welcome to your E-commerce Platform Chat!

I'm your AI assistant for this online store project. I can help you with:
• Adding new product categories
• Modifying the shopping cart
• Adding payment integration
• Creating custom checkout flow
• Adding product reviews
• Implementing inventory management

What feature would you like to add or modify?""",
            
            "portfolio_website": """🎨 Welcome to your Portfolio Website Chat!

I'm your AI assistant for this portfolio project. I can help you with:
• Adding new project showcases
• Modifying the about section
• Adding contact forms
• Creating new sections (blog, resume, etc.)
• Customizing animations
• Adding social media integration

What would you like to enhance in your portfolio?""",
            
            "blog_platform": """📝 Welcome to your Blog Platform Chat!

I'm your AI assistant for this blog project. I can help you with:
• Adding new post categories
• Implementing comment system
• Creating newsletter signup
• Adding search functionality
• Implementing user authentication
• Adding social sharing features

What feature would you like to add to your blog?""",
            
            "chat_application": """💬 Welcome to your Chat Application Chat!

I'm your AI assistant for this messaging project. I can help you with:
• Adding new chat rooms
• Implementing file sharing
• Adding emoji support
• Creating user profiles
• Adding message reactions
• Implementing voice/video calls

What feature would you like to add to your chat app?""",
            
            "video_streaming": """🎬 Welcome to your Video Streaming Chat!

I'm your AI assistant for this streaming project. I can help you with:
• Adding video categories
• Implementing playlists
• Adding user subscriptions
• Creating recommendation system
• Adding video comments
• Implementing video quality options

What feature would you like to enhance?""",
            
            "web_application": """🚀 Welcome to your Web Application Chat!

I'm your AI assistant for this project. I can help you with:
• Adding new pages and features
• Modifying existing components
• Adding new functionality
• Customizing the design
• Implementing new integrations
• Optimizing performance

What would you like to work on?"""
        }
        
        return welcome_messages.get(project_type, welcome_messages["web_application"])
    
    def process_message(self, session_id: str, message: str, message_type: str = "text") -> Dict:
        """
        Process a user message and generate response
        
        Args:
            session_id: Chat session ID
            message: User message
            message_type: Type of message (text, code, file, etc.)
            
        Returns:
            Dictionary with response information
        """
        if session_id not in self.active_sessions:
            return {
                'success': False,
                'error': 'Session not found',
                'session_id': session_id
            }
        
        session = self.active_sessions[session_id]
        
        try:
            # Add user message to history
            user_message = {
                'id': str(uuid.uuid4())[:8],
                'type': 'user',
                'content': message,
                'timestamp': datetime.now(),
                'message_type': message_type
            }
            
            session['messages'].append(user_message)
            self.conversation_history[session_id].append(user_message)
            
            # Process the message and generate response
            response = self._generate_response(session, message, message_type)
            
            # Add AI response to history
            ai_message = {
                'id': str(uuid.uuid4())[:8],
                'type': 'ai',
                'content': response['message'],
                'timestamp': datetime.now(),
                'actions': response.get('actions', []),
                'suggestions': response.get('suggestions', [])
            }
            
            session['messages'].append(ai_message)
            self.conversation_history[session_id].append(ai_message)
            
            self.logger.info(f"Processed message in session {session_id}: {message[:50]}...")
            
            return {
                'success': True,
                'response': ai_message,
                'session_id': session_id,
                'context_updates': response.get('context_updates', {})
            }
            
        except Exception as e:
            self.logger.error(f"Error processing message: {e}")
            return {
                'success': False,
                'error': str(e),
                'session_id': session_id
            }
    
    def _generate_response(self, session: Dict, message: str, message_type: str) -> Dict:
        """Generate AI response based on user message and context"""
        
        # Determine intent and generate appropriate response
        intent = self._analyze_intent(message)
        
        responses = {
            'modification': self._handle_modification_request,
            'feature_request': self._handle_feature_request,
            'question': self._handle_question,
            'explanation': self._handle_explanation_request,
            'general': self._handle_general_conversation
        }
        
        handler = responses.get(intent, self._handle_general_conversation)
        return handler(session, message, message_type)
    
    def _analyze_intent(self, message: str) -> str:
        """Analyze user message intent"""
        message_lower = message.lower()
        
        # Modification keywords
        if any(keyword in message_lower for keyword in ['change', 'modify', 'update', 'edit', 'alter', 'adjust']):
            return 'modification'
        
        # Feature request keywords
        if any(keyword in message_lower for keyword in ['add', 'create', 'implement', 'build', 'include', 'add feature']):
            return 'feature_request'
        
        # Question keywords
        if any(keyword in message_lower for keyword in ['what', 'how', 'why', 'when', 'where', '?']):
            return 'question'
        
        # Explanation keywords
        if any(keyword in message_lower for keyword in ['explain', 'tell me about', 'describe', 'show me']):
            return 'explanation'
        
        return 'general'
    
    def _handle_modification_request(self, session: Dict, message: str, message_type: str) -> Dict:
        """Handle project modification requests"""
        project_path = session.get('project_path')
        
        if not project_path or not os.path.exists(project_path):
            return {
                'message': "I can't modify the project because the project path is not available or doesn't exist. Please provide a valid project path.",
                'suggestions': [
                    "Upload or create a new project",
                    "Check if the project path is correct"
                ]
            }
        
        # Analyze modification request
        modification_details = self._analyze_modification_request(message, session['context'])
        
        response_message = f"I'll help you modify your {session['context']['project_type'].replace('_', ' ')} project.\n\n"
        response_message += f"Modification Request: {modification_details['description']}\n\n"
        response_message += "I'll analyze the current project structure and implement the requested changes."
        
        return {
            'message': response_message,
            'actions': [
                {
                    'type': 'modify_project',
                    'project_path': project_path,
                    'modifications': modification_details['actions'],
                    'description': modification_details['description']
                }
            ],
            'suggestions': [
                "Would you like me to show you the specific files that will be modified?",
                "Should I create a backup before making changes?",
                "Do you want to preview the changes before applying them?"
            ]
        }
    
    def _analyze_modification_request(self, message: str, context: Dict) -> Dict:
        """Analyze modification request and generate actions"""
        
        # This would typically use AI to analyze the request
        # For now, providing basic pattern matching
        
        message_lower = message.lower()
        actions = []
        description = ""
        
        # Color/styling changes
        if any(keyword in message_lower for keyword in ['color', 'style', 'theme', 'css']):
            actions.append({
                'type': 'update_styling',
                'target': 'components',
                'changes': 'Update colors and styling'
            })
            description = "Update styling and colors"
        
        # Component modifications
        if any(keyword in message_lower for keyword in ['component', 'page', 'section']):
            actions.append({
                'type': 'modify_component',
                'target': 'selected_components',
                'changes': 'Update component structure'
            })
            description = "Modify components and pages"
        
        # Add new features
        if any(keyword in message_lower for keyword in ['add', 'new', 'create']):
            actions.append({
                'type': 'add_feature',
                'target': 'project',
                'changes': 'Add new functionality'
            })
            description = "Add new features and functionality"
        
        # If no specific action detected, suggest general analysis
        if not actions:
            actions.append({
                'type': 'analyze_and_suggest',
                'target': 'project',
                'changes': 'Analyze project and suggest modifications'
            })
            description = "Analyze project and suggest modifications"
        
        return {
            'description': description,
            'actions': actions
        }
    
    def _handle_feature_request(self, session: Dict, message: str, message_type: str) -> Dict:
        """Handle new feature requests"""
        
        feature_analysis = self._analyze_feature_request(message, session['context'])
        
        response_message = f"Great idea! I'll help you add: {feature_analysis['feature_name']}\n\n"
        response_message += f"Description: {feature_analysis['description']}\n\n"
        response_message += "I'll create the necessary components and integrate them into your project."
        
        return {
            'message': response_message,
            'actions': [
                {
                    'type': 'add_feature',
                    'feature': feature_analysis,
                    'project_path': session.get('project_path')
                }
            ],
            'suggestions': [
                "Would you like me to show you the implementation plan?",
                "Should I add any specific styling preferences?",
                "Do you need this feature integrated with existing components?"
            ]
        }
    
    def _analyze_feature_request(self, message: str, context: Dict) -> Dict:
        """Analyze feature request and return implementation details"""
        
        # Basic pattern matching - in production this would use AI
        message_lower = message.lower()
        
        feature_templates = {
            'search': {
                'name': 'Search Functionality',
                'description': 'Add search capability to your project',
                'components': ['SearchBar', 'SearchResults', 'SearchFilters'],
                'pages': ['Search Page'],
                'features': ['Real-time search', 'Filter options', 'Search history']
            },
            'filter': {
                'name': 'Filter System',
                'description': 'Add filtering options to your content',
                'components': ['FilterPanel', 'FilterOptions', 'ActiveFilters'],
                'pages': ['Filter Page'],
                'features': ['Multiple criteria', 'Active filter display', 'Clear filters']
            },
            'notification': {
                'name': 'Notification System',
                'description': 'Add notification capabilities',
                'components': ['NotificationCenter', 'NotificationItem', 'NotificationSettings'],
                'pages': ['Notifications Page'],
                'features': ['Real-time notifications', 'Settings management', 'Notification history']
            },
            'user_profile': {
                'name': 'User Profile Management',
                'description': 'Add user profile features',
                'components': ['ProfileCard', 'ProfileEdit', 'ProfileSettings'],
                'pages': ['Profile Page'],
                'features': ['Profile editing', 'Avatar upload', 'Privacy settings']
            }
        }
        
        # Find matching feature
        for feature_key, feature_data in feature_templates.items():
            if feature_key in message_lower:
                return feature_data
        
        # Default feature template
        return {
            'name': 'Custom Feature',
            'description': 'Custom feature based on your request',
            'components': ['CustomComponent'],
            'pages': ['CustomPage'],
            'features': ['Custom functionality']
        }
    
    def _handle_question(self, session: Dict, message: str, message_type: str) -> Dict:
        """Handle user questions about the project"""
        
        context = session['context']
        
        # Generate contextual response based on project type and question
        response_message = self._generate_contextual_answer(message, context)
        
        return {
            'message': response_message,
            'suggestions': [
                "Would you like me to show you how this feature works?",
                "Should I explain the code implementation?",
                "Do you want to see examples of similar features?"
            ]
        }
    
    def _generate_contextual_answer(self, question: str, context: Dict) -> str:
        """Generate contextual answer based on project and question"""
        
        question_lower = question.lower()
        project_type = context['project_type']
        
        # Project-specific answers
        if project_type == 'analytics_dashboard':
            if 'chart' in question_lower:
                return """Your analytics dashboard includes several chart types:
                
📊 **Available Charts:**
• Line Charts - For trend analysis over time
• Bar Charts - For categorical data comparison
• Pie Charts - For proportional data visualization
• Area Charts - For cumulative data display
• Scatter Plots - For correlation analysis

Each chart is built with modern libraries like Chart.js or Recharts and includes interactive features like hover effects and zoom capabilities."""
            
            elif 'data' in question_lower:
                return """Your dashboard can handle multiple data sources:
                
📈 **Data Sources:**
• API endpoints for real-time data
• CSV/JSON file uploads
• Database connections
• External service integrations

The data is processed through a centralized state management system and can be filtered and manipulated in real-time."""
        
        elif project_type == 'ecommerce_platform':
            if 'payment' in question_lower:
                return """Your e-commerce platform supports multiple payment methods:
                
💳 **Payment Options:**
• Credit/Debit Cards (Stripe integration ready)
• PayPal integration
• Digital wallets (Apple Pay, Google Pay)
• Bank transfers
• Cryptocurrency (Bitcoin, Ethereum)

All payments are processed securely through encrypted connections."""
            
            elif 'cart' in question_lower:
                return """Your shopping cart includes advanced features:
                
🛒 **Cart Functionality:**
• Add/remove items with quantity controls
• Apply discount codes and coupons
• Save cart for later (guest checkout)
• Real-time price calculations
• Cross-device cart synchronization"""
        
        # Generic project information
        elif 'pages' in question_lower:
            pages_info = "\n".join([f"• {page.replace('_', ' ').title()}" for page in context.get('pages', [])])
            return f"Your project includes these pages:\n\n{pages_info}"
        
        elif 'components' in question_lower:
            components_info = "\n".join([f"• {comp.replace('.jsx', '').replace('_', ' ').title()}" for comp in context.get('components', [])])
            return f"Your project includes these key components:\n\n{components_info}"
        
        # Default answer
        return f"""I can help you with information about your {project_type.replace('_', ' ')} project. 

**Current Project Info:**
• Project Type: {project_type.replace('_', ' ').title()}
• Pages: {len(context.get('pages', []))} pages
• Components: {len(context.get('components', []))} components
• Technologies: {', '.join(list(context.get('technologies', []))[:5])}

What specific aspect would you like to know more about?"""
    
    def _handle_explanation_request(self, session: Dict, message: str, message_type: str) -> Dict:
        """Handle requests for explanations"""
        
        explanation = self._generate_detailed_explanation(message, session['context'])
        
        return {
            'message': explanation,
            'suggestions': [
                "Would you like to see the actual code implementation?",
                "Should I explain how this integrates with other features?",
                "Do you want to see usage examples?"
            ]
        }
    
    def _generate_detailed_explanation(self, request: str, context: Dict) -> str:
        """Generate detailed explanation based on request"""
        
        request_lower = request.lower()
        
        if 'structure' in request_lower:
            return self._explain_project_structure(context)
        
        elif 'technology' in request_lower or 'tech' in request_lower:
            return self._explain_technologies(context)
        
        elif 'component' in request_lower:
            return self._explain_components(context)
        
        elif 'how it works' in request_lower or 'functionality' in request_lower:
            return self._explain_functionality(context)
        
        else:
            return self._generate_general_explanation(context)
    
    def _explain_project_structure(self, context: Dict) -> str:
        """Explain project structure"""
        project_type = context['project_type']
        
        structure_explanations = {
            "analytics_dashboard": """📁 **Your Analytics Dashboard Structure:**

```
frontend/
├── src/
│   ├── pages/
│   │   ├── Dashboard.jsx          # Main dashboard view
│   │   ├── Reports.jsx           # Reports and analytics
│   │   └── Settings.jsx          # Dashboard settings
│   ├── components/
│   │   ├── Charts/               # Chart components
│   │   │   ├── LineChart.jsx
│   │   │   ├── BarChart.jsx
│   │   │   └── PieChart.jsx
│   │   ├── Layout/               # Layout components
│   │   │   ├── Header.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   └── Footer.jsx
│   │   └── Common/               # Reusable components
│   └── utils/
│       ├── dataProcessing.js     # Data transformation
│       └── chartConfig.js        # Chart configurations
```

**Key Features:**
• Modular component architecture
• Responsive design with Tailwind CSS
• Real-time data updates
• Interactive charts and visualizations""",
            
            "ecommerce_platform": """📁 **Your E-commerce Platform Structure:**

```
frontend/
├── src/
│   ├── pages/
│   │   ├── Home.jsx              # Product catalog
│   │   ├── ProductDetail.jsx     # Individual product page
│   │   ├── Cart.jsx              # Shopping cart
│   │   ├── Checkout.jsx          # Checkout process
│   │   └── Profile.jsx           # User profile
│   ├── components/
│   │   ├── Product/              # Product-related components
│   │   │   ├── ProductCard.jsx
│   │   │   ├── ProductGrid.jsx
│   │   │   └── ProductFilters.jsx
│   │   ├── Cart/                 # Cart components
│   │   │   ├── CartItem.jsx
│   │   │   └── CartSummary.jsx
│   │   └── Layout/               # Layout components
│   └── store/                    # State management
│       ├── slices/
│       │   ├── cartSlice.js
│       │   ├── productsSlice.js
│       │   └── userSlice.js
```

**Key Features:**
• Redux Toolkit for state management
• React Router for navigation
• Responsive product catalog
• Secure checkout process""",
            
            "portfolio_website": """📁 **Your Portfolio Website Structure:**

```
frontend/
├── src/
│   ├── pages/
│   │   ├── Home.jsx              # Landing page
│   │   ├── About.jsx             # About section
│   │   ├── Projects.jsx          # Project showcase
│   │   └── Contact.jsx           # Contact form
│   ├── components/
│   │   ├── Project/              # Project components
│   │   │   ├── ProjectCard.jsx
│   │   │   ├── ProjectDetail.jsx
│   │   │   └── ProjectFilter.jsx
│   │   ├── Layout/               # Layout components
│   │   │   ├── Header.jsx
│   │   │   ├── Navigation.jsx
│   │   │   └── Footer.jsx
│   └── assets/
│       ├── images/               # Project images
│       └── icons/                # UI icons
```

**Key Features:**
• Modern responsive design
• Interactive project galleries
• Smooth animations and transitions
• SEO-optimized structure""",
            
            "blog_platform": """📁 **Your Blog Platform Structure:**

```
frontend/
├── src/
│   ├── pages/
│   │   ├── Home.jsx              # Blog homepage
│   │   ├── PostDetail.jsx        # Individual post view
│   │   ├── Category.jsx          # Category pages
│   │   └── Author.jsx            # Author profiles
│   ├── components/
│   │   ├── Post/                 # Post components
│   │   │   ├── PostCard.jsx
│   │   │   ├── PostList.jsx
│   │   │   └── PostContent.jsx
│   │   ├── Comment/              # Comment system
│   │   │   ├── CommentList.jsx
│   │   │   ├── CommentForm.jsx
│   │   │   └── CommentItem.jsx
│   └── hooks/
│       ├── usePosts.js           # Post data hooks
│       └── useComments.js        # Comment hooks
```

**Key Features:**
• Rich text editor for posts
• Comment and reply system
• Category and tag organization
• Search and filtering""",
            
            "chat_application": """📁 **Your Chat Application Structure:**

```
frontend/
├── src/
│   ├── pages/
│   │   ├── Chat.jsx              # Main chat interface
│   │   ├── Login.jsx             # User authentication
│   │   └── Profile.jsx           # User profiles
│   ├── components/
│   │   ├── Chat/                 # Chat components
│   │   │   ├── MessageList.jsx
│   │   │   ├── MessageInput.jsx
│   │   │   ├── ChatRoom.jsx
│   │   │   └── OnlineUsers.jsx
│   │   ├── User/                 # User components
│   │   │   ├── UserList.jsx
│   │   │   ├── UserStatus.jsx
│   │   │   └── UserProfile.jsx
│   └── services/
│       ├── socket.js             # WebSocket service
│       └── chatAPI.js            # Chat API calls
```

**Key Features:**
• Real-time messaging with WebSocket
• User presence indicators
• Message history and search
• File sharing capabilities""",
            
            "video_streaming": """📁 **Your Video Streaming Structure:**

```
frontend/
├── src/
│   ├── pages/
│   │   ├── Home.jsx              # Video catalog
│   │   ├── Watch.jsx             # Video player
│   │   ├── Upload.jsx            # Video upload
│   │   └── Playlist.jsx          # Video playlists
│   ├── components/
│   │   ├── Video/                # Video components
│   │   │   ├── VideoPlayer.jsx
│   │   │   ├── VideoCard.jsx
│   │   │   ├── VideoControls.jsx
│   │   │   └── VideoList.jsx
│   │   ├── Upload/               # Upload components
│   │   │   ├── UploadForm.jsx
│   │   │   ├── UploadProgress.jsx
│   │   │   └── VideoPreview.jsx
│   └── utils/
│       ├── videoProcessing.js    # Video processing
│       └── playerConfig.js       # Player settings
```

**Key Features:**
• Custom video player with controls
• Video upload and processing
• Playlist management
• Quality selection and streaming""",
            
            "web_application": """📁 **Your Web Application Structure:**

```
frontend/
├── src/
│   ├── pages/                    # Application pages
│   ├── components/               # Reusable components
│   │   ├── Layout/               # Layout components
│   │   ├── Common/               # Common UI components
│   │   └── Feature/              # Feature-specific components
│   ├── hooks/                    # Custom React hooks
│   ├── services/                 # API and external services
│   ├── store/                    # State management
│   ├── utils/                    # Utility functions
│   └── assets/                   # Static assets
```

**Key Features:**
• Modern React architecture
• Component-based design
• Responsive layout
• Scalable structure"""
        }
        
        return structure_explanations.get(project_type, structure_explanations["web_application"])
    
    def _explain_technologies(self, context: Dict) -> str:
        """Explain technologies used"""
        technologies = context.get('technologies', [])
        
        tech_explanations = {
            'react': """⚛️ **React** - A JavaScript library for building user interfaces
• Component-based architecture
• Virtual DOM for efficient updates
• Rich ecosystem of libraries
• Strong community support""",
            
            'react-router-dom': """🛣️ **React Router** - Client-side routing for React applications
• Declarative routing
• Nested routes support
• Navigation guards
• Programmatic navigation""",
            
            '@reduxjs/toolkit': """📦 **Redux Toolkit** - Modern Redux with less boilerplate
• Simplified Redux setup
• Built-in immutability
• DevTools integration
• Async operation support""",
            
            'axios': """🌐 **Axios** - Promise-based HTTP client
• Request/response interceptors
• Automatic JSON parsing
• Error handling
• Cancel token support""",
            
            'tailwindcss': """🎨 **Tailwind CSS** - Utility-first CSS framework
• Rapid UI development
• Consistent design system
• Mobile-first responsive design
• Highly customizable""",
            
            'vite': """⚡ **Vite** - Next-generation frontend build tool
• Lightning-fast HMR
• Optimized production builds
• Modern ES modules support
• Plugin ecosystem""",
            
            'express': """🚀 **Express.js** - Minimalist web framework for Node.js
• Fast and unopinionated
• Middleware support
• RESTful API design
• Extensive ecosystem""",
            
            'mongoose': """🗄️ **Mongoose** - MongoDB object modeling for Node.js
• Schema validation
• Middleware support
• Query building
• Population of related documents""",
            
            'cors': """🔗 **CORS** - Cross-Origin Resource Sharing middleware
• Enables cross-origin requests
• Configurable origin policies
• Security controls
• Easy integration"""
        }
        
        explanation = "🛠️ **Technologies Used in Your Project:**\n\n"
        
        for tech in technologies[:8]:  # Limit to 8 technologies
            if tech in tech_explanations:
                explanation += tech_explanations[tech] + "\n\n"
            else:
                explanation += f"• **{tech}** - Modern development tool/library\n\n"
        
        return explanation
    
    def _explain_components(self, context: Dict) -> str:
        """Explain components structure"""
        components = context.get('components', [])
        
        if not components:
            return "Your project doesn't have specific components defined yet. Components are the building blocks of your React application."
        
        explanation = "🧩 **Component Architecture:**\n\n"
        explanation += "Your project uses a modular component structure:\n\n"
        
        # Group components by directory
        component_groups = {}
        for comp in components:
            if '/' in comp:
                directory = comp.split('/')[0]
                if directory not in component_groups:
                    component_groups[directory] = []
                component_groups[directory].append(comp)
            else:
                if 'root' not in component_groups:
                    component_groups['root'] = []
                component_groups['root'].append(comp)
        
        for group, comps in component_groups.items():
            group_name = group.replace('_', ' ').title() if group != 'root' else 'Root Components'
            explanation += f"**{group_name}:**\n"
            for comp in comps:
                comp_name = comp.replace('.jsx', '').replace('_', ' ').title()
                explanation += f"• {comp_name}\n"
            explanation += "\n"
        
        explanation += "**Component Benefits:**\n"
        explanation += "• Reusable across different pages\n"
        explanation += "• Maintainable and testable code\n"
        explanation += "• Consistent design patterns\n"
        explanation += "• Easy to modify and extend\n"
        
        return explanation
    
    def _explain_functionality(self, context: Dict) -> str:
        """Explain project functionality"""
        project_type = context['project_type']
        
        functionality_explanations = {
            "analytics_dashboard": """📊 **Dashboard Functionality:**

**Data Visualization:**
• Interactive charts and graphs
• Real-time data updates
• Customizable dashboard layouts
• Export capabilities for reports

**User Management:**
• Role-based access control
• User authentication
• Personalized dashboards
• Activity tracking

**Reporting:**
• Automated report generation
• Scheduled email reports
• Custom report builder
• Data export in multiple formats""",
            
            "ecommerce_platform": """🛒 **E-commerce Functionality:**

**Product Management:**
• Product catalog with categories
• Advanced search and filtering
• Product variations and options
• Inventory tracking

**Shopping Experience:**
• Add to cart functionality
• Wishlist and favorites
• Guest and registered checkout
• Multiple payment options

**Order Management:**
• Order processing workflow
• Order tracking and history
• Email notifications
• Return and refund system""",
            
            "portfolio_website": """🎨 **Portfolio Functionality:**

**Project Showcase:**
• Interactive project galleries
• Detailed project descriptions
• Technology stack display
• Live demo links

**Professional Presentation:**
• Responsive design for all devices
• SEO optimization
• Social media integration
• Contact form functionality

**Content Management:**
• Easy content updates
• Project filtering and sorting
• Image optimization
• Fast loading performance""",
            
            "blog_platform": """📝 **Blog Platform Functionality:**

**Content Creation:**
• Rich text editor for posts
• Markdown support
• Image and media embedding
• Draft and publish workflow

**Content Organization:**
• Category and tag system
• Search functionality
• Archive organization
• Related posts suggestions

**User Engagement:**
• Comment system
• Social sharing buttons
• Newsletter subscription
• Author profiles and bio""",
            
            "chat_application": """💬 **Chat Application Functionality:**

**Real-time Messaging:**
• Instant message delivery
• Message history
• Typing indicators
• Online status display

**User Features:**
• User profiles and avatars
• Private and group chats
• File and media sharing
• Message search

**Chat Management:**
• Chat rooms and channels
• Message moderation
• Notification settings
• Chat backup and export""",
            
            "video_streaming": """🎬 **Video Streaming Functionality:**

**Video Management:**
• Video upload and encoding
• Multiple format support
• Thumbnail generation
• Metadata management

**Playback Features:**
• Custom video player
• Quality selection
• Subtitle support
• Playback speed control

**User Experience:**
• Playlist creation
• Watch history
• Favorites and bookmarks
• Recommendation system""",
            
            "web_application": """🚀 **Web Application Functionality:**

**Core Features:**
• Responsive user interface
• Data management and processing
• User authentication
• API integration

**User Experience:**
• Smooth navigation
• Loading states and feedback
• Error handling
• Accessibility compliance

**Performance:**
• Optimized loading
• Efficient data caching
• Mobile-friendly design
• Cross-browser compatibility"""
        }
        
        return functionality_explanations.get(project_type, functionality_explanations["web_application"])
    
    def _generate_general_explanation(self, context: Dict) -> str:
        """Generate general project explanation"""
        project_type = context['project_type']
        
        explanations = {
            "analytics_dashboard": "Your analytics dashboard provides comprehensive data visualization and business intelligence features for monitoring key metrics and generating insights.",
            "ecommerce_platform": "Your e-commerce platform is a complete online store solution with product management, shopping cart, and secure checkout functionality.",
            "portfolio_website": "Your portfolio website showcases your work, skills, and experience in a professional and visually appealing format.",
            "blog_platform": "Your blog platform enables content creation, organization, and engagement through posts, comments, and user interaction.",
            "chat_application": "Your chat application provides real-time messaging capabilities with user management and communication features.",
            "video_streaming": "Your video streaming platform enables video upload, playback, and management with a custom player and user features.",
            "web_application": "Your web application is a modern, responsive solution built with current best practices and scalable architecture."
        }
        
        base_explanation = explanations.get(project_type, explanations["web_application"])
        
        return f"""📋 **Project Overview:**

{base_explanation}

**Technical Highlights:**
• Built with modern React and responsive design
• Component-based architecture for maintainability
• Optimized performance and user experience
• Scalable structure for future enhancements

**What's Next:**
I can help you add new features, modify existing functionality, or explain any specific aspect of your project in detail."""
    
    def _handle_general_conversation(self, session: Dict, message: str, message_type: str) -> Dict:
        """Handle general conversation"""
        
        responses = [
            "That's an interesting point! How can I help you improve your project?",
            "I understand what you're looking for. What specific feature or modification would you like to work on?",
            "Great question! Let me know what aspect of your project you'd like to explore further.",
            "I'm here to help! What would you like to add or modify in your project?",
            "Thanks for sharing! What functionality would you like to implement next?"
        ]
        
        import random
        response_message = random.choice(responses)
        
        return {
            'message': response_message,
            'suggestions': [
                "Tell me about a feature you'd like to add",
                "Show me how to modify an existing component",
                "Explain the project structure",
                "Help me customize the styling"
            ]
        }
    
    def get_session_messages(self, session_id: str, limit: int = 50) -> Dict:
        """Get messages from a chat session"""
        if session_id not in self.active_sessions:
            return {'error': 'Session not found'}
        
        session = self.active_sessions[session_id]
        messages = session['messages'][-limit:] if limit else session['messages']
        
        return {
            'success': True,
            'session_id': session_id,
            'messages': messages,
            'total_messages': len(session['messages'])
        }
    
    def update_session_context(self, session_id: str, context_updates: Dict) -> Dict:
        """Update session context"""
        if session_id not in self.active_sessions:
            return {'error': 'Session not found'}
        
        session = self.active_sessions[session_id]
        session['context'].update(context_updates)
        
        return {
            'success': True,
            'session_id': session_id,
            'updated_context': session['context']
        }
    
    def close_session(self, session_id: str) -> Dict:
        """Close a chat session"""
        if session_id not in self.active_sessions:
            return {'error': 'Session not found'}
        
        session = self.active_sessions[session_id]
        session['status'] = 'closed'
        session['closed_at'] = datetime.now()
        
        self.logger.info(f"Closed chat session {session_id}")
        
        return {
            'success': True,
            'session_id': session_id,
            'message': 'Chat session closed successfully'
        }
    
    def get_active_sessions(self) -> Dict:
        """Get all active chat sessions"""
        active_sessions = []
        
        for session_id, session in self.active_sessions.items():
            if session['status'] == 'active':
                active_sessions.append({
                    'session_id': session_id,
                    'project_path': session.get('project_path'),
                    'user_id': session['user_id'],
                    'created_at': session['created_at'].isoformat(),
                    'message_count': len(session['messages'])
                })
        
        return {
            'success': True,
            'active_sessions': active_sessions,
            'total_active': len(active_sessions)
        }
    
    def export_conversation(self, session_id: str) -> Dict:
        """Export conversation as JSON"""
        if session_id not in self.active_sessions:
            return {'error': 'Session not found'}
        
        session = self.active_sessions[session_id]
        
        export_data = {
            'session_info': {
                'session_id': session_id,
                'project_path': session.get('project_path'),
                'user_id': session['user_id'],
                'created_at': session['created_at'].isoformat(),
                'closed_at': session.get('closed_at', {}).isoformat() if session.get('closed_at') else None,
                'status': session['status']
            },
            'context': session['context'],
            'conversation': [
                {
                    'id': msg['id'],
                    'type': msg['type'],
                    'content': msg['content'],
                    'timestamp': msg['timestamp'].isoformat(),
                    'message_type': msg.get('message_type', 'text')
                }
                for msg in session['messages']
            ],
            'exported_at': datetime.now().isoformat()
        }
        
        return {
            'success': True,
            'export_data': export_data,
            'session_id': session_id
        }


# Singleton instance
interactive_chat_agent = InteractiveChatAgent()