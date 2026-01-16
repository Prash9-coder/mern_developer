import os
import json
import re
from typing import Dict

from huggingface_hub import InferenceClient

from config.settings import settings
from config.prompts import prompts
from .content_generator_agent import content_generator
from .enhanced_components_agent import enhanced_components_agent


class CodeGenerator:
    """
    Generates clean, production-ready code for
    React + Vite + Tailwind (Frontend)
    Node + Express + MongoDB (Backend)
    """

    def __init__(self):
        self.client = InferenceClient(
            model=settings.CODE_GEN_MODEL,
            token=settings.HF_TOKEN if settings.HF_TOKEN else None
        )

    # --------------------------------------------------
    # PUBLIC API - File Map
    # --------------------------------------------------

    def get_file_map(self, analysis: dict) -> dict:
        """
        Returns COMPLETE file map with ALL necessary files including advanced integrations
        and enhanced content structure based on comprehensive analysis
        { relative_path : file_type_hint }
        """
        
        project_type = analysis.get("project_type", "web_application")
        features = analysis.get("features", [])
        additional_tech = analysis.get("tech_stack", {}).get("additional", [])
        integrations = analysis.get("integrations", {})
        enhanced_content = analysis.get("enhanced_content", {})
        pages = analysis.get("pages", [])
        component_specs = analysis.get("component_specs", {})
        
        # Base files (ALWAYS created)
        files = {
            # ========== FRONTEND ==========
            "frontend/package.json": "package_json",
            "frontend/vite.config.js": "vite_config",
            "frontend/tailwind.config.js": "tailwind_config",
            "frontend/postcss.config.js": "generic",
            "frontend/index.html": "generic",
            "frontend/.env.example": "env_file",
            
            "frontend/src/main.jsx": "react_main",
            "frontend/src/App.jsx": "react_app",
            "frontend/src/index.css": "css",
            
            # Redux/State Management
            "frontend/src/store/index.js": "redux_store",
            "frontend/src/store/slices/authSlice.js": "redux_slice",
            "frontend/src/hooks/useAuth.js": "custom_hook",
            
            # Layout Components
            "frontend/src/components/Layout/Header.jsx": "react_component",
            "frontend/src/components/Layout/Footer.jsx": "react_component",
            "frontend/src/components/Layout/Sidebar.jsx": "react_component",
            "frontend/src/components/Layout/Layout.jsx": "react_layout",
            
            # UI Components
            "frontend/src/components/UI/Button.jsx": "react_component",
            "frontend/src/components/UI/Modal.jsx": "react_component",
            "frontend/src/components/UI/Loading.jsx": "react_component",
            "frontend/src/components/UI/ErrorBoundary.jsx": "react_error_boundary",
            
            # Common Components
            "frontend/src/components/Common/ProtectedRoute.jsx": "react_component",
            "frontend/src/components/Common/PrivateRoute.jsx": "react_component",
            "frontend/src/components/Common/FormInput.jsx": "react_component",
            
            # Enhanced Pages (dynamically generated from analysis)
            "frontend/src/pages/Home.jsx": "react_page",
            "frontend/src/pages/Login.jsx": "react_page",
            "frontend/src/pages/Register.jsx": "react_page",
            "frontend/src/pages/Profile.jsx": "react_page",
            "frontend/src/pages/NotFound.jsx": "react_page",
            
            # Services & Utils
            "frontend/src/services/api.js": "api_service",
            "frontend/src/services/socket.js": "socket_service",
            "frontend/src/services/authService.js": "auth_service",
            "frontend/src/utils/constants.js": "utils",
            "frontend/src/utils/helpers.js": "utils",
            "frontend/src/utils/validation.js": "validation",
            
            # Types
            "frontend/src/types/index.js": "types",
            
            # ========== BACKEND ==========
            "backend/package.json": "package_json",
            "backend/server.js": "express_server",
            "backend/app.js": "express_app",
            "backend/.env.example": "env_file",
            "backend/.gitignore": "gitignore",
            
            # Core Backend Structure
            "backend/config/database.js": "database_config",
            "backend/config/socket.js": "socket_config",
            "backend/middleware/auth.js": "auth_middleware",
            "backend/middleware/validation.js": "validation_middleware",
            "backend/middleware/errorHandler.js": "error_middleware",
            "backend/middleware/rateLimiter.js": "rate_limit_middleware",
            "backend/utils/logger.js": "logger",
            "backend/utils/response.js": "response_utils",
            "backend/utils/validation.js": "backend_validation",
            
            # Models
            "backend/models/User.js": "mongoose_model",
            "backend/models/BaseModel.js": "base_model",
            
            # Controllers
            "backend/controllers/authController.js": "express_controller",
            "backend/controllers/userController.js": "express_controller",
            
            # Routes
            "backend/routes/index.js": "routes_index",
            "backend/routes/auth.js": "express_route",
            "backend/routes/users.js": "express_route",
            
            # Services
            "backend/services/authService.js": "service_layer",
            "backend/services/emailService.js": "service_layer",
            "backend/services/socketService.js": "service_layer",
            
            # Tests
            "backend/tests/auth.test.js": "test_file",
            "frontend/src/__tests__/App.test.jsx": "test_file",
            
            # Docker
            "Dockerfile": "dockerfile",
            "docker-compose.yml": "docker_compose",
            
            # Documentation
            "README.md": "readme",
            "API_DOCS.md": "api_docs"
        }
        
        # Add enhanced pages based on comprehensive analysis
        if pages:
            for page in pages:
                # Handle both string and dict formats for pages
                if isinstance(page, dict):
                    page_name = page.get('name', 'Page')
                else:
                    page_name = str(page)
                
                if page_name not in ['Home', 'Login', 'Register', 'Profile', 'NotFound']:  # Already included
                    safe_name = re.sub(r'[^a-zA-Z0-9]', '', page_name)
                    files[f"frontend/src/pages/{safe_name}.jsx"] = "react_page"
        
        # Add enhanced components
        try:
            enhanced_components = enhanced_components_agent.generate_enhanced_components(analysis)
            for component_path in enhanced_components.keys():
                if component_path.endswith('.jsx'):
                    files[component_path] = "react_component"
        except Exception as e:
            print(f"⚠️ Enhanced components generation failed: {e}")
        
        # Add authentication pages if needed
        if any('auth' in f.lower() for f in features):
            files.update({
                "frontend/src/pages/Dashboard.jsx": "react_page",
                "frontend/src/pages/Settings.jsx": "react_page",
            })
        
        # E-commerce specific
        if project_type == "ecommerce" or any('product' in f.lower() or 'shop' in f.lower() or 'cart' in f.lower() for f in features):
            files.update({
                "backend/models/Product.js": "mongoose_model",
                "backend/models/Order.js": "mongoose_model",
                "backend/models/OrderItem.js": "mongoose_model",
                "backend/models/Cart.js": "mongoose_model",
                "backend/controllers/productController.js": "express_controller",
                "backend/controllers/orderController.js": "express_controller",
                "backend/controllers/cartController.js": "express_controller",
                "backend/routes/products.js": "express_route",
                "backend/routes/orders.js": "express_route",
                "backend/routes/cart.js": "express_route",
                "backend/services/paymentService.js": "service_layer",
                "backend/services/inventoryService.js": "service_layer",
                
                "frontend/src/pages/Products.jsx": "react_page",
                "frontend/src/pages/ProductDetail.jsx": "react_page",
                "frontend/src/pages/Cart.jsx": "react_page",
                "frontend/src/pages/Checkout.jsx": "react_page",
                "frontend/src/pages/Orders.jsx": "react_page",
                "frontend/src/components/Product/ProductCard.jsx": "react_component",
                "frontend/src/components/Product/ProductGrid.jsx": "react_component",
                "frontend/src/components/Cart/CartItem.jsx": "react_component",
                "frontend/src/components/Checkout/CheckoutForm.jsx": "react_component",
                "frontend/src/store/slices/productSlice.js": "redux_slice",
                "frontend/src/store/slices/cartSlice.js": "redux_slice",
                "frontend/src/services/productService.js": "product_service"
            })
        
        # Chat application specific
        if project_type == "chat_application" or any('chat' in f.lower() or 'message' in f.lower() or 'real-time' in f.lower() for f in features):
            files.update({
                "backend/models/Message.js": "mongoose_model",
                "backend/models/ChatRoom.js": "mongoose_model",
                "backend/models/Conversation.js": "mongoose_model",
                "backend/controllers/messageController.js": "express_controller",
                "backend/controllers/chatController.js": "express_controller",
                "backend/routes/messages.js": "express_route",
                "backend/routes/chats.js": "express_route",
                "backend/socket/handlers/messageHandler.js": "socket_handler",
                "backend/socket/handlers/chatHandler.js": "socket_handler",
                
                "frontend/src/pages/Chat.jsx": "react_page",
                "frontend/src/pages/ChatRoom.jsx": "react_page",
                "frontend/src/components/Chat/ChatWindow.jsx": "react_component",
                "frontend/src/components/Chat/MessageList.jsx": "react_component",
                "frontend/src/components/Chat/MessageInput.jsx": "react_component",
                "frontend/src/components/Chat/UserList.jsx": "react_component",
                "frontend/src/store/slices/chatSlice.js": "redux_slice",
                "frontend/src/hooks/useSocket.js": "socket_hook"
            })
        
        # Blog/CMS specific
        if project_type == "blog" or any('blog' in f.lower() or 'post' in f.lower() or 'cms' in f.lower() for f in features):
            files.update({
                "backend/models/Post.js": "mongoose_model",
                "backend/models/Category.js": "mongoose_model",
                "backend/models/Tag.js": "mongoose_model",
                "backend/models/Comment.js": "mongoose_model",
                "backend/controllers/postController.js": "express_controller",
                "backend/controllers/commentController.js": "express_controller",
                "backend/routes/posts.js": "express_route",
                "backend/routes/comments.js": "express_route",
                "backend/services/uploadService.js": "service_layer",
                
                "frontend/src/pages/Blog.jsx": "react_page",
                "frontend/src/pages/Post.jsx": "react_page",
                "frontend/src/pages/CreatePost.jsx": "react_page",
                "frontend/src/components/Blog/PostCard.jsx": "react_component",
                "frontend/src/components/Blog/PostList.jsx": "react_component",
                "frontend/src/components/Blog/CommentSection.jsx": "react_component",
                "frontend/src/components/Blog/Editor.jsx": "react_component",
                "frontend/src/store/slices/postSlice.js": "redux_slice"
            })
        
        # Video streaming specific
        if project_type == "video_streaming" or any('video' in f.lower() or 'stream' in f.lower() for f in features):
            files.update({
                "backend/models/Video.js": "mongoose_model",
                "backend/models/Playlist.js": "mongoose_model",
                "backend/controllers/videoController.js": "express_controller",
                "backend/routes/videos.js": "express_route",
                "backend/services/videoService.js": "service_layer",
                
                "frontend/src/pages/Watch.jsx": "react_page",
                "frontend/src/pages/UploadVideo.jsx": "react_page",
                "frontend/src/components/Video/VideoPlayer.jsx": "react_component",
                "frontend/src/components/Video/VideoGrid.jsx": "react_component",
                "frontend/src/components/Video/VideoCard.jsx": "react_component",
                "frontend/src/store/slices/videoSlice.js": "redux_slice"
            })
        
        # Social media specific
        if project_type == "social_media" or any('social' in f.lower() or 'feed' in f.lower() or 'follow' in f.lower() for f in features):
            files.update({
                "backend/models/Post.js": "mongoose_model",
                "backend/models/Follow.js": "mongoose_model",
                "backend/models/Like.js": "mongoose_model",
                "backend/models/Notification.js": "mongoose_model",
                "backend/controllers/postController.js": "express_controller",
                "backend/controllers/followController.js": "express_controller",
                "backend/routes/posts.js": "express_route",
                "backend/routes/follows.js": "express_route",
                
                "frontend/src/pages/Feed.jsx": "react_page",
                "frontend/src/pages/Profile.jsx": "react_page",
                "frontend/src/components/Social/PostCard.jsx": "react_component",
                "frontend/src/components/Social/Feed.jsx": "react_component",
                "frontend/src/components/Social/UserCard.jsx": "react_component",
                "frontend/src/store/slices/socialSlice.js": "redux_slice"
            })
        
        # Payment integration
        if 'payment' in integrations or any('stripe' in f.lower() or 'payment' in f.lower() for f in features):
            files.update({
                "backend/services/paymentService.js": "payment_service",
                "backend/controllers/paymentController.js": "express_controller",
                "backend/routes/payments.js": "express_route",
                "frontend/src/pages/Payment.jsx": "react_page",
                "frontend/src/components/Payment/PaymentForm.jsx": "react_component"
            })
        
        # File upload integration
        if 'file_upload' in integrations or any('upload' in f.lower() or 'file' in f.lower() for f in features):
            files.update({
                "backend/services/uploadService.js": "upload_service",
                "backend/controllers/uploadController.js": "express_controller",
                "backend/routes/uploads.js": "express_route",
                "frontend/src/components/Upload/FileUpload.jsx": "react_component"
            })
        
        # Email integration
        if 'email' in integrations or any('email' in f.lower() or 'notification' in f.lower() for f in features):
            files.update({
                "backend/services/emailService.js": "email_service",
                "backend/templates/email/*.html": "email_template"
            })
        
        # Real-time features
        if 'real_time_features' in analysis or any('real-time' in f.lower() or 'websocket' in f.lower() or 'socket' in f.lower() for f in features):
            files.update({
                "backend/socket/index.js": "socket_server",
                "frontend/src/hooks/useSocket.js": "socket_hook",
                "frontend/src/store/slices/socketSlice.js": "redux_slice"
            })
        
        print(f"📋 File map generated: {len(files)} files")
        return files

    # --------------------------------------------------
    # PUBLIC API - Generate File
    # --------------------------------------------------

    def generate_file(self, file_path: str, context: Dict) -> str:
        """
        Main method to generate code for a file with enhanced dependency awareness
        """
        print(f"📝 Generating {file_path}...")

        file_type = self._detect_file_type(file_path)
        
        # Check if this is a main entry point that might need simplified versions
        if self._should_generate_simplified_version(file_path, context):
            print(f"   🎯 Generating simplified version (dependencies might not be installed)")
            return self._generate_simplified_file(file_path, file_type, context)

        # 1️⃣ Try AI generation first
        try:
            code = self._ai_generate(file_path, file_type, context)
            if code and len(code.strip()) > 40:
                return code
        except Exception as e:
            print(f"⚠️ AI generation failed: {e}")

        # 2️⃣ Fallback to templates
        return self._template_generate(file_path, file_type, context)
    
    def _should_generate_simplified_version(self, file_path: str, context: Dict) -> bool:
        """
        Determine if we should generate a simplified version without advanced dependencies
        """
        # Check if this is a critical entry point
        critical_files = ['src/main.jsx', 'src/App.jsx']
        
        if any(critical in file_path for critical in critical_files):
            # Check if the project has complex dependencies that might not be installed
            project_type = context.get('project_type', '')
            features = context.get('features', [])
            
            # If it's a complex project with many features, generate simplified version
            complex_indicators = ['redux', 'complex', 'advanced', 'real-time', 'chat', 'ecommerce']
            has_complex_features = any(
                any(indicator in str(feature).lower() for indicator in complex_indicators)
                for feature in features
            )
            
            return has_complex_features
        
        return False
    
    def _generate_simplified_file(self, file_path: str, file_type: str, context: Dict) -> str:
        """
        Generate a simplified version without advanced dependencies
        """
        if 'main.jsx' in file_path:
            return self._gen_react_main_simple(context)
        elif 'App.jsx' in file_path:
            return self._gen_react_app_simple(context)
        else:
            # For other files, try to generate simpler versions
            return self._template_generate(file_path, file_type, context)
    
    def _gen_react_main_simple(self, context):
        """
        Generate simplified main.jsx without Redux
        """
        return """import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
"""
    
    def _gen_react_app_simple(self, context):
        """
        Generate simplified App.jsx without Redux
        """
        pages = ["Home"]
        for f in context.get("features", []):
            if "auth" in f.lower():
                pages += ["Login"]
                break

        imports = "\n".join(f"import {p} from './pages/{p}';" for p in pages)
        routes = "\n".join(
            f"          <Route path='/{p.lower()}' element={{<{p} />}} />"
            if p != "Home"
            else "          <Route path='/' element={<Home />} />"
            for p in pages
        )

        return f"""import {{ BrowserRouter, Routes, Route }} from 'react-router-dom';
{imports}

function App() {{
  return (
    <BrowserRouter>
      <Routes>
{routes}
      </Routes>
    </BrowserRouter>
  );
}}

export default App;
"""

    # --------------------------------------------------
    # FILE TYPE DETECTION
    # --------------------------------------------------

    def _detect_file_type(self, file_path: str) -> str:
        """Detect file type from path"""
        path_lower = file_path.lower()
        
        # Redux and State Management
        if "store/slices" in path_lower and path_lower.endswith(".js"):
            return "redux_slice"
        if path_lower.endswith("store/index.js"):
            return "redux_store"
        if path_lower.endswith("hooks/useauth.js"):
            return "custom_hook"
        if path_lower.endswith("hooks/usesocket.js"):
            return "socket_hook"
        
        # Layout and UI Components
        if "/layout/" in path_lower:
            if path_lower.endswith("layout.jsx"):
                return "react_layout"
            return "react_component"
        if "/ui/" in path_lower:
            return "react_component"
        if path_lower.endswith("errorboundary.jsx"):
            return "react_error_boundary"
        
        # Authentication and Protection
        if "protectedroute" in path_lower or "privateroute" in path_lower:
            return "react_component"
        
        # Services
        if path_lower.endswith("api.js"):
            return "api_service"
        if "socket.js" in path_lower:
            return "socket_service"
        if "authservice" in path_lower:
            return "auth_service"
        if "productservice" in path_lower:
            return "product_service"
        if "paymentservice" in path_lower:
            return "payment_service"
        if "uploadservice" in path_lower:
            return "upload_service"
        if "emailservice" in path_lower:
            return "email_service"
        if "videoservice" in path_lower:
            return "service_layer"
        
        # Controllers
        if "/controllers/" in path_lower:
            if "authcontroller" in path_lower:
                return "express_controller"
            if "paymentcontroller" in path_lower:
                return "express_controller"
            if "uploadcontroller" in path_lower:
                return "express_controller"
            return "express_controller"
        
        # Socket handlers
        if "/handlers/" in path_lower:
            return "socket_handler"
        
        # Socket server
        if path_lower.endswith("socket/index.js"):
            return "socket_server"
        if "socketconfig" in path_lower:
            return "socket_config"
        
        # Middleware
        if "/middleware/" in path_lower:
            if "auth.js" in path_lower:
                return "auth_middleware"
            if "validation" in path_lower:
                return "validation_middleware"
            if "errorhandler" in path_lower:
                return "error_middleware"
            if "ratelimiter" in path_lower:
                return "rate_limit_middleware"
            return "generic"
        
        # Models
        if "/models/" in path_lower:
            if path_lower.endswith("basemodel.js"):
                return "base_model"
            return "mongoose_model"
        
        # Routes
        if "/routes/" in path_lower:
            if path_lower.endswith("index.js"):
                return "routes_index"
            return "express_route"
        
        # Config files
        if path_lower.endswith("database.js"):
            return "database_config"
        if path_lower.endswith("server.js"):
            return "express_server"
        if path_lower.endswith("app.js"):
            return "express_app"
        
        # Utils
        if path_lower.endswith("utils/constants.js"):
            return "utils"
        if path_lower.endswith("utils/helpers.js"):
            return "utils"
        if path_lower.endswith("utils/validation.js"):
            return "validation"
        if path_lower.endswith("backend/utils/validation.js"):
            return "backend_validation"
        if path_lower.endswith("utils/logger.js"):
            return "logger"
        if path_lower.endswith("utils/response.js"):
            return "response_utils"
        
        # Types
        if path_lower.endswith("types/index.js"):
            return "types"
        
        # Test files
        if "/tests/" in path_lower or "/__tests__/" in path_lower:
            return "test_file"
        
        # Docker files
        if path_lower.endswith("dockerfile") and not "dockerfile." in path_lower:
            return "dockerfile"
        if path_lower.endswith("docker-compose.yml"):
            return "docker_compose"
        
        # Documentation
        if path_lower.endswith("readme.md"):
            return "readme"
        if path_lower.endswith("api_docs.md"):
            return "api_docs"
        if path_lower.endswith(".gitignore"):
            return "gitignore"
        
        # Email templates
        if "/templates/email/" in path_lower:
            return "email_template"
        
        # Basic file types
        if file_path.endswith("App.jsx"):
            return "react_app"
        if file_path.endswith("main.jsx"):
            return "react_main"
        if "/pages/" in file_path and file_path.endswith(".jsx"):
            return "react_page"
        if "/components/" in file_path and file_path.endswith(".jsx"):
            return "react_component"
        if file_path.endswith("server.js"):
            return "express_server"
        if file_path.endswith("package.json"):
            return "package_json"
        if file_path.endswith("vite.config.js"):
            return "vite_config"
        if file_path.endswith("tailwind.config.js"):
            return "tailwind_config"
        if file_path.endswith(".env.example"):
            return "env_file"
        if file_path.endswith(".css"):
            return "css"

        return "generic"

    # --------------------------------------------------
    # AI GENERATION
    # --------------------------------------------------

    def _ai_generate(self, file_path: str, file_type: str, context: Dict) -> str:
        """Generate code using AI"""
        prompt = prompts.CODE_GENERATOR_PROMPT.format(
            task=f"Generate {file_type}",
            file_path=file_path,
            context=json.dumps(context, indent=2)
        )

        result = self.client.text_generation(
            prompt,
            max_new_tokens=2048,
            temperature=0.2,
            do_sample=True,
            return_full_text=False
        )

        return self._clean_code(self._extract_text(result))

    # --------------------------------------------------
    # CLEANERS
    # --------------------------------------------------

    def _extract_text(self, result) -> str:
        """Extract text from various result formats"""
        if isinstance(result, str):
            return result
        if isinstance(result, list) and result:
            return result[0].get("generated_text", "")
        if isinstance(result, dict):
            return result.get("generated_text", "")
        return ""

    def _clean_code(self, text: str) -> str:
        """Clean AI response to extract pure code"""
        if "```" in text:
            blocks = re.split(r"```[\w]*", text)
            for b in blocks:
                if len(b.strip()) > 50:
                    return b.strip()
        return text.strip()

    # --------------------------------------------------
    # TEMPLATE FALLBACKS
    # --------------------------------------------------

    def _template_generate(self, file_path: str, file_type: str, context: Dict) -> str:
        """Generate code using enhanced templates"""
        generators = {
            # Redux and State Management
            "redux_store": self._gen_redux_store,
            "redux_slice": self._gen_redux_slice,
            "custom_hook": self._gen_custom_hook,
            "socket_hook": self._gen_socket_hook,
            
            # React Components
            "react_component": self._gen_react_component,
            "react_page": self._gen_react_page,
            "react_app": self._gen_react_app,
            "react_main": self._gen_react_main,
            "react_layout": self._gen_react_layout,
            "react_error_boundary": self._gen_react_error_boundary,
            
            # Backend
            "express_server": self._gen_express_server,
            "express_app": self._gen_express_app,
            "express_controller": self._gen_express_controller,
            "express_route": self._gen_express_route,
            "mongoose_model": self._gen_mongoose_model,
            "base_model": self._gen_base_model,
            "auth_middleware": self._gen_auth_middleware,
            "validation_middleware": self._gen_validation_middleware,
            "error_middleware": self._gen_error_middleware,
            "rate_limit_middleware": self._gen_rate_limit_middleware,
            "database_config": self._gen_database_config,
            "socket_config": self._gen_socket_config,
            "socket_server": self._gen_socket_server,
            "socket_handler": self._gen_socket_handler,
            
            # Services
            "service_layer": self._gen_service_layer,
            "api_service": self._gen_api_service,
            "socket_service": self._gen_socket_service,
            "auth_service": self._gen_auth_service,
            "payment_service": self._gen_payment_service,
            "upload_service": self._gen_upload_service,
            "email_service": self._gen_email_service,
            
            # Utils
            "utils": self._gen_utils,
            "validation": self._gen_validation,
            "backend_validation": self._gen_backend_validation,
            "logger": self._gen_logger,
            "response_utils": self._gen_response_utils,
            "types": self._gen_types,
            
            # Tests
            "test_file": self._gen_test_file,
            
            # Config files
            "package_json": self._gen_package_json,
            "vite_config": self._gen_vite_config,
            "tailwind_config": self._gen_tailwind_config,
            "env_file": self._gen_env_file,
            "css": self._gen_css,
            
            # Docker and DevOps
            "dockerfile": self._gen_dockerfile,
            "docker_compose": self._gen_docker_compose,
            
            # Documentation
            "readme": self._gen_readme,
            "api_docs": self._gen_api_docs,
            "gitignore": self._gen_gitignore,
            
            # Email
            "email_template": self._gen_email_template,
            
            # Routes index
            "routes_index": self._gen_routes_index,
            
            # Generic
            "generic": self._gen_generic,
        }

        generator = generators.get(file_type, self._gen_generic)
        return generator(file_path, context)

    # --------------------------------------------------
    # REDUX AND STATE MANAGEMENT TEMPLATES
    # --------------------------------------------------

    def _gen_redux_store(self, file_path, _):
        return """import { configureStore } from '@reduxjs/toolkit';
import authReducer from './slices/authSlice';

const store = configureStore({
  reducer: {
    auth: authReducer,
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware({
      serializableCheck: {
        ignoredActions: ['persist/PERSIST'],
      },
    }),
});

export default store;
"""

    def _gen_redux_slice(self, file_path, context):
        slice_name = os.path.basename(file_path).replace('Slice.js', '').lower()
        return f"""import {{ createSlice, createAsyncThunk }} from '@reduxjs/toolkit';
import {{ {slice_name}Service }} from '../../services/{slice_name}Service';

// Async thunks
export const fetch{slice_name.capitalize()}Data = createAsyncThunk(
  '{slice_name}/fetchData',
  async (params, {{ rejectWithValue }}) => {{
    try {{
      const response = await {slice_name}Service.getData(params);
      return response.data;
    }} catch (error) {{
      return rejectWithValue(error.response.data);
    }}
  }}
);

const initialState = {{
  data: [],
  loading: false,
  error: null,
  filters: {{}},
  pagination: {{
    page: 1,
    limit: 10,
    total: 0
  }}
}};

const {slice_name}Slice = createSlice({{
  name: '{slice_name}',
  initialState,
  reducers: {{
    setFilters: (state, action) => {{
      state.filters = {{ ...state.filters, ...action.payload }};
    }},
    clearError: (state) => {{
      state.error = null;
    }},
    resetState: (state) => {{
      Object.assign(state, initialState);
    }}
  }},
  extraReducers: (builder) => {{
    builder
      .addCase(fetch{slice_name.capitalize()}Data.pending, (state) => {{
        state.loading = true;
        state.error = null;
      }})
      .addCase(fetch{slice_name.capitalize()}Data.fulfilled, (state, action) => {{
        state.loading = false;
        state.data = action.payload.data || action.payload;
        state.pagination = action.payload.pagination || state.pagination;
      }})
      .addCase(fetch{slice_name.capitalize()}Data.rejected, (state, action) => {{
        state.loading = false;
        state.error = action.payload?.message || 'An error occurred';
      }});
  }}
}});

export const {{ setFilters, clearError, resetState }} = {slice_name}Slice.actions;
export default {slice_name}Slice.reducer;
"""

    def _gen_custom_hook(self, file_path, _):
        if "useauth" in file_path.lower():
            return """import { useSelector, useDispatch } from 'react-redux';
import { useNavigate } from 'react-router-dom';
import { useEffect, useState } from 'react';
import { login, logout, register } from '../store/slices/authSlice';

export const useAuth = () => {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const { user, loading, error, isAuthenticated } = useSelector(state => state.auth);
  const [isInitialized, setIsInitialized] = useState(false);

  useEffect(() => {
    // Check for stored token on mount
    const token = localStorage.getItem('token');
    const userData = localStorage.getItem('user');
    
    if (token && userData) {
      // Verify token validity
      dispatch({ type: 'auth/verifyToken', payload: { token, user: JSON.parse(userData) } });
    }
    
    setIsInitialized(true);
  }, [dispatch]);

  const loginUser = async (credentials) => {
    try {
      const result = await dispatch(login(credentials));
      if (login.fulfilled.match(result)) {
        navigate('/dashboard');
        return { success: true };
      }
      return { success: false, error: result.payload?.message };
    } catch (error) {
      return { success: false, error: error.message };
    }
  };

  const registerUser = async (userData) => {
    try {
      const result = await dispatch(register(userData));
      if (register.fulfilled.match(result)) {
        navigate('/dashboard');
        return { success: true };
      }
      return { success: false, error: result.payload?.message };
    } catch (error) {
      return { success: false, error: error.message };
    }
  };

  const logoutUser = () => {
    dispatch(logout());
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    navigate('/login');
  };

  return {
    user,
    loading,
    error,
    isAuthenticated,
    isInitialized,
    loginUser,
    registerUser,
    logoutUser
  };
};
"""
        return """import { useState, useEffect } from 'react';

export const useCustomHook = () => {
  const [state, setState] = useState({});
  
  useEffect(() => {
    // Custom logic here
  }, []);
  
  return { state, setState };
};
"""

    def _gen_socket_hook(self, file_path, _):
        return """import { useEffect, useState, useCallback } from 'react';
import { useSelector, useDispatch } from 'react-redux';
import { socket } from '../services/socket';

export const useSocket = () => {
  const [isConnected, setIsConnected] = useState(false);
  const [onlineUsers, setOnlineUsers] = useState([]);
  const { user } = useSelector(state => state.auth);
  const dispatch = useDispatch();

  useEffect(() => {
    if (!user) return;

    const handleConnect = () => {
      setIsConnected(true);
      socket.emit('user_online', user._id);
    };

    const handleDisconnect = () => {
      setIsConnected(false);
    };

    const handleOnlineUsers = (users) => {
      setOnlineUsers(users);
    };

    socket.on('connect', handleConnect);
    socket.on('disconnect', handleDisconnect);
    socket.on('online_users', handleOnlineUsers);

    // Cleanup on unmount
    return () => {
      socket.off('connect', handleConnect);
      socket.off('disconnect', handleDisconnect);
      socket.off('online_users', handleOnlineUsers);
      if (user) {
        socket.emit('user_offline', user._id);
      }
    };
  }, [user]);

  const emitEvent = useCallback((event, data) => {
    if (isConnected) {
      socket.emit(event, data);
    }
  }, [isConnected]);

  const onEvent = useCallback((event, callback) => {
    socket.on(event, callback);
    return () => socket.off(event, callback);
  }, []);

  return {
    socket,
    isConnected,
    onlineUsers,
    emitEvent,
    onEvent
  };
};
"""

    # --------------------------------------------------
    # ENHANCED REACT COMPONENT TEMPLATES
    # --------------------------------------------------

    def _gen_react_component(self, file_path, context):
        name = os.path.basename(file_path).replace(".jsx", "")
        
        # Different component types
        if "/ui/" in file_path:
            return self._gen_ui_component(name)
        elif "/layout/" in file_path:
            return self._gen_layout_component(name)
        elif "forminput" in file_path.lower():
            return self._gen_form_input_component(name)
        else:
            return self._gen_basic_component(name)
    
    def _gen_ui_component(self, name):
        if "button" in name.lower():
            return f"""import React from 'react';
import PropTypes from 'prop-types';
import classNames from 'classnames';

const Button = ({{ 
  children, 
  variant = 'primary', 
  size = 'md', 
  disabled = false, 
  loading = false,
  onClick, 
  className,
  type = 'button',
  ...props 
}}) => {{
  const baseClasses = 'inline-flex items-center justify-center font-medium rounded-lg transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2';
  
  const variantClasses = {{
    primary: 'bg-blue-600 hover:bg-blue-700 text-white focus:ring-blue-500',
    secondary: 'bg-gray-600 hover:bg-gray-700 text-white focus:ring-gray-500',
    success: 'bg-green-600 hover:bg-green-700 text-white focus:ring-green-500',
    danger: 'bg-red-600 hover:bg-red-700 text-white focus:ring-red-500',
    outline: 'border border-gray-300 bg-white hover:bg-gray-50 text-gray-700 focus:ring-blue-500'
  }};
  
  const sizeClasses = {{
    sm: 'px-3 py-1.5 text-sm',
    md: 'px-4 py-2 text-sm',
    lg: 'px-6 py-3 text-base'
  }};
  
  const classes = classNames(
    baseClasses,
    variantClasses[variant],
    sizeClasses[size],
    {{
      'opacity-50 cursor-not-allowed': disabled || loading,
      'cursor-pointer': !disabled && !loading
    }},
    className
  );
  
  return (
    <button
      type={{type}}
      className={{classes}}
      disabled={{disabled || loading}}
      onClick={{onClick}}
      {{...props}}
    >
      {{loading && (
        <svg className="animate-spin -ml-1 mr-2 h-4 w-4" fill="none" viewBox="0 0 24 24">
          <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
          <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
      )}}
      {{children}}
    </button>
  );
}};

Button.propTypes = {{
  children: PropTypes.node.isRequired,
  variant: PropTypes.oneOf(['primary', 'secondary', 'success', 'danger', 'outline']),
  size: PropTypes.oneOf(['sm', 'md', 'lg']),
  disabled: PropTypes.bool,
  loading: PropTypes.bool,
  onClick: PropTypes.func,
  className: PropTypes.string,
  type: PropTypes.oneOf(['button', 'submit', 'reset'])
}};

export default Button;
"""
        
        elif "modal" in name.lower():
            return f"""import React, {{ useEffect }} from 'react';
import PropTypes from 'prop-types';
import classNames from 'classnames';

const Modal = ({{ 
  isOpen, 
  onClose, 
  title, 
  children, 
  size = 'md',
  showCloseButton = true,
  closeOnBackdrop = true,
  className
}}) => {{
  useEffect(() => {{
    if (isOpen) {{
      document.body.style.overflow = 'hidden';
    }} else {{
      document.body.style.overflow = 'unset';
    }}
    
    return () => {{
      document.body.style.overflow = 'unset';
    }};
  }}, [isOpen]);
  
  useEffect(() => {{
    const handleEscape = (e) => {{
      if (e.key === 'Escape' && isOpen) {{
        onClose();
      }}
    }};
    
    if (isOpen) {{
      document.addEventListener('keydown', handleEscape);
    }}
    
    return () => {{
      document.removeEventListener('keydown', handleEscape);
    }};
  }}, [isOpen, onClose]);
  
  if (!isOpen) return null;
  
  const sizeClasses = {{
    sm: 'max-w-md',
    md: 'max-w-lg',
    lg: 'max-w-2xl',
    xl: 'max-w-4xl',
    full: 'max-w-full mx-4'
  }};
  
  return (
    <div className="fixed inset-0 z-50 overflow-y-auto">
      <div className="flex min-h-screen items-center justify-center p-4">
        <div 
          className="fixed inset-0 bg-black bg-opacity-50 transition-opacity"
          onClick={{closeOnBackdrop ? onClose : undefined}}
        />
        
        <div className={{classNames(
          'relative bg-white rounded-lg shadow-xl transform transition-all w-full',
          sizeClasses[size],
          className
        )}}>
          {{showCloseButton && (
            <button
              onClick={{onClose}}
              className="absolute top-4 right-4 text-gray-400 hover:text-gray-600 z-10"
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={{2}} d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          )}}
          
          {{title && (
            <div className="px-6 py-4 border-b border-gray-200">
              <h3 className="text-lg font-semibold text-gray-900">{{title}}</h3>
            </div>
          )}}
          
          <div className="px-6 py-4">
            {{children}}
          </div>
        </div>
      </div>
    </div>
  );
}};

Modal.propTypes = {{
  isOpen: PropTypes.bool.isRequired,
  onClose: PropTypes.func.isRequired,
  title: PropTypes.string,
  children: PropTypes.node,
  size: PropTypes.oneOf(['sm', 'md', 'lg', 'xl', 'full']),
  showCloseButton: PropTypes.bool,
  closeOnBackdrop: PropTypes.bool,
  className: PropTypes.string
}};

export default Modal;
"""
        
        elif "loading" in name.lower():
            return f"""import React from 'react';
import PropTypes from 'prop-types';
import classNames from 'classnames';

const Loading = ({{ size = 'md', color = 'primary', text, className }}) => {{
  const sizeClasses = {{
    sm: 'w-4 h-4',
    md: 'w-8 h-8',
    lg: 'w-12 h-12'
  }};
  
  const colorClasses = {{
    primary: 'text-blue-600',
    secondary: 'text-gray-600',
    white: 'text-white'
  }};
  
  return (
    <div className={{classNames('flex flex-col items-center justify-center', className)}}>
      <svg 
        className={{classNames('animate-spin', sizeClasses[size], colorClasses[color])}}
        fill="none" 
        viewBox="0 0 24 24"
      >
        <circle 
          className="opacity-25" 
          cx="12" 
          cy="12" 
          r="10" 
          stroke="currentColor" 
          strokeWidth="4"
        />
        <path 
          className="opacity-75" 
          fill="currentColor" 
          d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
        />
      </svg>
      {{text && (
        <p className={{classNames('mt-2 text-sm', colorClasses[color])}}>{{text}}</p>
      )}}
    </div>
  );
}};

Loading.propTypes = {{
  size: PropTypes.oneOf(['sm', 'md', 'lg']),
  color: PropTypes.oneOf(['primary', 'secondary', 'white']),
  text: PropTypes.string,
  className: PropTypes.string
}};

export default Loading;
"""
        
        return f"""import React from 'react';
import PropTypes from 'prop-types';

const {name} = ({{ children, className, ...props }}) => {{
  return (
    <div className={{className}} {{...props}}>
      {{children}}
    </div>
  );
}};

{name}.propTypes = {{
  children: PropTypes.node,
  className: PropTypes.string
}};

export default {name};
"""
    
    def _gen_layout_component(self, name):
        if "layout" in name.lower():
            return f"""import React from 'react';
import PropTypes from 'prop-types';
import Header from './Header';
import Footer from './Footer';
import Sidebar from './Sidebar';

const Layout = ({{ children, showSidebar = true, className }}) => {{
  return (
    <div className="min-h-screen bg-gray-50">
      <Header />
      <div className="flex">
        {{showSidebar && <Sidebar />}}
        <main className={{`flex-1 p-6${{className ? ' ' + className : ''}}`}}>
          {{children}}
        </main>
      </div>
      <Footer />
    </div>
  );
}};

Layout.propTypes = {{
  children: PropTypes.node.isRequired,
  showSidebar: PropTypes.bool,
  className: PropTypes.string
}};

export default Layout;
"""
        
        elif "header" in name.lower():
            return f"""import React, {{ useState }} from 'react';
import {{ Link, useNavigate }} from 'react-router-dom';
import {{ useAuth }} from '../../hooks/useAuth';

const Header = () => {{
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const {{ user, logoutUser }} = useAuth();
  const navigate = useNavigate();
  
  const handleLogout = () => {{
    logoutUser();
    navigate('/');
  }};
  
  return (
    <header className="bg-white shadow-sm border-b">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          <div className="flex items-center">
            <Link to="/" className="text-xl font-bold text-blue-600">
              MERN App
            </Link>
          </div>
          
          <nav className="hidden md:flex space-x-8">
            <Link to="/" className="text-gray-700 hover:text-blue-600">Home</Link>
            <Link to="/dashboard" className="text-gray-700 hover:text-blue-600">Dashboard</Link>
            {{user && <Link to="/profile" className="text-gray-700 hover:text-blue-600">Profile</Link>}}
          </nav>
          
          <div className="flex items-center space-x-4">
            {{user ? (
              <div className="flex items-center space-x-4">
                <span className="text-sm text-gray-700">Welcome, {{user.name}}</span>
                <button 
                  onClick={{handleLogout}}
                  className="text-sm text-red-600 hover:text-red-800"
                >
                  Logout
                </button>
              </div>
            ) : (
              <div className="space-x-4">
                <Link to="/login" className="text-blue-600 hover:text-blue-800">Login</Link>
                <Link to="/register" className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700">
                  Register
                </Link>
              </div>
            )}}
            
            <button 
              className="md:hidden"
              onClick={{() => setIsMenuOpen(!isMenuOpen)}}
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={{2}} d="M4 6h16M4 12h16M4 18h16" />
              </svg>
            </button>
          </div>
        </div>
        
        {{isMenuOpen && (
          <div className="md:hidden py-4 border-t">
            <div className="flex flex-col space-y-2">
              <Link to="/" className="text-gray-700 hover:text-blue-600">Home</Link>
              <Link to="/dashboard" className="text-gray-700 hover:text-blue-600">Dashboard</Link>
              {{user && <Link to="/profile" className="text-gray-700 hover:text-blue-600">Profile</Link>}}
            </div>
          </div>
        )}}
      </div>
    </header>
  );
}};

export default Header;
"""
        
        elif "sidebar" in name.lower():
            return f"""import React from 'react';
import {{ Link, useLocation }} from 'react-router-dom';
import classNames from 'classnames';

const Sidebar = () => {{
  const location = useLocation();
  
  const menuItems = [
    {{ name: 'Dashboard', path: '/dashboard', icon: 'M3 7v10a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2H5a2 2 0 00-2-2z' }},
    {{ name: 'Profile', path: '/profile', icon: 'M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z' }},
    {{ name: 'Settings', path: '/settings', icon: 'M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z' }},
  ];
  
  return (
    <div className="w-64 bg-white shadow-sm min-h-screen">
      <div className="p-6">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Navigation</h2>
        <nav>
          <ul className="space-y-2">
            {{menuItems.map((item) => (
              <li key={{item.path}}>
                <Link
                  to={{item.path}}
                  className={{classNames(
                    'flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors',
                    location.pathname === item.path
                      ? 'bg-blue-50 text-blue-700 border-r-2 border-blue-700'
                      : 'text-gray-600 hover:text-gray-900 hover:bg-gray-50'
                  )}}
                >
                  <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={{2}} d={{item.icon}} />
                  </svg>
                  {{item.name}}
                </Link>
              </li>
            ))}}
          </ul>
        </nav>
      </div>
    </div>
  );
}};

export default Sidebar;
"""
        
        elif "footer" in name.lower():
            return f"""import React from 'react';
import {{ Link }} from 'react-router-dom';

const Footer = () => {{
  const currentYear = new Date().getFullYear();
  
  return (
    <footer className="bg-gray-800 text-white mt-auto">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          <div className="col-span-1 md:col-span-2">
            <h3 className="text-lg font-semibold mb-4">MERN App</h3>
            <p className="text-gray-300 text-sm">
              A modern full-stack application built with React, Node.js, Express, and MongoDB.
            </p>
          </div>
          
          <div>
            <h4 className="text-sm font-semibold mb-4">Quick Links</h4>
            <ul className="space-y-2 text-sm">
              <li><Link to="/" className="text-gray-300 hover:text-white">Home</Link></li>
              <li><Link to="/dashboard" className="text-gray-300 hover:text-white">Dashboard</Link></li>
              <li><Link to="/about" className="text-gray-300 hover:text-white">About</Link></li>
            </ul>
          </div>
          
          <div>
            <h4 className="text-sm font-semibold mb-4">Support</h4>
            <ul className="space-y-2 text-sm">
              <li><Link to="/help" className="text-gray-300 hover:text-white">Help Center</Link></li>
              <li><Link to="/contact" className="text-gray-300 hover:text-white">Contact</Link></li>
              <li><Link to="/privacy" className="text-gray-300 hover:text-white">Privacy Policy</Link></li>
            </ul>
          </div>
        </div>
        
        <div className="border-t border-gray-700 mt-8 pt-8 text-center text-sm text-gray-300">
          <p>&copy; {{currentYear}} MERN App. All rights reserved.</p>
        </div>
      </div>
    </footer>
  );
}};

export default Footer;
"""
        
        return f"""import React from 'react';

const {name} = () => {{
  return (
    <div className="p-4">
      <h2 className="text-xl font-semibold">{name}</h2>
    </div>
  );
}};

export default {name};
"""
    
    def _gen_form_input_component(self, name):
        return f"""import React, {{ forwardRef }} from 'react';
import PropTypes from 'prop-types';
import classNames from 'classnames';

const FormInput = forwardRef(({{
  label,
  error,
  helperText,
  type = 'text',
  placeholder,
  required = false,
  disabled = false,
  className,
  icon,
  ...props
}}, ref) => {{
  const inputClasses = classNames(
    'block w-full px-3 py-2 border rounded-md shadow-sm placeholder-gray-400',
    'focus:outline-none focus:ring-1 focus:ring-blue-500 focus:border-blue-500',
    {{
      'border-gray-300': !error,
      'border-red-300': error,
      'bg-gray-50': disabled,
      'pr-10': icon
    }},
    className
  );
  
  return (
    <div className="w-full">
      {{label && (
        <label className="block text-sm font-medium text-gray-700 mb-1">
          {{label}}
          {{required && <span className="text-red-500 ml-1">*</span>}}
        </label>
      )}}
      
      <div className="relative">
        {{icon && (
          <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
            {{icon}}
          </div>
        )}}
        
        <input
          ref={{ref}}
          type={{type}}
          placeholder={{placeholder}}
          required={{required}}
          disabled={{disabled}}
          className={{inputClasses}}
          {{...props}}
        />
      </div>
      
      {{error && (
        <p className="mt-1 text-sm text-red-600">{{error}}</p>
      )}}
      
      {{helperText && !error && (
        <p className="mt-1 text-sm text-gray-500">{{helperText}}</p>
      )}}
    </div>
  );
}});

FormInput.displayName = 'FormInput';

FormInput.propTypes = {{
  label: PropTypes.string,
  error: PropTypes.string,
  helperText: PropTypes.string,
  type: PropTypes.string,
  placeholder: PropTypes.string,
  required: PropTypes.bool,
  disabled: PropTypes.bool,
  className: PropTypes.string,
  icon: PropTypes.node
}};

export default FormInput;
"""
    
    def _gen_basic_component(self, name):
        return f"""import React from 'react';
import PropTypes from 'prop-types';

const {name} = ({{ children, className, ...props }}) => {{
  const classNameStr = className ? ' ' + className : '';
  return (
    <div className={{`p-4${{classNameStr}}`}} {{...props}}>
      <h2 className="text-xl font-semibold mb-2">{name}</h2>
      {{children}}
    </div>
  );
}};

{name}.propTypes = {{
  children: PropTypes.node,
  className: PropTypes.string
}};

export default {name};
"""
    
    def _gen_react_error_boundary(self, file_path, _):
        return """import React, { Component } from 'react';
import PropTypes from 'prop-types';

class ErrorBoundary extends Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false, error: null, errorInfo: null };
  }

  static getDerivedStateFromError(error) {
    return { hasError: true };
  }

  componentDidCatch(error, errorInfo) {
    this.setState({
      error: error,
      errorInfo: errorInfo
    });
    
    // Log error to external service
    console.error('Error caught by boundary:', error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      return (
        <div className="min-h-screen flex items-center justify-center bg-gray-50">
          <div className="max-w-md w-full bg-white shadow-lg rounded-lg p-6">
            <div className="flex items-center mb-4">
              <div className="flex-shrink-0">
                <svg className="h-8 w-8 text-red-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.732-.833-2.464 0L3.34 16.5c-.77.833.192 2.5 1.732 2.5z" />
                </svg>
              </div>
              <div className="ml-3">
                <h3 className="text-sm font-medium text-gray-800">Something went wrong</h3>
              </div>
            </div>
            
            <div className="text-sm text-gray-500 mb-4">
              An unexpected error occurred. Please try refreshing the page.
            </div>
            
            <div className="flex space-x-3">
              <button
                onClick={() => window.location.reload()}
                className="flex-1 bg-blue-600 text-white text-sm font-medium py-2 px-4 rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                Reload Page
              </button>
              
              <button
                onClick={() => this.setState({ hasError: false, error: null, errorInfo: null })}
                className="flex-1 bg-gray-600 text-white text-sm font-medium py-2 px-4 rounded-md hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-gray-500"
              >
                Try Again
              </button>
            </div>
            
            {process.env.NODE_ENV === 'development' && this.state.error && (
              <details className="mt-4">
                <summary className="text-xs text-gray-400 cursor-pointer">Error Details</summary>
                <pre className="mt-2 text-xs text-red-600 overflow-auto">
                  {{this.state.error && this.state.error.toString()}}
                  <br />
                  {{this.state.errorInfo.componentStack}}
                </pre>
              </details>
            )}
          </div>
        </div>
      );
    }

    return this.props.children;
  }
}

ErrorBoundary.propTypes = {
  children: PropTypes.node.isRequired
};

export default ErrorBoundary;
"""

    def _gen_react_page(self, file_path, context):
        """Generate rich, meaningful React pages with comprehensive content"""
        name = os.path.basename(file_path).replace(".jsx", "")
        
        # Get enhanced content from context
        enhanced_content = context.get('enhanced_content', {})
        page_content = enhanced_content.get('page_content', {})
        project_type = context.get('project_type', 'web_application')
        
        # Check if we have specific content for this page
        # Handle both string and dict formats for pages
        page_key = name
        if isinstance(page_key, str):
            page_specific_content = page_content.get(page_key, None)
        else:
            # If page is a dict, try to get content by name
            page_name = page_key.get('name', name) if isinstance(page_key, dict) else str(page_key)
            page_specific_content = page_content.get(page_name, None)
        
        if page_specific_content:
            # Use the rich content generated by the content generator
            return self._generate_page_with_content(name, page_specific_content, context)
        else:
            # Generate appropriate content based on page name and project type
            return self._generate_contextual_page(name, project_type, context)
    
    def _generate_page_with_content(self, name, content, context):
        """Generate page using the rich content from content generator"""
        # Clean up the HTML content and make it JSX-compatible
        jsx_content = self._convert_html_to_jsx(content)
        
        return f"""import React from 'react';
import Layout from '../components/Layout/Layout';

const {name} = () => {{
  return (
    <Layout>
      <div className="min-h-screen bg-gray-50">
        {jsx_content}
      </div>
    </Layout>
  );
}};

export default {name};
"""
    
    def _generate_contextual_page(self, name, project_type, context):
        """Generate contextual page content based on page name and project type"""
        content_map = {
            # Dashboard pages
            'Dashboard': self._generate_dashboard_content,
            'Reports': self._generate_reports_content,
            'Analytics': self._generate_analytics_content,
            
            # E-commerce pages
            'Products': self._generate_products_content,
            'Cart': self._generate_cart_content,
            'Checkout': self._generate_checkout_content,
            'Orders': self._generate_orders_content,
            
            # Portfolio pages
            'About': self._generate_about_content,
            'Projects': self._generate_projects_content,
            'Skills': self._generate_skills_content,
            'Experience': self._generate_experience_content,
            
            # Blog pages
            'Blog': self._generate_blog_content,
            'Posts': self._generate_posts_content,
            'Categories': self._generate_categories_content,
            
            # Generic pages
            'Settings': self._generate_settings_content,
            'Profile': self._generate_profile_content,
            'Contact': self._generate_contact_content,
            'Help': self._generate_help_content
        }
        
        content_generator = content_map.get(name, self._generate_generic_content)
        return content_generator(name, project_type, context)
    
    def _convert_html_to_jsx(self, html_content):
        """Convert HTML content to JSX-compatible format"""
        # Basic HTML to JSX conversion
        jsx_content = html_content
        
        # Convert class to className
        jsx_content = re.sub(r'class="', 'className="', jsx_content)
        
        # Convert for loops and other JSX-incompatible attributes
        jsx_content = re.sub(r'for="', 'htmlFor="', jsx_content)
        
        # Add React Fragment for top-level elements if needed
        if not jsx_content.strip().startswith('<'):
            jsx_content = f'<div>{jsx_content}</div>'
        
        return jsx_content
    
    def _generate_dashboard_content(self, name, project_type, context):
        """Generate dashboard content"""
        return f"""import React from 'react';
import Layout from '../components/Layout/Layout';
import StatCard from '../components/Dashboard/StatCard';
import Chart from '../components/Dashboard/Chart';
import RecentActivity from '../components/Dashboard/RecentActivity';

const {name} = () => {{
  return (
    <Layout>
      <div className="space-y-6">
        <div className="flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
          <div className="flex space-x-3">
            <button className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700">
              Export Data
            </button>
            <button className="bg-green-600 text-white px-4 py-2 rounded-md hover:bg-green-700">
              Refresh
            </button>
          </div>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <StatCard 
            title="Total Users" 
            value="2,847" 
            change="+12.5%" 
            trend="up" 
            icon="users"
          />
          <StatCard 
            title="Revenue" 
            value="$45,231" 
            change="+8.2%" 
            trend="up" 
            icon="revenue"
          />
          <StatCard 
            title="Conversion Rate" 
            value="3.24%" 
            change="-0.5%" 
            trend="down" 
            icon="conversion"
          />
          <StatCard 
            title="Active Sessions" 
            value="1,247" 
            change="+15.8%" 
            trend="up" 
            icon="sessions"
          />
        </div>
        
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <Chart title="Performance Overview" data={{context.sample_data?.chart_data}} />
          <RecentActivity activities={{context.sample_data?.activities || []}} />
        </div>
      </div>
    </Layout>
  );
}};

export default {name};
"""
    
    def _generate_products_content(self, name, project_type, context):
        """Generate products page content"""
        return f"""import React, {{ useState }} from 'react';
import Layout from '../components/Layout/Layout';
import ProductGrid from '../components/Products/ProductGrid';
import FilterSidebar from '../components/Products/FilterSidebar';
import SearchBar from '../components/Products/SearchBar';

const {name} = () => {{
  const [filters, setFilters] = useState({{}});
  const [searchQuery, setSearchQuery] = useState('');
  
  return (
    <Layout>
      <div className="space-y-6">
        <div className="flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-900">Products</h1>
          <div className="flex space-x-4">
            <select className="border border-gray-300 rounded-md px-3 py-2">
              <option>Sort by Price</option>
              <option>Sort by Name</option>
              <option>Sort by Rating</option>
            </select>
          </div>
        </div>
        
        <SearchBar 
          value={{searchQuery}}
          onChange={{setSearchQuery}}
          placeholder="Search products..."
        />
        
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
          <FilterSidebar filters={{filters}} onChange={{setFilters}} />
          <div className="lg:col-span-3">
            <ProductGrid 
              products={{context.sample_data?.products || []}}
              filters={{filters}}
              searchQuery={{searchQuery}}
            />
          </div>
        </div>
      </div>
    </Layout>
  );
}};

export default {name};
"""
    
    def _generate_about_content(self, name, project_type, context):
        """Generate about page content"""
        project_name = context.get('project_name', 'Our Company')
        return f"""import React from 'react';
import Layout from '../components/Layout/Layout';
import TeamSection from '../components/About/TeamSection';
import MissionSection from '../components/About/MissionSection';
import ValuesSection from '../components/About/ValuesSection';

const {name} = () => {{
  return (
    <Layout>
      <div className="space-y-16">
        <section className="relative bg-gradient-to-r from-blue-600 to-purple-600 text-white py-20">
          <div className="container mx-auto px-4">
            <div className="max-w-4xl mx-auto text-center">
              <h1 className="text-5xl font-bold mb-6">About {project_name}</h1>
              <p className="text-xl mb-8">
                We are dedicated to providing exceptional {project_type} solutions that transform businesses and exceed expectations.
              </p>
            </div>
          </div>
        </section>
        
        <MissionSection />
        <ValuesSection />
        <TeamSection />
      </div>
    </Layout>
  );
}};

export default {name};
"""
    
    def _generate_contact_content(self, name, project_type, context):
        """Generate contact page content"""
        return f"""import React from 'react';
import Layout from '../components/Layout/Layout';
import ContactForm from '../components/Contact/ContactForm';
import ContactInfo from '../components/Contact/ContactInfo';
import Map from '../components/Contact/Map';

const {name} = () => {{
  return (
    <Layout>
      <div className="space-y-12">
        <div className="text-center">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">Contact Us</h1>
          <p className="text-lg text-gray-600">
            Get in touch with our team. We'd love to hear from you.
          </p>
        </div>
        
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
          <ContactForm />
          <div className="space-y-8">
            <ContactInfo />
            <Map />
          </div>
        </div>
      </div>
    </Layout>
  );
}};

export default {name};
"""
    
    def _generate_generic_content(self, name, project_type, context):
        """Generate generic page content as fallback"""
        project_name = context.get('project_name', 'our application')
        return f"""import React from 'react';
import Layout from '../components/Layout/Layout';

const {name} = () => {{
  return (
    <Layout>
      <div className="container mx-auto px-4 py-12">
        <div className="max-w-4xl mx-auto text-center">
          <h1 className="text-4xl font-bold text-gray-900 mb-6">{name}</h1>
          <p className="text-lg text-gray-600 mb-8">
            Welcome to the {name} page of {project_name}.
          </p>
          <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
            <p className="text-blue-800">
              This page is part of a comprehensive {project_type} application with rich content and functionality.
            </p>
          </div>
        </div>
      </div>
    </Layout>
  );
}};

export default {name};
"""
    
    # Additional content generators for specific page types
    def _generate_reports_content(self, name, project_type, context):
        return self._generate_dashboard_content('Reports', project_type, context)
    
    def _generate_analytics_content(self, name, project_type, context):
        return self._generate_dashboard_content('Analytics', project_type, context)
    
    def _generate_cart_content(self, name, project_type, context):
        return self._generate_products_content('Cart', project_type, context)
    
    def _generate_checkout_content(self, name, project_type, context):
        return self._generate_products_content('Checkout', project_type, context)
    
    def _generate_orders_content(self, name, project_type, context):
        return self._generate_dashboard_content('Orders', project_type, context)
    
    def _generate_projects_content(self, name, project_type, context):
        return self._generate_about_content('Projects', project_type, context)
    
    def _generate_skills_content(self, name, project_type, context):
        return self._generate_about_content('Skills', project_type, context)
    
    def _generate_experience_content(self, name, project_type, context):
        return self._generate_about_content('Experience', project_type, context)
    
    def _generate_blog_content(self, name, project_type, context):
        return self._generate_products_content('Blog', project_type, context)
    
    def _generate_posts_content(self, name, project_type, context):
        return self._generate_products_content('Posts', project_type, context)
    
    def _generate_categories_content(self, name, project_type, context):
        return self._generate_products_content('Categories', project_type, context)
    
    def _generate_settings_content(self, name, project_type, context):
        return self._generate_dashboard_content('Settings', project_type, context)
    
    def _generate_profile_content(self, name, project_type, context):
        return self._generate_dashboard_content('Profile', project_type, context)
    
    def _generate_help_content(self, name, project_type, context):
        return self._generate_contact_content('Help', project_type, context)

    def _gen_react_app(self, _, context):
        pages = ["Home"]
        for f in context.get("features", []):
            if "auth" in f.lower():
                pages += ["Login"]
                break

        imports = "\n".join(f"import {p} from './pages/{p}';" for p in pages)
        routes = "\n".join(
            f"          <Route path='/{p.lower()}' element={{<{p} />}} />"
            if p != "Home"
            else "          <Route path='/' element={<Home />} />"
            for p in pages
        )

        return f"""import {{ BrowserRouter, Routes, Route }} from 'react-router-dom';
{imports}

function App() {{
  return (
    <BrowserRouter>
      <Routes>
{routes}
      </Routes>
    </BrowserRouter>
  );
}}

export default App;
"""

    def _gen_react_layout(self, file_path, _):
        return """import React from 'react';
import PropTypes from 'prop-types';
import Header from './Header';
import Footer from './Footer';
import Sidebar from './Sidebar';

const Layout = ({ children, showSidebar = true, className }) => {
  return (
    <div className="min-h-screen bg-gray-50">
      <Header />
      <div className="flex">
        {showSidebar && <Sidebar />}
        <main className={`flex-1 p-6${className ? ' ' + className : ''}`}>
          {children}
        </main>
      </div>
      <Footer />
    </div>
  );
};

Layout.propTypes = {
  children: PropTypes.node.isRequired,
  showSidebar: PropTypes.bool,
  className: PropTypes.string
};

export default Layout;
"""

    # --------------------------------------------------
    # BACKEND ENHANCED TEMPLATES
    # --------------------------------------------------

    def _gen_express_app(self, file_path, _):
        return """require('dotenv').config();
const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const rateLimit = require('express-rate-limit');
const mongoose = require('mongoose');

const app = express();

// Security middleware
app.use(helmet());
app.use(cors({
  origin: process.env.CORS_ORIGINS?.split(',') || ['http://127.0.0.1:3000'],
  credentials: true
}));

// Rate limiting
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100, // limit each IP to 100 requests per windowMs
  message: 'Too many requests from this IP, please try again later.'
});
app.use('/api', limiter);

// Body parsing middleware
app.use(express.json({ limit: '10mb' }));
app.use(express.urlencoded({ extended: true, limit: '10mb' }));

// Connect to MongoDB
mongoose.connect(process.env.MONGODB_URI, {
  useNewUrlParser: true,
  useUnifiedTopology: true,
})
.then(() => console.log('✅ MongoDB connected'))
.catch(err => console.error('❌ MongoDB connection error:', err));

// Routes
app.use('/api/auth', require('./routes/auth'));
app.use('/api/users', require('./routes/users'));

// Health check
app.get('/health', (req, res) => {
  res.json({ 
    status: 'OK', 
    timestamp: new Date().toISOString(),
    uptime: process.uptime()
  });
});

// Error handling middleware
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ 
    error: 'Something went wrong!',
    message: process.env.NODE_ENV === 'development' ? err.message : 'Internal server error'
  });
});

// 404 handler
app.use('*', (req, res) => {
  res.status(404).json({ error: 'Route not found' });
});

module.exports = app;
"""

    def _gen_base_model(self, file_path, _):
        return """const mongoose = require('mongoose');

class BaseModel extends mongoose.Schema {
  constructor(schemaDefinition, options = {}) {
    // Add default fields to every schema
    const defaultFields = {
      createdAt: {
        type: Date,
        default: Date.now,
        immutable: true
      },
      updatedAt: {
        type: Date,
        default: Date.now
      },
      isActive: {
        type: Boolean,
        default: true
      },
      version: {
        type: Number,
        default: 1
      }
    };

    // Merge with provided schema definition
    const finalSchema = {
      ...defaultFields,
      ...schemaDefinition
    };

    super(finalSchema, {
      timestamps: true,
      versionKey: 'version',
      ...options
    });

    // Add instance methods
    this.methods.softDelete = function() {
      this.isActive = false;
      this.deletedAt = new Date();
      return this.save();
    };

    this.methods.restore = function() {
      this.isActive = true;
      this.deletedAt = undefined;
      return this.save();
    };

    // Add static methods
    this.statics.findActive = function(query = {}) {
      return this.find({ ...query, isActive: true });
    };

    this.statics.findById = function(id) {
      return this.findOne({ _id: id, isActive: true });
    };

    // Add middleware
    this.pre('save', function(next) {
      this.updatedAt = new Date();
      next();
    });

    this.pre('find', function() {
      this.where({ isActive: true });
    });
  }
}

module.exports = BaseModel;
"""

    def _gen_database_config(self, file_path, _):
        return """const mongoose = require('mongoose');

class Database {
  constructor() {
    this.connection = null;
    this.isConnected = false;
  }

  async connect() {
    try {
      const options = {
        useNewUrlParser: true,
        useUnifiedTopology: true,
        maxPoolSize: 10, // Maintain up to 10 socket connections
        serverSelectionTimeoutMS: 5000, // Keep trying to send operations for 5 seconds
        socketTimeoutMS: 45000, // Close sockets after 45 seconds of inactivity
        family: 4 // Use IPv4, skip trying IPv6
      };

      this.connection = await mongoose.connect(process.env.MONGODB_URI, options);
      this.isConnected = true;

      console.log('✅ MongoDB connected successfully');

      // Connection event listeners
      mongoose.connection.on('connected', () => {
        console.log('📊 Mongoose connected to MongoDB');
      });

      mongoose.connection.on('error', (err) => {
        console.error('❌ Mongoose connection error:', err);
        this.isConnected = false;
      });

      mongoose.connection.on('disconnected', () => {
        console.log('📴 Mongoose disconnected');
        this.isConnected = false;
      });

      // Graceful shutdown
      process.on('SIGINT', this.gracefulShutdown);
      process.on('SIGTERM', this.gracefulShutdown);

    } catch (error) {
      console.error('❌ MongoDB connection failed:', error);
      process.exit(1);
    }
  }

  async disconnect() {
    try {
      await mongoose.connection.close();
      this.isConnected = false;
      console.log('📴 MongoDB connection closed');
    } catch (error) {
      console.error('❌ Error closing MongoDB connection:', error);
    }
  }

  async gracefulShutdown() {
    console.log('🛑 Received shutdown signal, closing MongoDB connection...');
    await this.disconnect();
    process.exit(0);
  }

  getConnectionStatus() {
    return {
      connected: this.isConnected,
      readyState: mongoose.connection.readyState,
      host: mongoose.connection.host,
      port: mongoose.connection.port,
      name: mongoose.connection.name
    };
  }
}

module.exports = new Database();
"""

    def _gen_auth_middleware(self, file_path, _):
        return """const jwt = require('jsonwebtoken');
const User = require('../models/User');

const authMiddleware = async (req, res, next) => {
  try {
    // Get token from header
    const token = req.header('Authorization')?.replace('Bearer ', '');
    
    if (!token) {
      return res.status(401).json({ 
        error: 'Access denied. No token provided.' 
      });
    }

    // Verify token
    const decoded = jwt.verify(token, process.env.JWT_SECRET);
    
    // Get user from token
    const user = await User.findById(decoded.userId).select('-password');
    
    if (!user) {
      return res.status(401).json({ 
        error: 'Token is valid but user not found.' 
      });
    }

    if (!user.isActive) {
      return res.status(401).json({ 
        error: 'Account is deactivated.' 
      });
    }

    req.user = user;
    next();
  } catch (error) {
    if (error.name === 'JsonWebTokenError') {
      return res.status(401).json({ error: 'Invalid token.' });
    }
    if (error.name === 'TokenExpiredError') {
      return res.status(401).json({ error: 'Token expired.' });
    }
    
    console.error('Auth middleware error:', error);
    res.status(500).json({ error: 'Server error in authentication.' });
  }
};

// Optional auth - doesn't fail if no token
const optionalAuth = async (req, res, next) => {
  try {
    const token = req.header('Authorization')?.replace('Bearer ', '');
    
    if (token) {
      const decoded = jwt.verify(token, process.env.JWT_SECRET);
      const user = await User.findById(decoded.userId).select('-password');
      
      if (user && user.isActive) {
        req.user = user;
      }
    }
    
    next();
  } catch (error) {
    // Ignore errors in optional auth
    next();
  }
};

// Admin only middleware
const adminOnly = (req, res, next) => {
  if (req.user?.role !== 'admin') {
    return res.status(403).json({ 
      error: 'Access denied. Admin privileges required.' 
    });
  }
  next();
};

module.exports = { authMiddleware, optionalAuth, adminOnly };
"""

    def _gen_react_main(self, *_):
        return """import React from 'react';
import ReactDOM from 'react-dom/client';
import { Provider } from 'react-redux';
import { BrowserRouter } from 'react-router-dom';
import store from './store';
import App from './App';
import ErrorBoundary from './components/UI/ErrorBoundary';
import './index.css';

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <Provider store={store}>
      <BrowserRouter>
        <ErrorBoundary>
          <App />
        </ErrorBoundary>
      </BrowserRouter>
    </Provider>
  </React.StrictMode>
);
"""

    # --------------------------------------------------
    # SERVICE LAYER TEMPLATES
    # --------------------------------------------------

    def _gen_api_service(self, file_path, _):
        return """import axios from 'axios';

// Dynamic API configuration
const getApiUrl = async () => {
  try {
    // Try to get backend port from .port file
    const response = await fetch('/.port');
    if (response.ok) {
      const port = await response.text();
      return `http://127.0.0.1:${port.trim()}/api`;
    }
  } catch (error) {
    // Fallback to environment variable or default
    console.log('Could not detect backend port, using fallback');
  }
  
  return import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000/api';
};

// Create axios instance with dynamic baseURL
const createApiInstance = async () => {
  const baseURL = await getApiUrl();
  
  return axios.create({
    baseURL,
    timeout: 10000,
    headers: {
      'Content-Type': 'application/json',
    },
  });
};

// Create and export API instance
let api = null;

// Initialize API instance
const initializeApi = async () => {
  if (!api) {
    api = await createApiInstance();
    
    // Request interceptor to add auth token
    api.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Response interceptor to handle errors
    api.interceptors.response.use(
      (response) => {
        return response.data;
      },
      (error) => {
        if (error.response?.status === 401) {
          // Handle unauthorized access
          localStorage.removeItem('token');
          localStorage.removeItem('user');
          window.location.href = '/login';
        }
        
        // Return error message
        const message = error.response?.data?.message || error.message || 'An error occurred';
        return Promise.reject(new Error(message));
      }
    );
  }
  return api;
};

// Export initialized API
export default initializeApi;

// Helper functions
export const setAuthToken = async (token) => {
  const apiInstance = await initializeApi();
  if (token) {
    apiInstance.defaults.headers.common['Authorization'] = `Bearer ${token}`;
    localStorage.setItem('token', token);
  } else {
    delete apiInstance.defaults.headers.common['Authorization'];
    localStorage.removeItem('token');
  }
};

export const getAuthToken = () => {
  return localStorage.getItem('token');
};

export const getBackendUrl = async () => {
  return await getApiUrl();
};
"""

    def _gen_socket_service(self, file_path, _):
        return """import { io } from 'socket.io-client';
import { getAuthToken } from './api';

class SocketService {
  constructor() {
    this.socket = null;
    this.isConnected = false;
    this.reconnectAttempts = 0;
    this.maxReconnectAttempts = 5;
  }

  connect() {
    const token = getAuthToken();
    
    this.socket = io(import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000', {
      auth: {
        token: token
      },
      transports: ['websocket', 'polling']
    });

    this.socket.on('connect', () => {
      console.log('🔌 Socket connected:', this.socket.id);
      this.isConnected = true;
      this.reconnectAttempts = 0;
    });

    this.socket.on('disconnect', (reason) => {
      console.log('🔌 Socket disconnected:', reason);
      this.isConnected = false;
      
      if (reason === 'io server disconnect') {
        // Server initiated disconnect, reconnect manually
        this.reconnect();
      }
    });

    this.socket.on('connect_error', (error) => {
      console.error('🔌 Socket connection error:', error);
      this.isConnected = false;
      this.reconnect();
    });

    // Handle authentication errors
    this.socket.on('auth_error', (error) => {
      console.error('🔌 Socket auth error:', error);
      this.disconnect();
    });

    return this.socket;
  }

  disconnect() {
    if (this.socket) {
      this.socket.disconnect();
      this.socket = null;
      this.isConnected = false;
    }
  }

  reconnect() {
    if (this.reconnectAttempts < this.maxReconnectAttempts) {
      this.reconnectAttempts++;
      console.log(`🔄 Attempting to reconnect (${this.reconnectAttempts}/${this.maxReconnectAttempts})...`);
      
      setTimeout(() => {
        this.connect();
      }, 1000 * this.reconnectAttempts);
    } else {
      console.error('🔌 Max reconnection attempts reached');
    }
  }

  emit(event, data) {
    if (this.isConnected) {
      this.socket.emit(event, data);
    } else {
      console.warn('🔌 Cannot emit event: Socket not connected');
    }
  }

  on(event, callback) {
    if (this.socket) {
      this.socket.on(event, callback);
    }
  }

  off(event, callback) {
    if (this.socket) {
      this.socket.off(event, callback);
    }
  }

  getSocket() {
    return this.socket;
  }

  isSocketConnected() {
    return this.isConnected;
  }
}

export default new SocketService();
"""

    def _gen_auth_service(self, file_path, _):
        return """import api, { setAuthToken } from './api';

class AuthService {
  // Register new user
  async register(userData) {
    try {
      const response = await api.post('/auth/register', userData);
      
      if (response.token) {
        setAuthToken(response.token);
      }
      
      return response;
    } catch (error) {
      throw new Error(error.message || 'Registration failed');
    }
  }

  // Login user
  async login(credentials) {
    try {
      const response = await api.post('/auth/login', credentials);
      
      if (response.token) {
        setAuthToken(response.token);
      }
      
      return response;
    } catch (error) {
      throw new Error(error.message || 'Login failed');
    }
  }

  // Logout user
  async logout() {
    try {
      await api.post('/auth/logout');
    } catch (error) {
      console.error('Logout error:', error);
    } finally {
      setAuthToken(null);
    }
  }

  // Get current user profile
  async getProfile() {
    try {
      const response = await api.get('/auth/profile');
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to get profile');
    }
  }

  // Update user profile
  async updateProfile(profileData) {
    try {
      const response = await api.put('/auth/profile', profileData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to update profile');
    }
  }

  // Change password
  async changePassword(passwordData) {
    try {
      const response = await api.put('/auth/change-password', passwordData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to change password');
    }
  }

  // Check if user is authenticated
  isAuthenticated() {
    const token = localStorage.getItem('token');
    return !!token;
  }

  // Get stored user data
  getStoredUser() {
    const userData = localStorage.getItem('user');
    return userData ? JSON.parse(userData) : null;
  }

  // Store user data
  storeUser(userData) {
    localStorage.setItem('user', JSON.stringify(userData));
  }

  // Clear user data
  clearUser() {
    localStorage.removeItem('user');
    setAuthToken(null);
  }
}

export default new AuthService();
"""

    def _gen_payment_service(self, file_path, _):
        return """import api from './api';

class PaymentService {
  // Create payment intent
  async createPaymentIntent(paymentData) {
    try {
      const response = await api.post('/payments/create-intent', paymentData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to create payment intent');
    }
  }

  // Confirm payment
  async confirmPayment(paymentIntentId, paymentMethodId) {
    try {
      const response = await api.post('/payments/confirm', {
        paymentIntentId,
        paymentMethodId
      });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Payment confirmation failed');
    }
  }

  // Get payment status
  async getPaymentStatus(paymentIntentId) {
    try {
      const response = await api.get(`/payments/status/${paymentIntentId}`);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to get payment status');
    }
  }

  // Get payment history
  async getPaymentHistory(filters = {}) {
    try {
      const response = await api.get('/payments/history', { params: filters });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to get payment history');
    }
  }
}

export default new PaymentService();
"""

    def _gen_email_service(self, file_path, _):
        return """import api from './api';

class EmailService {
  // Send verification email
  async sendVerificationEmail(email, userName, verificationToken) {
    try {
      const response = await api.post('/emails/send-verification', {
        to: email,
        template: 'verification',
        data: {
          userName,
          verificationToken,
          verificationUrl: `${window.location.origin}/verify-email?token=${verificationToken}`
        }
      });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to send verification email');
    }
  }

  // Send password reset email
  async sendPasswordResetEmail(email, userName, resetToken) {
    try {
      const response = await api.post('/emails/send-password-reset', {
        to: email,
        template: 'password-reset',
        data: {
          userName,
          resetToken,
          resetUrl: `${window.location.origin}/reset-password?token=${resetToken}`
        }
      });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to send password reset email');
    }
  }

  // Send welcome email
  async sendWelcomeEmail(email, userName) {
    try {
      const response = await api.post('/emails/send-welcome', {
        to: email,
        template: 'welcome',
        data: {
          userName,
          loginUrl: `${window.location.origin}/login`
        }
      });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to send welcome email');
    }
  }
}

export default new EmailService();
"""

    # Placeholder methods for remaining template types
    def _gen_validation_middleware(self, file_path, _):
        return """const Joi = require('joi');

const validate = (schema, property = 'body') => {
  return (req, res, next) => {
    const { error } = schema.validate(req[property], { abortEarly: false });
    
    if (error) {
      const errors = error.details.map(detail => ({
        field: detail.path.join('.'),
        message: detail.message
      }));
      
      return res.status(400).json({
        success: false,
        message: 'Validation failed',
        errors
      });
    }
    
    next();
  };
};

module.exports = { validate };
"""

    def _gen_error_middleware(self, file_path, _):
        return """const winston = require('winston');

const errorHandler = (err, req, res, next) => {
  let error = { ...err };
  error.message = err.message;
  
  // Log error
  winston.error(err.stack);
  
  // Mongoose bad ObjectId
  if (err.name === 'CastError') {
    const message = 'Resource not found';
    error = { message, statusCode: 404 };
  }
  
  // Mongoose duplicate key
  if (err.code === 11000) {
    const message = 'Duplicate field value entered';
    error = { message, statusCode: 400 };
  }
  
  // Mongoose validation error
  if (err.name === 'ValidationError') {
    const message = Object.values(err.errors).map(val => val.message).join(', ');
    error = { message, statusCode: 400 };
  }
  
  // JWT errors
  if (err.name === 'JsonWebTokenError') {
    const message = 'Invalid token';
    error = { message, statusCode: 401 };
  }
  
  if (err.name === 'TokenExpiredError') {
    const message = 'Token expired';
    error = { message, statusCode: 401 };
  }
  
  res.status(error.statusCode || 500).json({
    success: false,
    message: error.message || 'Server Error',
    ...(process.env.NODE_ENV === 'development' && { stack: err.stack })
  });
};

module.exports = errorHandler;
"""

    def _gen_rate_limit_middleware(self, file_path, _):
        return """const rateLimit = require('express-rate-limit');

// General API rate limiting
const apiLimiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100, // limit each IP to 100 requests per windowMs
  message: {
    success: false,
    message: 'Too many requests from this IP, please try again later.',
    code: 'RATE_LIMIT_EXCEEDED'
  },
  standardHeaders: true, // Return rate limit info in the `RateLimit-*` headers
  legacyHeaders: false, // Disable the `X-RateLimit-*` headers
});

// Auth endpoint rate limiting (stricter)
const authLimiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 5, // limit each IP to 5 requests per windowMs for auth
  message: {
    success: false,
    message: 'Too many authentication attempts, please try again later.',
    code: 'AUTH_RATE_LIMIT_EXCEEDED'
  },
  skipSuccessfulRequests: true,
});

module.exports = {
  apiLimiter,
  authLimiter
};
"""

    def _gen_socket_config(self, file_path, _):
        return """const socketIo = require('socket.io');
const jwt = require('jsonwebtoken');
const User = require('../models/User');

class SocketConfig {
  constructor(server) {
    this.io = socketIo(server, {
      cors: {
        origin: process.env.CORS_ORIGINS?.split(',') || ['http://127.0.0.1:3000'],
        methods: ['GET', 'POST'],
        credentials: true
      },
      transports: ['websocket', 'polling']
    });
    
    this.connectedUsers = new Map();
    this.setupMiddleware();
    this.setupEventHandlers();
  }
  
  setupMiddleware() {
    // Authentication middleware
    this.io.use(async (socket, next) => {
      try {
        const token = socket.handshake.auth.token;
        
        if (!token) {
          return next(new Error('Authentication error: No token provided'));
        }
        
        const decoded = jwt.verify(token, process.env.JWT_SECRET);
        const user = await User.findById(decoded.userId).select('-password');
        
        if (!user) {
          return next(new Error('Authentication error: User not found'));
        }
        
        socket.userId = user._id.toString();
        socket.user = user;
        next();
      } catch (error) {
        next(new Error('Authentication error: Invalid token'));
      }
    });
  }
  
  setupEventHandlers() {
    this.io.on('connection', (socket) => {
      console.log(`User connected: ${socket.userId}`);
      
      // Store user connection
      this.connectedUsers.set(socket.userId, {
        socketId: socket.id,
        user: socket.user,
        connectedAt: new Date()
      });
      
      // Handle disconnection
      socket.on('disconnect', () => {
        console.log(`User disconnected: ${socket.userId}`);
        this.connectedUsers.delete(socket.userId);
      });
    });
  }
  
  // Utility methods
  getOnlineUsers() {
    return Array.from(this.connectedUsers.values()).map(user => ({
      userId: user.user._id,
      user: user.user
    }));
  }
}

module.exports = SocketConfig;
"""

    def _gen_socket_server(self, file_path, _):
        return """const { Server } = require('socket.io');
const http = require('http');
const jwt = require('jsonwebtoken');
const User = require('../models/User');

class SocketServer {
  constructor() {
    this.io = null;
    this.connectedUsers = new Map();
  }
  
  initialize(server) {
    this.io = new Server(server, {
      cors: {
        origin: process.env.CORS_ORIGINS?.split(',') || ['http://127.0.0.1:3000'],
        methods: ['GET', 'POST'],
        credentials: true
      },
      transports: ['websocket', 'polling']
    });
    
    this.setupMiddleware();
    this.setupEventHandlers();
    
    console.log('🔌 Socket.IO server initialized');
    return this.io;
  }
  
  setupMiddleware() {
    this.io.use(async (socket, next) => {
      try {
        const token = socket.handshake.auth.token;
        
        if (!token) {
          return next(new Error('Authentication error: No token provided'));
        }
        
        const decoded = jwt.verify(token, process.env.JWT_SECRET);
        const user = await User.findById(decoded.userId).select('-password');
        
        if (!user) {
          return next(new Error('Authentication error: User not found'));
        }
        
        socket.userId = user._id.toString();
        socket.user = user;
        next();
      } catch (error) {
        next(new Error('Authentication error: Invalid token'));
      }
    });
  }
  
  setupEventHandlers() {
    this.io.on('connection', (socket) => {
      console.log(`🔌 User connected: ${socket.userId}`);
      
      // Store user connection
      this.connectedUsers.set(socket.userId, {
        socketId: socket.id,
        user: socket.user,
        connectedAt: new Date()
      });
      
      // Handle disconnection
      socket.on('disconnect', () => {
        console.log(`🔌 User disconnected: ${socket.userId}`);
        this.connectedUsers.delete(socket.userId);
      });
    });
  }
  
  // Public methods
  getConnectedUsers() {
    return Array.from(this.connectedUsers.values()).map(user => ({
      userId: user.user._id,
      user: user.user
    }));
  }
  
  sendToUser(userId, event, data) {
    const user = this.connectedUsers.get(userId);
    if (user) {
      this.io.to(user.socketId).emit(event, data);
      return true;
    }
    return false;
  }
}

module.exports = new SocketServer();
"""

    def _gen_socket_handler(self, file_path, _):
        return """class SocketHandler {
  constructor(io, connectedUsers) {
    this.io = io;
    this.connectedUsers = connectedUsers;
  }
  
  handleConnection(socket) {
    console.log(`🔌 New connection: ${socket.id}`);
    
    // Store connection info
    this.connectedUsers.set(socket.userId, {
      socketId: socket.id,
      user: socket.user,
      connectedAt: new Date()
    });
  }
  
  handleDisconnection(socket) {
    console.log(`🔌 Disconnection: ${socket.id}`);
    this.connectedUsers.delete(socket.userId);
  }
}

module.exports = SocketHandler;
"""

    def _gen_routes_index(self, file_path, _):
        return """const express = require('express');
const authRoutes = require('./auth');
const userRoutes = require('./users');

const router = express.Router();

// Mount routes
router.use('/auth', authRoutes);
router.use('/users', userRoutes);

// Health check endpoint
router.get('/health', (req, res) => {
  res.json({
    success: true,
    message: 'API is running',
    timestamp: new Date().toISOString(),
    uptime: process.uptime()
  });
});

module.exports = router;
"""

    def _gen_backend_validation(self, file_path, _):
        return """const Joi = require('joi');

// User validation schemas
const userSchema = Joi.object({
  name: Joi.string().min(2).max(50).required().messages({
    'string.empty': 'Name is required',
    'string.min': 'Name must be at least 2 characters',
    'string.max': 'Name must not exceed 50 characters'
  }),
  email: Joi.string().email().required().messages({
    'string.email': 'Please provide a valid email address',
    'string.empty': 'Email is required'
  }),
  password: Joi.string().min(8).required().messages({
    'string.empty': 'Password is required',
    'string.min': 'Password must be at least 8 characters'
  })
});

const loginSchema = Joi.object({
  email: Joi.string().email().required(),
  password: Joi.string().required()
});

module.exports = {
  userSchema,
  loginSchema
};
"""

    def _gen_upload_service(self, file_path, _):
        return """const multer = require('multer');
const path = require('path');
const fs = require('fs').promises;

class UploadService {
  constructor() {
    this.configureMulter();
  }
  
  configureMulter() {
    const storage = multer.diskStorage({
      destination: (req, file, cb) => {
        const uploadPath = path.join(__dirname, '../uploads');
        cb(null, uploadPath);
      },
      filename: (req, file, cb) => {
        const uniqueSuffix = Date.now() + '-' + Math.round(Math.random() * 1E9);
        cb(null, file.fieldname + '-' + uniqueSuffix + path.extname(file.originalname));
      }
    });
    
    const fileFilter = (req, file, cb) => {
      const allowedTypes = /jpeg|jpg|png|gif|pdf|csv|xlsx/;
      const extname = allowedTypes.test(path.extname(file.originalname).toLowerCase());
      const mimetype = allowedTypes.test(file.mimetype);
      
      if (mimetype && extname) {
        return cb(null, true);
      } else {
        cb(new Error('Only image and document files are allowed'));
      }
    };
    
    this.upload = multer({
      storage,
      limits: {
        fileSize: 5 * 1024 * 1024 // 5MB
      },
      fileFilter
    });
  }
  
  // Single file upload
  async uploadSingle(fieldName) {
    return (req, res, next) => {
      this.upload.single(fieldName)(req, res, (err) => {
        if (err) {
          return res.status(400).json({
            success: false,
            message: err.message
          });
        }
        next();
      });
    };
  }
}

module.exports = new UploadService();
"""

    def _gen_service_layer(self, file_path, context):
        service_name = os.path.basename(file_path).replace('Service.js', '').lower()
        return f"""const mongoose = require('mongoose');

class {service_name.capitalize()}Service {{
  constructor() {{
    this.model = require('../models/{service_name.capitalize()}');
  }}

  // Create new {service_name}
  async create(data) {{
    try {{
      const {service_name} = new this.model(data);
      await {service_name}.save();
      return {service_name};
    }} catch (error) {{
      throw new Error(`Failed to create {service_name}: ${{error.message}}`);
    }}
  }}

  // Find all {service_name}s
  async findAll(options = {{}}) {{
    try {{
      const {{ page = 1, limit = 10, sort = '-createdAt' }} = options;
      const skip = (page - 1) * limit;
      
      const data = await this.model.find()
        .sort(sort)
        .skip(skip)
        .limit(parseInt(limit));
      
      const total = await this.model.countDocuments();
      
      return {{
        data,
        pagination: {{
          page: parseInt(page),
          limit: parseInt(limit),
          total,
          pages: Math.ceil(total / limit)
        }}
      }};
    }} catch (error) {{
      throw new Error(`Failed to fetch {service_name}s: ${{error.message}}`);
    }}
  }}

  // Find {service_name} by ID
  async findById(id) {{
    try {{
      const {service_name} = await this.model.findById(id);
      if (!{service_name}) {{
        throw new Error('{service_name.capitalize()} not found');
      }}
      return {service_name};
    }} catch (error) {{
      throw new Error(`Failed to find {service_name}: ${{error.message}}`);
    }}
  }}
}}

module.exports = new {service_name.capitalize()}Service();
"""

    def _gen_utils(self, file_path, _):
        return """// Constants
export const API_ENDPOINTS = {
  AUTH: {
    LOGIN: '/auth/login',
    REGISTER: '/auth/register',
    LOGOUT: '/auth/logout',
    PROFILE: '/auth/profile'
  },
  USERS: '/users'
};

// App Constants
export const APP_CONFIG = {
  APP_NAME: 'MERN App',
  VERSION: '1.0.0',
  API_TIMEOUT: 10000
};

// Local Storage Keys
export const STORAGE_KEYS = {
  TOKEN: 'token',
  USER: 'user',
  THEME: 'theme'
};
"""

    def _gen_validation(self, file_path, _):
        return """import { VALIDATION_RULES } from './constants';

// Form validation helpers
export const validateEmail = (email) => {
  if (!email) return 'Email is required';
  if (!VALIDATION_RULES.EMAIL.test(email)) return 'Invalid email format';
  return null;
};

export const validateRequired = (value, fieldName) => {
  if (!value || (typeof value === 'string' && !value.trim())) {
    return `${fieldName} is required`;
  }
  return null;
};
"""

    def _gen_logger(self, file_path, _):
        return """const winston = require('winston');
const path = require('path');

// Define log levels
const levels = {
  error: 0,
  warn: 1,
  info: 2,
  debug: 4,
};

// Define colors for each level
const colors = {
  error: 'red',
  warn: 'yellow',
  info: 'green',
  debug: 'white',
};

// Tell winston that you want to link the colors
winston.addColors(colors);

// Define format for logs
const format = winston.format.combine(
  winston.format.timestamp({ format: 'YYYY-MM-DD HH:mm:ss:ms' }),
  winston.format.colorize({ all: true }),
  winston.format.printf(
    (info) => `${info.timestamp} ${info.level}: ${info.message}`,
  ),
);

// Define which transports the logger must use
const transports = [
  // Console transport
  new winston.transports.Console(),
  
  // File transport for errors
  new winston.transports.File({
    filename: path.join(__dirname, '../logs/error.log'),
    level: 'error',
    format: winston.format.combine(
      winston.format.timestamp(),
      winston.format.json()
    )
  })
];

// Create the logger instance
const logger = winston.createLogger({
  level: 'debug',
  levels,
  format,
  transports,
  exitOnError: false,
});

module.exports = logger;
"""

    def _gen_response_utils(self, file_path, _):
        return """class ApiResponse {
  static success(data = null, message = 'Success', statusCode = 200) {
    return {
      success: true,
      message,
      data,
      timestamp: new Date().toISOString()
    };
  }
  
  static error(message = 'Internal server error', statusCode = 500, errors = null) {
    return {
      success: false,
      message,
      errors,
      timestamp: new Date().toISOString()
    };
  }
  
  static validationError(errors, message = 'Validation failed') {
    return this.error(message, 422, errors);
  }
  
  static notFound(message = 'Resource not found') {
    return this.error(message, 404);
  }
  
  static unauthorized(message = 'Unauthorized access') {
    return this.error(message, 401);
  }
  
  static paginated(data, pagination, message = 'Data retrieved successfully') {
    return {
      success: true,
      message,
      data,
      meta: {
        pagination
      },
      timestamp: new Date().toISOString()
    };
  }
}

module.exports = { ApiResponse };
"""

    def _gen_types(self, file_path, _):
        return """// User types
export interface User {
  id: string;
  name: string;
  email: string;
  role: 'user' | 'admin';
  createdAt: Date;
}

// Auth types
export interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  loading: boolean;
  error: string | null;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

// API Response types
export interface ApiResponse<T = any> {
  success: boolean;
  message: string;
  data?: T;
  timestamp: string;
}
"""

    def _gen_test_file(self, file_path, _):
        if file_path.endswith("auth.test.js"):
            return """const request = require('supertest');
const app = require('../app');

describe('Authentication Endpoints', () => {
  test('should register a new user', async () => {
    const userData = {
      name: 'Test User',
      email: 'test@example.com',
      password: 'Password123!'
    };

    const response = await request(app)
      .post('/api/auth/register')
      .send(userData)
      .expect(201);

    expect(response.body.success).toBe(true);
  });

  test('should login with valid credentials', async () => {
    const loginData = {
      email: 'test@example.com',
      password: 'Password123!'
    };

    const response = await request(app)
      .post('/api/auth/login')
      .send(loginData)
      .expect(200);

    expect(response.body.success).toBe(true);
    expect(response.body.data.token).toBeDefined();
  });
});
"""
        elif file_path.endswith("App.test.jsx"):
            return """import { render, screen } from '@testing-library/react';
import { Provider } from 'react-redux';
import { BrowserRouter } from 'react-router-dom';
import App from '../App';

describe('App Component', () => {
  test('renders home page by default', () => {
    render(
      <Provider store={{}}>
        <BrowserRouter>
          <App />
        </BrowserRouter>
      </Provider>
    );
    
    expect(screen.getByText(/Welcome to MERN App/i)).toBeInTheDocument();
  });
});
"""
        else:
            return """// Generic test file
import { describe, test, expect } from '@jest/globals';

describe('Component Tests', () => {
  test('should render component correctly', () => {
    expect(true).toBe(true);
  });
});
"""

    def _gen_dockerfile(self, file_path, _):
        if "frontend" in file_path:
            return """# Frontend Dockerfile
FROM node:18-alpine as builder

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production

# Copy source code
COPY . .

# Build the app
RUN npm run build

# Production stage
FROM nginx:alpine

# Copy built app from builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

# Expose port
EXPOSE 80

# Start nginx
CMD ["nginx", "-g", "daemon off;"]
"""
        else:
            return """# Backend Dockerfile
FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production

# Copy source code
COPY . .

# Expose port
EXPOSE 5000

# Start the application
CMD ["npm", "start"]
"""

    def _gen_docker_compose(self, file_path, _):
        return """version: '3.8'

services:
  # MongoDB Database
  mongodb:
    image: mongo:6.0
    container_name: mern-mongodb
    restart: unless-stopped
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: password123
      MONGO_INITDB_DATABASE: mern_app
    ports:
      - "27017:27017"
    volumes:
      - mongodb_data:/data/db
    networks:
      - mern-network

  # Backend API
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: mern-backend
    restart: unless-stopped
    ports:
      - "5000:5000"
    environment:
      NODE_ENV: production
      PORT: 5000
      MONGODB_URI: mongodb://admin:password123@mongodb:27017/mern_app?authSource=admin
    depends_on:
      - mongodb
    networks:
      - mern-network

  # Frontend React App
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: mern-frontend
    restart: unless-stopped
    ports:
      - "3000:80"
    depends_on:
      - backend
    networks:
      - mern-network

volumes:
  mongodb_data:

networks:
  mern-network:
    driver: bridge
"""

    def _gen_gitignore(self, file_path, _):
        return """# Dependencies
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# Environment variables
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

# Build outputs
dist/
build/

# IDE and editor files
.vscode/
.idea/

# OS generated files
.DS_Store
Thumbs.db

# Logs
logs/
*.log

# Runtime data
pids
*.pid
*.seed

# Coverage directory used by tools like istanbul
coverage/

# nyc test coverage
.nyc_output

# Docker
*.dockerignore

# Testing
/tests/coverage/

# Database
*.db
*.sqlite

# Application specific
/backend/logs/
/backend/uploads/
/frontend/dist/
/frontend/.vite/
"""

    def _gen_readme(self, file_path, context):
        project_name = context.get('project_name', 'MERN App')
        description = context.get('description', 'A modern full-stack web application')
        
        return f"""# {project_name}

{description}

## 🚀 Features

- **Modern React Frontend** - Built with React 18, Vite, and Tailwind CSS
- **Node.js Backend** - RESTful API with Express.js
- **MongoDB Database** - NoSQL database with Mongoose ODM
- **Authentication** - JWT-based authentication system
- **Real-time Features** - Socket.IO for live updates
- **State Management** - Redux Toolkit for predictable state management
- **Responsive Design** - Mobile-first design with Tailwind CSS

## 📋 Tech Stack

### Frontend
- React 18
- Vite
- Tailwind CSS
- Redux Toolkit
- React Router v6
- Socket.IO Client
- Axios

### Backend
- Node.js
- Express.js
- MongoDB
- Mongoose
- JWT Authentication
- Socket.IO

## 🛠️ Installation

### Prerequisites
- Node.js (v18 or higher)
- MongoDB (v5 or higher)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd {project_name.lower().replace(' ', '-')}
   ```

2. **Install dependencies**
   ```bash
   # Install backend dependencies
   cd backend
   npm install

   # Install frontend dependencies
   cd ../frontend
   npm install
   ```

3. **Environment Setup**
   ```bash
   # Backend environment
   cd backend
   cp .env.example .env
   
   # Frontend environment
   cd ../frontend
   cp .env.example .env
   ```

## 🚀 Running the Application

### Development Mode

1. **Start the backend server**
   ```bash
   cd backend
   npm run dev
   ```

2. **Start the frontend development server**
   ```bash
   cd frontend
   npm run dev
   ```

### Using Docker

1. **Build and start all services**
   ```bash
   docker-compose up -d
   ```

## 📝 Environment Variables

### Backend (.env)
```env
NODE_ENV=development
PORT=5000
MONGODB_URI=mongodb://127.0.0.1:27017/mern_app
JWT_SECRET=your-super-secret-jwt-key
```

### Frontend (.env)
```env
VITE_API_URL=http://127.0.0.1:5000
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.
"""

    def _gen_api_docs(self, file_path, _):
        return """# API Documentation

## Base URL
```
Development: http://127.0.0.1:5000/api
```

## Authentication

Most endpoints require authentication. Include the JWT token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Endpoints

### Authentication

#### Register User
```http
POST /auth/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "SecurePassword123!"
}
```

#### Login User
```http
POST /auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "SecurePassword123!"
}
```

#### Get Profile
```http
GET /auth/profile
Authorization: Bearer <jwt-token>
```

## Response Format

All API responses follow this format:

```json
{
  "success": true,
  "message": "Operation completed successfully",
  "data": {},
  "timestamp": "2024-01-01T00:00:00.000Z"
}
```
"""

    def _gen_email_template(self, file_path, _):
        return """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Email Template</title>
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background-color: #4CAF50; color: white; padding: 10px; text-align: center; }
        .content { padding: 20px; background-color: #f9f9f9; }
        .footer { padding: 10px; text-align: center; font-size: 12px; color: #666; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{{APP_NAME}}</h1>
        </div>
        <div class="content">
            <h2>Hello {{USER_NAME}},</h2>
            <p>{{MESSAGE_CONTENT}}</p>
            <p>Thank you for using our service!</p>
        </div>
        <div class="footer">
            <p>&copy; 2024 {{APP_NAME}}. All rights reserved.</p>
        </div>
    </div>
</body>
</html>
"""

    def _gen_generic(self, file_path, _):
        if file_path.endswith("api.js"):
            return self._gen_api_service(file_path, _)
        elif file_path.endswith("postcss.config.js"):
            return """export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
};
"""
        elif file_path.endswith("index.html"):
            return """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>MERN App</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
"""
        return ""

    def _gen_socket_service(self, file_path, _):
        return """import { io } from 'socket.io-client';
import { getAuthToken } from './api';

class SocketService {
  constructor() {
    this.socket = null;
    this.isConnected = false;
    this.reconnectAttempts = 0;
    this.maxReconnectAttempts = 5;
  }

  connect() {
    const token = getAuthToken();
    
    this.socket = io(import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000', {
      auth: {
        token: token
      },
      transports: ['websocket', 'polling']
    });

    this.socket.on('connect', () => {
      console.log('🔌 Socket connected:', this.socket.id);
      this.isConnected = true;
      this.reconnectAttempts = 0;
    });

    this.socket.on('disconnect', (reason) => {
      console.log('🔌 Socket disconnected:', reason);
      this.isConnected = false;
      
      if (reason === 'io server disconnect') {
        // Server initiated disconnect, reconnect manually
        this.reconnect();
      }
    });

    this.socket.on('connect_error', (error) => {
      console.error('🔌 Socket connection error:', error);
      this.isConnected = false;
      this.reconnect();
    });

    // Handle authentication errors
    this.socket.on('auth_error', (error) => {
      console.error('🔌 Socket auth error:', error);
      this.disconnect();
    });

    return this.socket;
  }

  disconnect() {
    if (this.socket) {
      this.socket.disconnect();
      this.socket = null;
      this.isConnected = false;
    }
  }

  reconnect() {
    if (this.reconnectAttempts < this.maxReconnectAttempts) {
      this.reconnectAttempts++;
      console.log(`🔄 Attempting to reconnect (${this.reconnectAttempts}/${this.maxReconnectAttempts})...`);
      
      setTimeout(() => {
        this.connect();
      }, 1000 * this.reconnectAttempts);
    } else {
      console.error('🔌 Max reconnection attempts reached');
    }
  }

  emit(event, data) {
    if (this.isConnected) {
      this.socket.emit(event, data);
    } else {
      console.warn('🔌 Cannot emit event: Socket not connected');
    }
  }

  on(event, callback) {
    if (this.socket) {
      this.socket.on(event, callback);
    }
  }

  off(event, callback) {
    if (this.socket) {
      this.socket.off(event, callback);
    }
  }

  getSocket() {
    return this.socket;
  }

  isSocketConnected() {
    return this.isConnected;
  }
}

export default new SocketService();
"""

    def _gen_auth_service(self, file_path, _):
        return """import api, { setAuthToken } from './api';

class AuthService {
  // Register new user
  async register(userData) {
    try {
      const response = await api.post('/auth/register', userData);
      
      if (response.token) {
        setAuthToken(response.token);
      }
      
      return response;
    } catch (error) {
      throw new Error(error.message || 'Registration failed');
    }
  }

  // Login user
  async login(credentials) {
    try {
      const response = await api.post('/auth/login', credentials);
      
      if (response.token) {
        setAuthToken(response.token);
      }
      
      return response;
    } catch (error) {
      throw new Error(error.message || 'Login failed');
    }
  }

  // Logout user
  async logout() {
    try {
      await api.post('/auth/logout');
    } catch (error) {
      console.error('Logout error:', error);
    } finally {
      setAuthToken(null);
    }
  }

  // Get current user profile
  async getProfile() {
    try {
      const response = await api.get('/auth/profile');
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to get profile');
    }
  }

  // Update user profile
  async updateProfile(profileData) {
    try {
      const response = await api.put('/auth/profile', profileData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to update profile');
    }
  }

  // Change password
  async changePassword(passwordData) {
    try {
      const response = await api.put('/auth/change-password', passwordData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to change password');
    }
  }

  // Forgot password
  async forgotPassword(email) {
    try {
      const response = await api.post('/auth/forgot-password', { email });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to send reset email');
    }
  }

  // Reset password
  async resetPassword(token, password) {
    try {
      const response = await api.post('/auth/reset-password', { token, password });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to reset password');
    }
  }

  // Verify email
  async verifyEmail(token) {
    try {
      const response = await api.post('/auth/verify-email', { token });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to verify email');
    }
  }

  // Resend verification email
  async resendVerification() {
    try {
      const response = await api.post('/auth/resend-verification');
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to resend verification');
    }
  }

  // Check if user is authenticated
  isAuthenticated() {
    const token = localStorage.getItem('token');
    return !!token;
  }

  // Get stored user data
  getStoredUser() {
    const userData = localStorage.getItem('user');
    return userData ? JSON.parse(userData) : null;
  }

  // Store user data
  storeUser(userData) {
    localStorage.setItem('user', JSON.stringify(userData));
  }

  // Clear user data
  clearUser() {
    localStorage.removeItem('user');
    setAuthToken(null);
  }
}

export default new AuthService();
"""

    def _gen_payment_service(self, file_path, _):
        return """import api from './api';

class PaymentService {
  // Create payment intent
  async createPaymentIntent(paymentData) {
    try {
      const response = await api.post('/payments/create-intent', paymentData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to create payment intent');
    }
  }

  // Confirm payment
  async confirmPayment(paymentIntentId, paymentMethodId) {
    try {
      const response = await api.post('/payments/confirm', {
        paymentIntentId,
        paymentMethodId
      });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Payment confirmation failed');
    }
  }

  // Get payment status
  async getPaymentStatus(paymentIntentId) {
    try {
      const response = await api.get(`/payments/status/${paymentIntentId}`);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to get payment status');
    }
  }

  // Create subscription
  async createSubscription(subscriptionData) {
    try {
      const response = await api.post('/payments/subscription', subscriptionData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to create subscription');
    }
  }

  // Cancel subscription
  async cancelSubscription(subscriptionId) {
    try {
      const response = await api.delete(`/payments/subscription/${subscriptionId}`);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to cancel subscription');
    }
  }

  // Get payment methods
  async getPaymentMethods() {
    try {
      const response = await api.get('/payments/methods');
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to get payment methods');
    }
  }

  // Add payment method
  async addPaymentMethod(paymentMethodData) {
    try {
      const response = await api.post('/payments/methods', paymentMethodData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to add payment method');
    }
  }

  // Delete payment method
  async deletePaymentMethod(paymentMethodId) {
    try {
      const response = await api.delete(`/payments/methods/${paymentMethodId}`);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to delete payment method');
    }
  }

  // Get payment history
  async getPaymentHistory(filters = {}) {
    try {
      const response = await api.get('/payments/history', { params: filters });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to get payment history');
    }
  }

  // Process refund
  async processRefund(paymentId, refundData) {
    try {
      const response = await api.post(`/payments/${paymentId}/refund`, refundData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to process refund');
    }
  }
}

export default new PaymentService();
"""

    def _gen_email_service(self, file_path, _):
        return """import api from './api';

class EmailService {
  // Send verification email
  async sendVerificationEmail(email, userName, verificationToken) {
    try {
      const response = await api.post('/emails/send-verification', {
        to: email,
        template: 'verification',
        data: {
          userName,
          verificationToken,
          verificationUrl: `${window.location.origin}/verify-email?token=${verificationToken}`
        }
      });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to send verification email');
    }
  }

  // Send password reset email
  async sendPasswordResetEmail(email, userName, resetToken) {
    try {
      const response = await api.post('/emails/send-password-reset', {
        to: email,
        template: 'password-reset',
        data: {
          userName,
          resetToken,
          resetUrl: `${window.location.origin}/reset-password?token=${resetToken}`
        }
      });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to send password reset email');
    }
  }

  // Send welcome email
  async sendWelcomeEmail(email, userName) {
    try {
      const response = await api.post('/emails/send-welcome', {
        to: email,
        template: 'welcome',
        data: {
          userName,
          loginUrl: `${window.location.origin}/login`
        }
      });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to send welcome email');
    }
  }

  // Send custom email
  async sendCustomEmail(emailData) {
    try {
      const response = await api.post('/emails/send-custom', emailData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to send email');
    }
  }

  // Send bulk emails
  async sendBulkEmails(emails) {
    try {
      const response = await api.post('/emails/send-bulk', { emails });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to send bulk emails');
    }
  }

  // Get email templates
  async getEmailTemplates() {
    try {
      const response = await api.get('/emails/templates');
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to get email templates');
    }
  }

  // Update email template
  async updateEmailTemplate(templateId, templateData) {
    try {
      const response = await api.put(`/emails/templates/${templateId}`, templateData);
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to update email template');
    }
  }

  // Get email statistics
  async getEmailStats(dateRange = {}) {
    try {
      const response = await api.get('/emails/stats', { params: dateRange });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to get email statistics');
    }
  }

  // Unsubscribe from emails
  async unsubscribe(email, unsubscribeToken) {
    try {
      const response = await api.post('/emails/unsubscribe', {
        email,
        token: unsubscribeToken
      });
      return response;
    } catch (error) {
      throw new Error(error.message || 'Failed to unsubscribe');
    }
  }
}

export default new EmailService();
"""

    # --------------------------------------------------
    # UTILITY TEMPLATES
    # --------------------------------------------------

    def _gen_utils(self, file_path, _):
        return """// Constants
export const API_ENDPOINTS = {
  AUTH: {
    LOGIN: '/auth/login',
    REGISTER: '/auth/register',
    LOGOUT: '/auth/logout',
    PROFILE: '/auth/profile',
    FORGOT_PASSWORD: '/auth/forgot-password',
    RESET_PASSWORD: '/auth/reset-password',
    VERIFY_EMAIL: '/auth/verify-email',
    CHANGE_PASSWORD: '/auth/change-password'
  },
  USERS: '/users',
  PRODUCTS: '/products',
  ORDERS: '/orders'
};

// App Constants
export const APP_CONFIG = {
  APP_NAME: 'MERN App',
  VERSION: '1.0.0',
  API_TIMEOUT: 10000,
  PAGINATION: {
    DEFAULT_PAGE_SIZE: 10,
    MAX_PAGE_SIZE: 100
  },
  FILE_UPLOAD: {
    MAX_SIZE: 5 * 1024 * 1024, // 5MB
    ALLOWED_TYPES: ['image/jpeg', 'image/png', 'image/gif', 'application/pdf']
  }
};

// Local Storage Keys
export const STORAGE_KEYS = {
  TOKEN: 'token',
  USER: 'user',
  THEME: 'theme',
  LANGUAGE: 'language'
};

// HTTP Status Codes
export const HTTP_STATUS = {
  OK: 200,
  CREATED: 201,
  NO_CONTENT: 204,
  BAD_REQUEST: 400,
  UNAUTHORIZED: 401,
  FORBIDDEN: 403,
  NOT_FOUND: 404,
  UNPROCESSABLE_ENTITY: 422,
  INTERNAL_SERVER_ERROR: 500
};

// Validation Rules
export const VALIDATION_RULES = {
  EMAIL: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
  PASSWORD: /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$/,
  PHONE: /^[\+]?[1-9][\d]{0,15}$/,
  URL: /^https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)$/
};

// Colors
export const COLORS = {
  PRIMARY: '#3B82F6',
  SECONDARY: '#6B7280',
  SUCCESS: '#10B981',
  WARNING: '#F59E0B',
  ERROR: '#EF4444',
  INFO: '#3B82F6'
};

// Breakpoints (Tailwind CSS)
export const BREAKPOINTS = {
  SM: '640px',
  MD: '768px',
  LG: '1024px',
  XL: '1280px',
  '2XL': '1536px'
};
"""

    def _gen_validation(self, file_path, _):
        return """import { VALIDATION_RULES } from './constants';

// Form validation helpers
export const validateEmail = (email) => {
  if (!email) return 'Email is required';
  if (!VALIDATION_RULES.EMAIL.test(email)) return 'Invalid email format';
  return null;
};

export const validatePassword = (password) => {
  if (!password) return 'Password is required';
  if (password.length < 8) return 'Password must be at least 8 characters';
  if (!VALIDATION_RULES.PASSWORD.test(password)) {
    return 'Password must contain uppercase, lowercase, number and special character';
  }
  return null;
};

export const validateConfirmPassword = (password, confirmPassword) => {
  if (!confirmPassword) return 'Please confirm your password';
  if (password !== confirmPassword) return 'Passwords do not match';
  return null;
};

export const validateRequired = (value, fieldName) => {
  if (!value || (typeof value === 'string' && !value.trim())) {
    return `${fieldName} is required`;
  }
  return null;
};

export const validateMinLength = (value, minLength, fieldName) => {
  if (value && value.length < minLength) {
    return `${fieldName} must be at least ${minLength} characters`;
  }
  return null;
};

export const validateMaxLength = (value, maxLength, fieldName) => {
  if (value && value.length > maxLength) {
    return `${fieldName} must not exceed ${maxLength} characters`;
  }
  return null;
};

export const validatePhone = (phone) => {
  if (phone && !VALIDATION_RULES.PHONE.test(phone.replace(/\s/g, ''))) {
    return 'Invalid phone number format';
  }
  return null;
};

export const validateURL = (url) => {
  if (url && !VALIDATION_RULES.URL.test(url)) {
    return 'Invalid URL format';
  }
  return null;
};

// Generic form validator
export const validateForm = (formData, rules) => {
  const errors = {};
  
  Object.keys(rules).forEach(field => {
    const fieldRules = rules[field];
    const value = formData[field];
    
    for (const rule of fieldRules) {
      let error = null;
      
      switch (rule.type) {
        case 'required':
          error = validateRequired(value, rule.message || field);
          break;
        case 'email':
          error = validateEmail(value);
          break;
        case 'password':
          error = validatePassword(value);
          break;
        case 'confirmPassword':
          error = validateConfirmPassword(value, formData[rule.matchWith]);
          break;
        case 'minLength':
          error = validateMinLength(value, rule.value, rule.message || field);
          break;
        case 'maxLength':
          error = validateMaxLength(value, rule.value, rule.message || field);
          break;
        case 'phone':
          error = validatePhone(value);
          break;
        case 'url':
          error = validateURL(value);
          break;
        case 'custom':
          error = rule.validator(value, formData);
          break;
      }
      
      if (error) {
        errors[field] = error;
        break; // Stop on first error for this field
      }
    }
  });
  
  return {
    isValid: Object.keys(errors).length === 0,
    errors
  };
};

// Validation rules for common forms
export const LOGIN_VALIDATION_RULES = {
  email: [
    { type: 'required', message: 'Email is required' },
    { type: 'email', message: 'Invalid email format' }
  ],
  password: [
    { type: 'required', message: 'Password is required' }
  ]
};

export const REGISTER_VALIDATION_RULES = {
  name: [
    { type: 'required', message: 'Name is required' },
    { type: 'minLength', value: 2, message: 'Name must be at least 2 characters' }
  ],
  email: [
    { type: 'required', message: 'Email is required' },
    { type: 'email', message: 'Invalid email format' }
  ],
  password: [
    { type: 'required', message: 'Password is required' },
    { type: 'password', message: 'Password must meet security requirements' }
  ],
  confirmPassword: [
    { type: 'required', message: 'Please confirm your password' },
    { type: 'confirmPassword', matchWith: 'password', message: 'Passwords do not match' }
  ]
};

export const PROFILE_VALIDATION_RULES = {
  name: [
    { type: 'required', message: 'Name is required' },
    { type: 'minLength', value: 2, message: 'Name must be at least 2 characters' }
  ],
  email: [
    { type: 'required', message: 'Email is required' },
    { type: 'email', message: 'Invalid email format' }
  ],
  phone: [
    { type: 'phone', message: 'Invalid phone number format' }
  ]
};
"""

    def _gen_logger(self, file_path, _):
        return """const winston = require('winston');
const path = require('path');

// Define log levels
const levels = {
  error: 0,
  warn: 1,
  info: 2,
  http: 3,
  debug: 4,
} };

// Define colors for each level
const colors = {
  error: 'red',
  warn: 'yellow',
  info: 'green',
  http: 'magenta',
  debug: 'white',
};

// Tell winston that you want to link the colors
winston.addColors(colors);

// Define which level to log based on environment
const level = () => {
  const env = process.env.NODE_ENV || 'development';
  const isDevelopment = env === 'development';
  return isDevelopment ? 'debug' : 'warn';
};

// Define format for logs
const format = winston.format.combine(
  winston.format.timestamp({ format: 'YYYY-MM-DD HH:mm:ss:ms' }),
  winston.format.colorize({ all: true }),
  winston.format.printf(
    (info) => `${info.timestamp} ${info.level}: ${info.message}`,
  ),
);

// Define which transports the logger must use
const transports = [
  // Console transport
  new winston.transports.Console(),
  
  // File transport for errors
  new winston.transports.File({
    filename: path.join(__dirname, '../logs/error.log'),
    level: 'error',
    format: winston.format.combine(
      winston.format.timestamp(),
      winston.format.json()
    )
  }),
  
  // File transport for all logs
  new winston.transports.File({
    filename: path.join(__dirname, '../logs/combined.log'),
    format: winston.format.combine(
      winston.format.timestamp(),
      winston.format.json()
    )
  })
];

// Create the logger instance
const logger = winston.createLogger({
  level: level(),
  levels,
  format,
  transports,
  // Do not exit on handled exceptions
  exitOnError: false,
});

// Create a stream object with a 'write' function that will be used by morgan
logger.stream = {
  write: function(message) {
    // Use the 'info' log level so the output will be picked up by both transports
    logger.info(message.trim());
  },
};

// Helper functions for structured logging
logger.logRequest = (req, res, responseTime) => {
  const logData = {
    method: req.method,
    url: req.url,
    statusCode: res.statusCode,
    responseTime: `${responseTime}ms`,
    userAgent: req.get('User-Agent'),
    ip: req.ip || req.connection.remoteAddress,
    userId: req.user?.id || 'anonymous'
  };
  
  if (res.statusCode >= 400) {
    logger.warn('HTTP Request', logData);
  } else {
    logger.info('HTTP Request', logData);
  }
};

logger.logError = (error, req = null) => {
  const logData = {
    message: error.message,
    stack: error.stack,
    name: error.name
  };
  
  if (req) {
    logData.request = {
      method: req.method,
      url: req.url,
      headers: req.headers,
      body: req.body,
      params: req.params,
      query: req.query,
      userId: req.user?.id || 'anonymous'
    };
  }
  
  logger.error('Application Error', logData);
};

logger.logDatabase = (operation, collection, query, result) => {
  logger.debug('Database Operation', {
    operation,
    collection,
    query: JSON.stringify(query),
    resultCount: result?.length || (result ? 1 : 0),
    executionTime: result?.executionTime || 'unknown'
  });
};

logger.logAuth = (action, userId, details = {}) => {
  logger.info('Authentication Event', {
    action,
    userId,
    ...details
  });
};

logger.logBusiness = (event, data = {}) => {
  logger.info('Business Event', {
    event,
    timestamp: new Date().toISOString(),
    ...data
  });
};

module.exports = logger;
"""

    def _gen_response_utils(self, file_path, _):
        return """class ApiResponse {
  static success(data = null, message = 'Success', statusCode = 200, meta = null) {
    const response = {
      success: true,
      message,
      data,
      timestamp: new Date().toISOString()
    };
    
    if (meta) {
      response.meta = meta;
    }
    
    return response;
  }
  
  static error(message = 'Internal server error', statusCode = 500, errors = null, code = null) {
    const response = {
      success: false,
      message,
      timestamp: new Date().toISOString()
    };
    
    if (errors) {
      response.errors = errors;
    }
    
    if (code) {
      response.code = code;
    }
    
    return response;
  }
  
  static validationError(errors, message = 'Validation failed') {
    return this.error(message, 422, errors, 'VALIDATION_ERROR');
  }
  
  static notFound(message = 'Resource not found', resource = 'Resource') {
    return this.error(`${resource} not found`, 404, null, 'NOT_FOUND');
  }
  
  static unauthorized(message = 'Unauthorized access') {
    return this.error(message, 401, null, 'UNAUTHORIZED');
  }
  
  static forbidden(message = 'Access forbidden') {
    return this.error(message, 403, null, 'FORBIDDEN');
  }
  
  static conflict(message = 'Resource already exists') {
    return this.error(message, 409, null, 'CONFLICT');
  }
  
  static paginated(data, pagination, message = 'Data retrieved successfully') {
    const meta = {
      pagination: {
        page: pagination.page || 1,
        limit: pagination.limit || 10,
        total: pagination.total || 0,
        pages: pagination.pages || Math.ceil((pagination.total || 0) / (pagination.limit || 10))
      }
    };
    
    return this.success(data, message, 200, meta);
  }
  
  static created(data = null, message = 'Resource created successfully') {
    return this.success(data, message, 201);
  }
  
  static noContent(message = 'Resource deleted successfully') {
    return this.success(null, message, 204);
  }
}

// Express middleware for consistent response handling
const asyncHandler = (fn) => (req, res, next) => {
  Promise.resolve(fn(req, res, next)).catch(next);
};

// Custom error class
class ApiError extends Error {
  constructor(message, statusCode = 500, code = null, errors = null) {
    super(message);
    this.statusCode = statusCode;
    this.code = code;
    this.errors = errors;
    this.isOperational = true;
    
    Error.captureStackTrace(this, this.constructor);
  }
}

// Global error handling middleware
const globalErrorHandler = (err, req, res, next) => {
  let error = { ...err };
  error.message = err.message;
  
  // Log error
  console.error(err);
  
  // Mongoose bad ObjectId
  if (err.name === 'CastError') {
    const message = 'Resource not found';
    error = new ApiError(message, 404);
  }
  
  // Mongoose duplicate key
  if (err.code === 11000) {
    const message = 'Duplicate field value entered';
    error = new ApiError(message, 400);
  }
  
  // Mongoose validation error
  if (err.name === 'ValidationError') {
    const message = Object.values(err.errors).map(val => val.message).join(', ');
    error = new ApiError(message, 400, 'VALIDATION_ERROR');
  }
  
  // JWT errors
  if (err.name === 'JsonWebTokenError') {
    const message = 'Invalid token';
    error = new ApiError(message, 401);
  }
  
  if (err.name === 'TokenExpiredError') {
    const message = 'Token expired';
    error = new ApiError(message, 401);
  }
  
  res.status(error.statusCode || 500).json(
    ApiResponse.error(
      error.message,
      error.statusCode,
      error.errors,
      error.code
    )
  );
};

module.exports = {
  ApiResponse,
  asyncHandler,
  ApiError,
  globalErrorHandler
};
"""
        service_name = os.path.basename(file_path).replace('Service.js', '').lower()
        return f"""const mongoose = require('mongoose');

class {service_name.capitalize()}Service {{
  constructor() {{
    this.model = require('../models/{service_name.capitalize()}');
  }}

  // Create new {service_name}
  async create(data) {{
    try {{
      const {service_name} = new this.model(data);
      await {service_name}.save();
      return {service_name};
    }} catch (error) {{
      throw new Error(`Failed to create {service_name}: ${{error.message}}`);
    }}
  }}

  // Find all {service_name}s with pagination and filtering
  async findAll(options = {{}}) {{
    try {{
      const {{ 
        page = 1, 
        limit = 10, 
        sort = '-createdAt', 
        search, 
        ...filters 
      }} = options;
      
      const query = {{ isActive: true }};
      
      // Add search functionality
      if (search) {{
        query.$or = [
          {{ name: {{ $regex: search, $options: 'i' }} }},
          {{ description: {{ $regex: search, $options: 'i' }} }}
        ];
      }}
      
      // Add additional filters
      Object.keys(filters).forEach(key => {{
        if (filters[key] !== undefined) {{
          query[key] = filters[key];
        }}
      }});
      
      const skip = (page - 1) * limit;
      
      const [data, total] = await Promise.all([
        this.model.find(query)
          .sort(sort)
          .skip(skip)
          .limit(parseInt(limit)),
        this.model.countDocuments(query)
      ]);
      
      return {{
        data,
        pagination: {{
          page: parseInt(page),
          limit: parseInt(limit),
          total,
          pages: Math.ceil(total / limit)
        }}
      }};
    }} catch (error) {{
      throw new Error(`Failed to fetch {service_name}s: ${{error.message}}`);
    }}
  }}

  // Find {service_name} by ID
  async findById(id) {{
    try {{
      const {service_name} = await this.model.findById(id);
      if (!{service_name}) {{
        throw new Error('{service_name.capitalize()} not found');
      }}
      return {service_name};
    }} catch (error) {{
      if (error.name === 'CastError') {{
        throw new Error('Invalid ID format');
      }}
      throw new Error(`Failed to find {service_name}: ${{error.message}}`);
    }}
  }}

  // Update {service_name}
  async update(id, data) {{
    try {{
      const {service_name} = await this.model.findByIdAndUpdate(
        id,
        {{ $set: data, $inc: {{ version: 1 }} }},
        {{ new: true, runValidators: true }}
      );
      
      if (!{service_name}) {{
        throw new Error('{service_name.capitalize()} not found');
      }}
      
      return {service_name};
    }} catch (error) {{
      if (error.name === 'CastError') {{
        throw new Error('Invalid ID format');
      }}
      throw new Error(`Failed to update {service_name}: ${{error.message}}`);
    }}
  }}

  // Delete {service_name} (soft delete)
  async delete(id) {{
    try {{
      const {service_name} = await this.model.findById(id);
      if (!{service_name}) {{
        throw new Error('{service_name.capitalize()} not found');
      }}
      
      await {service_name}.softDelete();
      return {{ message: '{service_name.capitalize()} deleted successfully' }};
    }} catch (error) {{
      throw new Error(`Failed to delete {service_name}: ${{error.message}}`);
    }}
  }}

  // Bulk operations
  async bulkCreate(dataArray) {{
    try {{
      const results = await this.model.insertMany(dataArray);
      return results;
    }} catch (error) {{
      throw new Error(`Failed to create {service_name}s in bulk: ${{error.message}}`);
    }}
  }}

  async bulkUpdate(updates) {{
    try {{
      const bulkOps = updates.map(update => ({{
        updateOne: {{
          filter: {{ _id: update.id }},
          update: {{ $set: update.data, $inc: {{ version: 1 }} }}
        }}
      }}));
      
      const result = await this.model.bulkWrite(bulkOps);
      return result;
    }} catch (error) {{
      throw new Error(`Failed to update {service_name}s in bulk: ${{error.message}}`);
    }}
  }}
}}

module.exports = new {service_name.capitalize()}Service();
"""
        return """import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
"""

    # --------------------------------------------------
    # BACKEND TEMPLATES
    # --------------------------------------------------

    def _gen_express_server(self, *_):
        return """require('dotenv').config();
const express = require('express');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(express.json());

app.get('/health', (req, res) => {
  res.json({ status: 'OK' });
});

// Dynamic port selection to avoid conflicts
const findAvailablePort = (startPort = 5000) => {
  const net = require('net');
  
  const isPortAvailable = (port) => {
    return new Promise((resolve) => {
      const server = net.createServer();
      server.listen(port, (err) => {
        if (err) {
          resolve(false);
        } else {
          server.once('close', () => resolve(true));
          server.close();
        }
      });
      server.on('error', () => resolve(false));
    });
  };
  
  return new Promise(async (resolve) => {
    for (let port = startPort; port < startPort + 100; port++) {
      if (await isPortAvailable(port)) {
        resolve(port);
        return;
      }
    }
    resolve(startPort); // Fallback to original port
  });
};

// Start server with dynamic port
const startServer = async () => {
  const dynamicPort = await findAvailablePort(5000);
  const PORT = process.env.PORT || dynamicPort;
  
  app.listen(PORT, () => {
    console.log(`🚀 Server running on port ${PORT}`);
    console.log(`📝 Health check: http://127.0.0.1:${PORT}/health`);
    
    // Save port to file for frontend to use
    require('fs').writeFileSync('.port', PORT.toString());
  });
};

startServer().catch(console.error);
"""

    def _gen_express_controller(self, file_path, _):
        return """exports.getAll = async (req, res) => {
  try {
    res.json({ message: 'Success', data: [] });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
};
"""

    def _gen_express_route(self, *_):
        return """const router = require('express').Router();

router.get('/', (req, res) => {
  res.json({ message: 'Route working' });
});

module.exports = router;
"""

    def _gen_mongoose_model(self, file_path, context):
        name = os.path.basename(file_path).replace(".js", "")
        return f"""const mongoose = require('mongoose');

const {name}Schema = new mongoose.Schema({{
  name: {{ type: String, required: true }}
}}, {{ timestamps: true }});

module.exports = mongoose.model('{name}', {name}Schema);
"""

    def _gen_middleware(self, file_path, _):
        if "auth" in file_path:
            return """const jwt = require('jsonwebtoken');

module.exports = function(req, res, next) {
  const token = req.header('x-auth-token');
  
  if (!token) {
    return res.status(401).json({ error: 'No token, authorization denied' });
  }
  
  try {
    const decoded = jwt.verify(token, process.env.JWT_SECRET);
    req.user = decoded.user;
    next();
  } catch (err) {
    res.status(401).json({ error: 'Token is not valid' });
  }
};
"""
        return "// Middleware\nmodule.exports = (req, res, next) => next();\n"

    # --------------------------------------------------
    # CONFIG FILES
    # --------------------------------------------------

    def _gen_package_json(self, file_path, context):
        is_frontend = "frontend" in file_path
        name = context.get("project_name", "mern-app")
        project_type = context.get("project_type", "web_application")
        features = context.get("features", [])
        
        # Check if this is a complex project that might need advanced dependencies
        complex_indicators = ['redux', 'complex', 'advanced', 'real-time', 'chat', 'ecommerce', 'analytics', 'dashboard']
        has_complex_features = any(
            any(indicator in str(feature).lower() for indicator in complex_indicators)
            for feature in features
        )

        if is_frontend:
            # Start with essential dependencies
            base_dependencies = {
                "react": "^18.2.0",
                "react-dom": "^18.2.0",
                "react-router-dom": "^6.22.0"
            }
            
            # Add advanced dependencies only for complex projects
            if has_complex_features:
                base_dependencies.update({
                    "@reduxjs/toolkit": "^2.11.2",
                    "react-redux": "^9.2.0",
                    "axios": "^1.13.2",
                    "socket.io-client": "^4.8.1"
                })
            
            return json.dumps({
                "name": f"{name}-frontend",
                "private": True,
                "type": "module",
                "scripts": {
                    "dev": "vite",
                    "build": "vite build"
                },
                "dependencies": base_dependencies,
                "devDependencies": {
                    "vite": "^5.0.0",
                    "@vitejs/plugin-react": "^4.2.0",
                    "tailwindcss": "^3.4.0",
                    "autoprefixer": "^10.4.16",
                    "postcss": "^8.4.32"
                }
            }, indent=2)

        # Backend package.json
        return json.dumps({
            "name": f"{name}-backend",
            "scripts": {
                "start": "node server.js",
                "dev": "nodemon server.js"
            },
            "dependencies": {
                "express": "^4.18.2",
                "cors": "^2.8.5",
                "dotenv": "^16.4.0"
            },
            "devDependencies": {
                "nodemon": "^3.0.2"
            }
        }, indent=2)

    def _gen_vite_config(self, *_):
        return """import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    proxy: {
      '/api': 'http://127.0.0.1:5000'
    }
  }
});
"""

    def _gen_tailwind_config(self, *_):
        return """export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: { extend: {} },
  plugins: []
};
"""

    def _gen_env_file(self, *_):
        return """PORT=5000
NODE_ENV=development
"""

    def _gen_css(self, *_):
        return "@tailwind base;\n@tailwind components;\n@tailwind utilities;"

    def _gen_generic(self, file_path, _):
        if file_path.endswith("api.js"):
            return """import axios from 'axios';

const API_URL = '/api';

export const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

export default api;
"""
        elif file_path.endswith("postcss.config.js"):
            return """export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
};
"""
        elif file_path.endswith("index.html"):
            return """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>MERN App</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
"""
        return ""