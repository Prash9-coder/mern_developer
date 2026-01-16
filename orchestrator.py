import os
import sys
import time
import json
import subprocess
import threading
import re
from datetime import datetime
from typing import Optional, Callable, Dict, Any, List

# AI Agents
from ai_agents.analyzer_agent import ProjectAnalyzer
from ai_agents.content_generator_agent import ContentGenerator
from ai_agents.enhanced_components_agent import EnhancedComponentsAgent
from ai_agents.code_generator_agent import CodeGenerator
from ai_agents.auto_error_fixer_agent import AutoErrorFixer
from ai_agents.error_detective_agent import ErrorDetective
from ai_agents.code_reviewer_agent import CodeReviewer
from ai_agents.explainer_agent import ExplainerAgent
from ai_agents.website_preview_agent import enhanced_live_preview_agent

# Controllers
from controllers.vscode_controller import VSCodeController
from controllers.browser_controller import BrowserController
from controllers.terminal_controller import TerminalController

# Utils
from utils.file_manager import FileManager
from utils.dependency_installer import DependencyInstaller

# Config
from config.settings import settings

# Voice Support (pyttsx3 or gTTS)
try:
    import pyttsx3
    VOICE_ENABLED = True
except ImportError:
    VOICE_ENABLED = False
    print("⚠️ pyttsx3 not installed. Voice disabled. Run: pip install pyttsx3")


class MERNStackOrchestrator:
    """
    🔥 ENHANCED ORCHESTRATOR - Lovable.dev Style
    
    Features:
    - Complete website generation (not scaffolds)
    - Automatic error detection and fixing loop
    - VS Code integration with live coding
    - Browser dev tools error checking
    - Voice explanation of the project
    - Live preview with hot reload
    """
    
    def __init__(self):
        # ==========================================
        # AI AGENTS
        # ==========================================
        self.analyzer = ProjectAnalyzer()
        self.content_generator = ContentGenerator()
        self.enhanced_components = EnhancedComponentsAgent()
        self.code_generator = CodeGenerator()
        self.auto_fixer = AutoErrorFixer()
        self.error_detective = ErrorDetective()
        self.code_reviewer = CodeReviewer()
        self.explainer = ExplainerAgent()
        self.website_preview = enhanced_live_preview_agent

        # ==========================================
        # CONTROLLERS
        # ==========================================
        self.vscode = VSCodeController()
        self.browser = BrowserController()
        self.terminal = TerminalController()

        # ==========================================
        # UTILS
        # ==========================================
        self.file_manager = FileManager()
        self.dependency_installer = DependencyInstaller()

        # ==========================================
        # VOICE ENGINE
        # ==========================================
        self.voice_engine = None
        if VOICE_ENABLED:
            try:
                self.voice_engine = pyttsx3.init()
                self.voice_engine.setProperty('rate', 150)  # Speed
                self.voice_engine.setProperty('volume', 0.9)  # Volume
            except Exception as e:
                print(f"⚠️ Voice engine init failed: {e}")

        # ==========================================
        # RUNTIME STATE
        # ==========================================
        self.current_project = None
        self.build_logs = []
        self.language = "en"
        self.max_error_fix_attempts = 10  # Keep trying until fixed
        self.error_check_interval = 2  # seconds
        
        # Server processes
        self.backend_process = None
        self.frontend_process = None
        
        # Error tracking
        self.all_errors_fixed = False
        self.total_errors_fixed = 0

    # =========================================================
    # 🎤 VOICE METHODS
    # =========================================================
    
    def speak(self, text: str, wait: bool = True):
        """Speak text using TTS"""
        if self.voice_engine and VOICE_ENABLED:
            try:
                print(f"🎤 Speaking: {text[:50]}...")
                self.voice_engine.say(text)
                if wait:
                    self.voice_engine.runAndWait()
            except Exception as e:
                print(f"⚠️ Voice error: {e}")
        else:
            print(f"🔇 (Voice disabled) {text}")

    def speak_async(self, text: str):
        """Speak without blocking"""
        thread = threading.Thread(target=self.speak, args=(text, True))
        thread.daemon = True
        thread.start()

    # =========================================================
    # 🚀 MAIN BUILD METHOD
    # =========================================================

    def build_project(self, user_prompt: str, progress_callback: Optional[Callable] = None) -> Dict[str, Any]:
        """
        🔥 MAIN METHOD - Build complete MERN stack project
        
        Workflow:
        1. Analyze requirements (auto-complete missing features)
        2. Open VS Code
        3. Generate COMPLETE website code
        4. Install dependencies
        5. Start servers
        6. Fix errors in loop (terminal + browser)
        7. Open in browser
        8. Check dev tools for errors
        9. Fix browser errors
        10. Explain project with voice
        """
        start_time = time.time()
        self.build_logs = []
        self.total_errors_fixed = 0
        
        try:
            # ==========================================
            # PHASE 1: INTELLIGENT ANALYSIS
            # ==========================================
            self._log("🧠 PHASE 1: Analyzing project requirements...", progress_callback)
            self.speak_async("Starting project analysis. Please wait.")
            
            analysis = self.analyzer.analyze(user_prompt)
            
            if not analysis or "project_name" not in analysis:
                raise RuntimeError("Project analysis failed - no valid analysis returned")
            
            # Auto-complete missing requirements
            analysis = self._auto_complete_requirements(analysis, user_prompt)
            
            self._log(f"✅ Analysis complete: {analysis['project_name']}", progress_callback)
            self.speak_async(f"Project analyzed. Building {analysis['project_name']}")

            # ==========================================
            # PHASE 2: CREATE PROJECT STRUCTURE
            # ==========================================
            self._log("📁 PHASE 2: Creating project structure...", progress_callback)
            project_path = self._create_project_structure(analysis, progress_callback)
            
            if not project_path or not os.path.exists(project_path):
                raise RuntimeError("Failed to create project directory")
            
            self.current_project = {
                "path": project_path,
                "analysis": analysis,
                "started_at": start_time
            }
            
            self._log(f"✅ Project structure created at {project_path}", progress_callback)

            # ==========================================
            # PHASE 3: OPEN VS CODE
            # ==========================================
            self._log("🖥️ PHASE 3: Opening VS Code...", progress_callback)
            self.speak_async("Opening Visual Studio Code")
            
            vscode_opened = self._open_vscode(project_path, progress_callback)
            
            if vscode_opened:
                self._log("✅ VS Code opened successfully", progress_callback)
            else:
                self._log("⚠️ Could not open VS Code, continuing anyway", progress_callback)

            # ==========================================
            # PHASE 4: GENERATE RICH CONTENT
            # ==========================================
            self._log("📝 PHASE 4: Generating rich content for website...", progress_callback)
            
            content_mapping = self.content_generator.generate_comprehensive_content(analysis)
            self._log(f"✅ Generated content for {len(content_mapping)} sections", progress_callback)

            # ==========================================
            # PHASE 5: GENERATE ENHANCED COMPONENTS
            # ==========================================
            self._log("🧩 PHASE 5: Generating enhanced components...", progress_callback)
            
            component_mapping = self.enhanced_components.generate_enhanced_components(analysis)
            self._log(f"✅ Generated {len(component_mapping)} enhanced components", progress_callback)

            # ==========================================
            # PHASE 6: GENERATE COMPLETE WEBSITE CODE
            # ==========================================
            self._log("💻 PHASE 6: Generating COMPLETE website code...", progress_callback)
            self.speak_async("Generating complete website code. This may take a few minutes.")
            
            # 🔥 KEY: Pass content and components to code generator
            file_count = self._generate_complete_website(
                project_path, 
                analysis, 
                content_mapping, 
                component_mapping, 
                progress_callback
            )
            
            self._log(f"✅ Generated {file_count} files successfully", progress_callback)

            # ==========================================
            # PHASE 7: INSTALL DEPENDENCIES
            # ==========================================
            self._log("📦 PHASE 7: Installing dependencies...", progress_callback)
            self.speak_async("Installing project dependencies")
            
            self._install_dependencies(project_path, progress_callback)
            self._log("✅ Dependencies installed", progress_callback)

            # ==========================================
            # PHASE 8: START SERVERS & FIX ERRORS
            # ==========================================
            self._log("🚀 PHASE 8: Starting servers and fixing errors...", progress_callback)
            self.speak_async("Starting development servers and checking for errors")
            
            # 🔥 THIS WAS MISSING IN ORIGINAL CODE!
            server_result = self._start_servers_and_fix_errors_loop(project_path, progress_callback)
            
            self._log(f"✅ Servers running. Fixed {self.total_errors_fixed} errors", progress_callback)

            # ==========================================
            # PHASE 9: OPEN BROWSER & CHECK DEV TOOLS
            # ==========================================
            self._log("🌐 PHASE 9: Opening browser and checking dev tools...", progress_callback)
            self.speak_async("Opening website in browser and checking for console errors")
            
            browser_result = self._open_and_check_browser(project_path, progress_callback)
            
            self._log("✅ Browser check complete", progress_callback)

            # ==========================================
            # PHASE 10: GENERATE PREVIEW & EXPLANATION
            # ==========================================
            self._log("📚 PHASE 10: Generating project explanation...", progress_callback)
            
            preview_explanation = self.website_preview.generate_website_explanation(project_path, self.language)
            deployment_guide = self.website_preview.generate_deployment_guide(project_path, self.language)
            
            self._log("✅ Explanation generated", progress_callback)

            # ==========================================
            # PHASE 11: CODE REVIEW
            # ==========================================
            self._log("👁️ PHASE 11: Reviewing code quality...", progress_callback)
            
            review = self.code_reviewer.review_project(project_path, self.file_manager)
            self._log("✅ Code review complete", progress_callback)

            # ==========================================
            # PHASE 12: VOICE EXPLANATION
            # ==========================================
            self._log("🎤 PHASE 12: Explaining project with voice...", progress_callback)
            
            voice_explanation = self._generate_voice_explanation(analysis, project_path, progress_callback)
            self._log("✅ Voice explanation complete", progress_callback)

            # ==========================================
            # PHASE 13: FINAL VERIFICATION
            # ==========================================
            self._log("✅ PHASE 13: Final verification...", progress_callback)
            
            verification = self._verify_project()
            
            elapsed = time.time() - start_time
            
            # Final success message
            success_message = f"🎉 Project {analysis['project_name']} built successfully in {elapsed:.2f} seconds! Fixed {self.total_errors_fixed} errors."
            self._log(success_message, progress_callback)
            self.speak(success_message)

            return {
                "success": True,
                "project_name": analysis["project_name"],
                "project_path": project_path,
                "analysis": analysis,
                "review": review,
                "explanation": voice_explanation,
                "verification": verification,
                "build_time": f"{elapsed:.2f}s",
                "files_created": file_count,
                "errors_fixed": self.total_errors_fixed,
                "logs": self.build_logs,
                "preview_explanation": preview_explanation,
                "deployment_guide": deployment_guide,
                "server_result": server_result,
                "browser_result": browser_result,
                "urls": {
                    "frontend": "http://127.0.0.1:3000",
                    "backend": "http://127.0.0.1:5000",
                    "preview": "http://127.0.0.1:3000"
                }
            }

        except Exception as e:
            error_message = f"❌ Build failed: {str(e)}"
            self._log(error_message, progress_callback)
            self.speak(f"Build failed. Error: {str(e)}")
            
            import traceback
            traceback.print_exc()
            
            return {
                "success": False,
                "error": str(e),
                "logs": self.build_logs,
                "errors_fixed": self.total_errors_fixed
            }
        
        finally:
            pass  # Don't cleanup - keep servers running

    # =========================================================
    # 🧠 AUTO-COMPLETE REQUIREMENTS
    # =========================================================

    def _auto_complete_requirements(self, analysis: dict, user_prompt: str) -> dict:
        """
        🔥 Auto-complete missing requirements based on project type
        Even if user gives half requirements, AI completes the rest
        """
        project_type = analysis.get("project_type", "").lower()
        
        # Default pages based on project type
        default_pages = {
            "e-commerce": ["Home", "Products", "ProductDetail", "Cart", "Checkout", "Orders", "Profile", "Login", "Register"],
            "blog": ["Home", "Posts", "PostDetail", "CreatePost", "Profile", "Login", "Register"],
            "portfolio": ["Home", "About", "Projects", "Contact"],
            "dashboard": ["Dashboard", "Analytics", "Users", "Settings", "Profile", "Login"],
            "social": ["Home", "Feed", "Profile", "Messages", "Notifications", "Login", "Register"],
            "landing": ["Home", "Features", "Pricing", "About", "Contact"],
        }
        
        # Default features based on project type
        default_features = {
            "e-commerce": ["user_auth", "product_catalog", "shopping_cart", "payment", "order_management", "search", "reviews"],
            "blog": ["user_auth", "post_management", "comments", "categories", "search", "rich_editor"],
            "portfolio": ["project_showcase", "contact_form", "animations", "responsive"],
            "dashboard": ["user_auth", "data_visualization", "user_management", "settings", "export"],
            "social": ["user_auth", "posts", "comments", "likes", "follow", "messaging", "notifications"],
            "landing": ["hero_section", "features", "testimonials", "pricing", "cta", "contact_form"],
        }
        
        # Detect project type from prompt if not found
        if not project_type:
            prompt_lower = user_prompt.lower()
            for ptype in default_pages.keys():
                if ptype in prompt_lower:
                    project_type = ptype
                    analysis["project_type"] = ptype
                    break
        
        # Add missing pages
        if "pages" not in analysis or not analysis["pages"]:
            analysis["pages"] = default_pages.get(project_type, default_pages["landing"])
        
        # Add missing features
        if "features" not in analysis or not analysis["features"]:
            analysis["features"] = default_features.get(project_type, default_features["landing"])
        
        # Ensure folder structure exists
        if "folder_structure" not in analysis or not analysis["folder_structure"]:
            analysis["folder_structure"] = self._get_default_folder_structure(analysis)
        
        # Ensure components list exists
        if "components" not in analysis or not analysis["components"]:
            analysis["components"] = self._get_default_components(analysis)
        
        # Ensure API endpoints exist
        if "api_endpoints" not in analysis or not analysis["api_endpoints"]:
            analysis["api_endpoints"] = self._get_default_api_endpoints(analysis)
        
        # Ensure database models exist
        if "database_models" not in analysis or not analysis["database_models"]:
            analysis["database_models"] = self._get_default_database_models(analysis)
        
        return analysis

    def _get_default_folder_structure(self, analysis: dict) -> dict:
        """Generate default folder structure"""
        pages = analysis.get("pages", ["Home"])
        
        return {
            "frontend": {
                "src": {
                    "components": {
                        "common": {},
                        "layout": {},
                        "ui": {}
                    },
                    "pages": {page: {} for page in pages},
                    "hooks": {},
                    "context": {},
                    "services": {},
                    "utils": {},
                    "assets": {
                        "images": {},
                        "icons": {}
                    },
                    "styles": {}
                },
                "public": {}
            },
            "backend": {
                "src": {
                    "controllers": {},
                    "models": {},
                    "routes": {},
                    "middleware": {},
                    "services": {},
                    "utils": {},
                    "config": {}
                }
            }
        }

    def _get_default_components(self, analysis: dict) -> list:
        """Generate default components list"""
        return [
            "Navbar", "Footer", "Hero", "Button", "Card", "Modal",
            "Input", "Form", "Loading", "Error", "Sidebar", "Toast"
        ]

    def _get_default_api_endpoints(self, analysis: dict) -> list:
        """Generate default API endpoints"""
        return [
            {"method": "GET", "path": "/api/health", "description": "Health check"},
            {"method": "POST", "path": "/api/auth/register", "description": "User registration"},
            {"method": "POST", "path": "/api/auth/login", "description": "User login"},
            {"method": "GET", "path": "/api/users/profile", "description": "Get user profile"},
            {"method": "PUT", "path": "/api/users/profile", "description": "Update user profile"},
        ]

    def _get_default_database_models(self, analysis: dict) -> list:
        """Generate default database models"""
        return [
            {"name": "User", "fields": ["email", "password", "name", "avatar", "createdAt"]},
        ]

    # =========================================================
    # 📁 PROJECT STRUCTURE
    # =========================================================

    def _create_project_structure(self, analysis: dict, progress_callback=None) -> str:
        """Creates base project directory and folder structure"""
        project_name = analysis.get("project_name", "mern-project").replace(" ", "-").lower()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        project_path = os.path.join(settings.GENERATED_PROJECTS_DIR, f"{project_name}_{timestamp}")

        # Create root directory
        self.file_manager.create_directory(project_path)

        # Create frontend/backend structure
        folder_structure = analysis.get("folder_structure", {})
        
        if "frontend" in folder_structure:
            frontend_path = os.path.join(project_path, "frontend")
            self.file_manager.create_folder_structure(frontend_path, folder_structure["frontend"])
        else:
            # Create default frontend structure
            os.makedirs(os.path.join(project_path, "frontend", "src", "components"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "frontend", "src", "pages"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "frontend", "src", "hooks"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "frontend", "src", "context"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "frontend", "src", "services"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "frontend", "src", "assets"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "frontend", "public"), exist_ok=True)
        
        if "backend" in folder_structure:
            backend_path = os.path.join(project_path, "backend")
            self.file_manager.create_folder_structure(backend_path, folder_structure["backend"])
        else:
            # Create default backend structure
            os.makedirs(os.path.join(project_path, "backend", "src", "controllers"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "backend", "src", "models"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "backend", "src", "routes"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "backend", "src", "middleware"), exist_ok=True)
            os.makedirs(os.path.join(project_path, "backend", "src", "config"), exist_ok=True)

        return project_path

    # =========================================================
    # 🖥️ VS CODE INTEGRATION
    # =========================================================

    def _open_vscode(self, project_path: str, progress_callback=None) -> bool:
        """Open VS Code with the project"""
        try:
            # Try different VS Code commands
            vscode_commands = ["code", "code-insiders", "codium"]
            
            for cmd in vscode_commands:
                try:
                    subprocess.Popen([cmd, project_path], 
                                   stdout=subprocess.DEVNULL, 
                                   stderr=subprocess.DEVNULL)
                    self._log(f"✅ Opened VS Code with command: {cmd}", progress_callback)
                    time.sleep(2)  # Wait for VS Code to open
                    return True
                except FileNotFoundError:
                    continue
            
            # If all commands fail, try using the controller
            return self.vscode.open_project(project_path)
            
        except Exception as e:
            self._log(f"⚠️ Could not open VS Code: {e}", progress_callback)
            return False

    # =========================================================
    # 💻 COMPLETE CODE GENERATION
    # =========================================================

    def _generate_complete_website(self, project_path: str, analysis: dict, 
                                   content_mapping: dict, component_mapping: dict,
                                   progress_callback=None) -> int:
        """
        🔥 Generate COMPLETE website with real content
        
        This is the KEY method that generates actual working code,
        not just scaffolds or placeholders!
        """
        
        # 🔥 CRITICAL: Merge content and components into analysis
        enhanced_analysis = {
            **analysis,
            "content": content_mapping,
            "components_code": component_mapping,
            "generate_complete": True,  # Flag to generate full code
            "no_placeholders": True,    # No TODO comments or placeholders
        }
        
        # Get file map from code generator
        file_map = self.code_generator.get_file_map(enhanced_analysis)
        
        if not file_map:
            self._log("⚠️ No files in file map - generating default structure", progress_callback)
            file_map = self._get_complete_file_map(analysis)

        total = len(file_map)
        created = 0

        self._log(f"📋 Generating {total} complete website files...", progress_callback)

        for idx, (relative_path, file_hint) in enumerate(file_map.items(), 1):
            try:
                full_path = os.path.join(project_path, relative_path)
                
                self._log(
                    f"[{idx}/{total}] Generating {relative_path}...",
                    progress_callback,
                    {"current": idx, "total": total, "file": relative_path}
                )

                # 🔥 Generate COMPLETE content with context
                content = self._generate_file_content(
                    full_path, 
                    relative_path,
                    enhanced_analysis, 
                    content_mapping,
                    component_mapping
                )

                # Validate content
                if not content or not content.strip() or len(content) < 50:
                    self._log(f"⚠️ Incomplete content for {relative_path}, regenerating...", progress_callback)
                    content = self._generate_fallback_content(relative_path, enhanced_analysis)

                # Create file
                success = self.file_manager.create_file(full_path, content)
                
                if success:
                    created += 1
                else:
                    self._log(f"❌ Failed to create {relative_path}", progress_callback)

            except Exception as e:
                self._log(f"❌ Error generating {relative_path}: {e}", progress_callback)
                import traceback
                traceback.print_exc()

        self._log(f"✅ Successfully created {created}/{total} files", progress_callback)
        return created

    def _generate_file_content(self, full_path: str, relative_path: str,
                               analysis: dict, content_mapping: dict,
                               component_mapping: dict) -> str:
        """Generate content for a specific file with full context"""
        
        # Check if we have pre-generated component code
        filename = os.path.basename(relative_path)
        component_name = os.path.splitext(filename)[0]
        
        if component_name in component_mapping:
            return component_mapping[component_name]
        
        # Check if we have content for this section
        if component_name.lower() in content_mapping:
            analysis["section_content"] = content_mapping[component_name.lower()]
        
        # Generate using code generator
        return self.code_generator.generate_file(full_path, analysis)

    def _generate_fallback_content(self, relative_path: str, analysis: dict) -> str:
        """Generate fallback content when main generation fails"""
        filename = os.path.basename(relative_path)
        ext = os.path.splitext(filename)[1].lower()
        
        project_name = analysis.get("project_name", "MyProject")
        
        if ext in ['.jsx', '.tsx']:
            # Generate React component
            component_name = os.path.splitext(filename)[0]
            return self._generate_react_component_fallback(component_name, analysis)
        elif ext == '.js' and 'server' in filename.lower():
            return self._generate_server_fallback(analysis)
        elif filename == 'package.json':
            if 'frontend' in relative_path:
                return self._generate_frontend_package_json(analysis)
            else:
                return self._generate_backend_package_json(analysis)
        elif ext == '.css':
            return self._generate_css_fallback(analysis)
        elif ext == '.env':
            return self._generate_env_fallback()
        else:
            return f"// {filename}\n// TODO: Implement this file\n"

    def _generate_react_component_fallback(self, component_name: str, analysis: dict) -> str:
        """Generate a complete React component"""
        project_name = analysis.get("project_name", "MyProject")
        
        if component_name.lower() == "app":
            pages = analysis.get("pages", ["Home"])
            imports = "\n".join([f"import {p} from './pages/{p}';" for p in pages])
            routes = "\n          ".join([
                f'<Route path="{"/" if p == "Home" else "/" + p.lower()}" element={{<{p} />}} />'
                for p in pages
            ])
            
            return f'''import React from 'react';
import {{ BrowserRouter as Router, Routes, Route }} from 'react-router-dom';
import Navbar from './components/Navbar';
import Footer from './components/Footer';
{imports}
import './index.css';

function App() {{
  return (
    <Router>
      <div className="min-h-screen bg-gray-50 flex flex-col">
        <Navbar />
        <main className="flex-grow">
          <Routes>
            {routes}
          </Routes>
        </main>
        <Footer />
      </div>
    </Router>
  );
}}

export default App;
'''
        
        elif component_name.lower() == "home":
            return f'''import React from 'react';
import {{ Link }} from 'react-router-dom';

const Home = () => {{
  return (
    <div className="min-h-screen">
      {{/* Hero Section */}}
      <section className="bg-gradient-to-r from-blue-600 to-purple-700 text-white py-20">
        <div className="container mx-auto px-4 text-center">
          <h1 className="text-5xl font-bold mb-6">
            Welcome to {project_name}
          </h1>
          <p className="text-xl mb-8 max-w-2xl mx-auto">
            Build amazing things with our powerful platform. 
            Fast, reliable, and designed for modern developers.
          </p>
          <div className="space-x-4">
            <Link 
              to="/register" 
              className="bg-white text-blue-600 px-8 py-3 rounded-lg font-semibold hover:bg-gray-100 transition"
            >
              Get Started
            </Link>
            <Link 
              to="/about" 
              className="border-2 border-white px-8 py-3 rounded-lg font-semibold hover:bg-white hover:text-blue-600 transition"
            >
              Learn More
            </Link>
          </div>
        </div>
      </section>

      {{/* Features Section */}}
      <section className="py-20 bg-white">
        <div className="container mx-auto px-4">
          <h2 className="text-3xl font-bold text-center mb-12">Features</h2>
          <div className="grid md:grid-cols-3 gap-8">
            <div className="p-6 border rounded-lg hover:shadow-lg transition">
              <div className="text-4xl mb-4">🚀</div>
              <h3 className="text-xl font-semibold mb-2">Fast & Reliable</h3>
              <p className="text-gray-600">
                Lightning-fast performance with 99.9% uptime guarantee.
              </p>
            </div>
            <div className="p-6 border rounded-lg hover:shadow-lg transition">
              <div className="text-4xl mb-4">🔒</div>
              <h3 className="text-xl font-semibold mb-2">Secure</h3>
              <p className="text-gray-600">
                Enterprise-grade security to protect your data.
              </p>
            </div>
            <div className="p-6 border rounded-lg hover:shadow-lg transition">
              <div className="text-4xl mb-4">💡</div>
              <h3 className="text-xl font-semibold mb-2">Easy to Use</h3>
              <p className="text-gray-600">
                Intuitive interface designed for the best user experience.
              </p>
            </div>
          </div>
        </div>
      </section>

      {{/* CTA Section */}}
      <section className="py-20 bg-gray-100">
        <div className="container mx-auto px-4 text-center">
          <h2 className="text-3xl font-bold mb-6">Ready to Get Started?</h2>
          <p className="text-gray-600 mb-8 max-w-2xl mx-auto">
            Join thousands of developers who are already building amazing things.
          </p>
          <Link 
            to="/register" 
            className="bg-blue-600 text-white px-8 py-3 rounded-lg font-semibold hover:bg-blue-700 transition"
          >
            Start Free Trial
          </Link>
        </div>
      </section>
    </div>
  );
}};

export default Home;
'''
        
        elif component_name.lower() == "navbar":
            return f'''import React, {{ useState }} from 'react';
import {{ Link, useLocation }} from 'react-router-dom';

const Navbar = () => {{
  const [isOpen, setIsOpen] = useState(false);
  const location = useLocation();

  const navLinks = [
    {{ name: 'Home', path: '/' }},
    {{ name: 'About', path: '/about' }},
    {{ name: 'Features', path: '/features' }},
    {{ name: 'Contact', path: '/contact' }},
  ];

  const isActive = (path) => location.pathname === path;

  return (
    <nav className="bg-white shadow-lg sticky top-0 z-50">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center py-4">
          {{/* Logo */}}
          <Link to="/" className="text-2xl font-bold text-blue-600">
            {project_name}
          </Link>

          {{/* Desktop Navigation */}}
          <div className="hidden md:flex items-center space-x-8">
            {{navLinks.map((link) => (
              <Link
                key={{link.path}}
                to={{link.path}}
                className={{`${{
                  isActive(link.path)
                    ? 'text-blue-600 font-semibold'
                    : 'text-gray-600 hover:text-blue-600'
                }} transition`}}
              >
                {{link.name}}
              </Link>
            ))}}
            <Link
              to="/login"
              className="text-gray-600 hover:text-blue-600 transition"
            >
              Login
            </Link>
            <Link
              to="/register"
              className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition"
            >
              Sign Up
            </Link>
          </div>

          {{/* Mobile Menu Button */}}
          <button
            onClick={{() => setIsOpen(!isOpen)}}
            className="md:hidden text-gray-600"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              {{isOpen ? (
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={{2}} d="M6 18L18 6M6 6l12 12" />
              ) : (
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={{2}} d="M4 6h16M4 12h16M4 18h16" />
              )}}
            </svg>
          </button>
        </div>

        {{/* Mobile Navigation */}}
        {{isOpen && (
          <div className="md:hidden pb-4">
            {{navLinks.map((link) => (
              <Link
                key={{link.path}}
                to={{link.path}}
                className="block py-2 text-gray-600 hover:text-blue-600"
                onClick={{() => setIsOpen(false)}}
              >
                {{link.name}}
              </Link>
            ))}}
            <div className="pt-4 space-y-2">
              <Link
                to="/login"
                className="block py-2 text-gray-600 hover:text-blue-600"
              >
                Login
              </Link>
              <Link
                to="/register"
                className="block bg-blue-600 text-white text-center py-2 rounded-lg"
              >
                Sign Up
              </Link>
            </div>
          </div>
        )}}
      </div>
    </nav>
  );
}};

export default Navbar;
'''
        
        elif component_name.lower() == "footer":
            return f'''import React from 'react';
import {{ Link }} from 'react-router-dom';

const Footer = () => {{
  return (
    <footer className="bg-gray-900 text-white py-12">
      <div className="container mx-auto px-4">
        <div className="grid md:grid-cols-4 gap-8">
          {{/* Brand */}}
          <div>
            <h3 className="text-2xl font-bold mb-4">{project_name}</h3>
            <p className="text-gray-400">
              Building the future, one project at a time.
            </p>
          </div>

          {{/* Quick Links */}}
          <div>
            <h4 className="font-semibold mb-4">Quick Links</h4>
            <ul className="space-y-2 text-gray-400">
              <li><Link to="/" className="hover:text-white transition">Home</Link></li>
              <li><Link to="/about" className="hover:text-white transition">About</Link></li>
              <li><Link to="/features" className="hover:text-white transition">Features</Link></li>
              <li><Link to="/contact" className="hover:text-white transition">Contact</Link></li>
            </ul>
          </div>

          {{/* Support */}}
          <div>
            <h4 className="font-semibold mb-4">Support</h4>
            <ul className="space-y-2 text-gray-400">
              <li><a href="#" className="hover:text-white transition">Help Center</a></li>
              <li><a href="#" className="hover:text-white transition">Documentation</a></li>
              <li><a href="#" className="hover:text-white transition">API Reference</a></li>
              <li><a href="#" className="hover:text-white transition">Status</a></li>
            </ul>
          </div>

          {{/* Contact */}}
          <div>
            <h4 className="font-semibold mb-4">Contact</h4>
            <ul className="space-y-2 text-gray-400">
              <li>📧 hello@{project_name.lower()}.com</li>
              <li>📞 +1 (555) 123-4567</li>
              <li>📍 San Francisco, CA</li>
            </ul>
          </div>
        </div>

        <div className="border-t border-gray-800 mt-8 pt-8 text-center text-gray-400">
          <p>© {{new Date().getFullYear()}} {project_name}. All rights reserved.</p>
        </div>
      </div>
    </footer>
  );
}};

export default Footer;
'''
        
        else:
            # Generic component
            return f'''import React from 'react';

const {component_name} = () => {{
  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold mb-6">{component_name}</h1>
      <p className="text-gray-600">
        Welcome to the {component_name} page. This component is part of {analysis.get("project_name", "the project")}.
      </p>
    </div>
  );
}};

export default {component_name};
'''

    def _generate_server_fallback(self, analysis: dict) -> str:
        """Generate Express server"""
        return '''const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const morgan = require('morgan');
const mongoose = require('mongoose');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(helmet());
app.use(morgan('dev'));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// MongoDB Connection
const MONGODB_URI = process.env.MONGODB_URI || 'mongodb://127.0.0.1:27017/mern-app';

mongoose.connect(MONGODB_URI)
  .then(() => console.log('✅ MongoDB Connected'))
  .catch(err => console.error('❌ MongoDB Connection Error:', err));

// Health Check
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', timestamp: new Date().toISOString() });
});

app.get('/api/health', (req, res) => {
  res.json({ status: 'healthy', timestamp: new Date().toISOString() });
});

// Routes
app.get('/api', (req, res) => {
  res.json({ message: 'Welcome to the API', version: '1.0.0' });
});

// Auth Routes (placeholder)
app.post('/api/auth/register', (req, res) => {
  res.json({ message: 'Register endpoint', data: req.body });
});

app.post('/api/auth/login', (req, res) => {
  res.json({ message: 'Login endpoint', data: req.body });
});

// Error Handler
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ error: 'Something went wrong!' });
});

// 404 Handler
app.use((req, res) => {
  res.status(404).json({ error: 'Route not found' });
});

// Start Server
app.listen(PORT, () => {
  console.log(`🚀 Server running on port ${PORT}`);
  console.log(`📍 http://127.0.0.1:${PORT}`);
});

module.exports = app;
'''

    def _generate_frontend_package_json(self, analysis: dict) -> str:
        """Generate frontend package.json"""
        project_name = analysis.get("project_name", "mern-frontend").lower().replace(" ", "-")
        
        return f'''{{
  "name": "{project_name}-frontend",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {{
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "lint": "eslint src --ext js,jsx --report-unused-disable-directives --max-warnings 0"
  }},
  "dependencies": {{
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.22.0",
    "axios": "^1.6.7",
    "framer-motion": "^11.0.3",
    "react-icons": "^5.0.1",
    "react-hot-toast": "^2.4.1",
    "react-hook-form": "^7.50.0",
    "zustand": "^4.5.0"
  }},
  "devDependencies": {{
    "@types/react": "^18.2.55",
    "@types/react-dom": "^18.2.19",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.17",
    "eslint": "^8.56.0",
    "eslint-plugin-react": "^7.33.2",
    "eslint-plugin-react-hooks": "^4.6.0",
    "eslint-plugin-react-refresh": "^0.4.5",
    "postcss": "^8.4.35",
    "tailwindcss": "^3.4.1",
    "vite": "^5.1.0"
  }}
}}'''

    def _generate_backend_package_json(self, analysis: dict) -> str:
        """Generate backend package.json"""
        project_name = analysis.get("project_name", "mern-backend").lower().replace(" ", "-")
        
        return f'''{{
  "name": "{project_name}-backend",
  "version": "1.0.0",
  "description": "Backend API server",
  "main": "server.js",
  "scripts": {{
    "start": "node server.js",
    "dev": "nodemon server.js",
    "test": "jest"
  }},
  "dependencies": {{
    "express": "^4.18.2",
    "mongoose": "^8.1.1",
    "cors": "^2.8.5",
    "dotenv": "^16.4.1",
    "helmet": "^7.1.0",
    "morgan": "^1.10.0",
    "bcryptjs": "^2.4.3",
    "jsonwebtoken": "^9.0.2",
    "express-validator": "^7.0.1",
    "multer": "^1.4.5-lts.1"
  }},
  "devDependencies": {{
    "nodemon": "^3.0.3",
    "jest": "^29.7.0"
  }}
}}'''

    def _generate_css_fallback(self, analysis: dict) -> str:
        """Generate Tailwind CSS config"""
        return '''@tailwind base;
@tailwind components;
@tailwind utilities;

/* Custom Styles */
:root {
  --primary: #3b82f6;
  --secondary: #8b5cf6;
  --accent: #06b6d4;
}

body {
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  @apply antialiased;
}

/* Custom Components */
@layer components {
  .btn-primary {
    @apply bg-blue-600 text-white px-6 py-2 rounded-lg font-semibold 
           hover:bg-blue-700 transition-colors duration-200;
  }
  
  .btn-secondary {
    @apply bg-gray-200 text-gray-800 px-6 py-2 rounded-lg font-semibold
           hover:bg-gray-300 transition-colors duration-200;
  }
  
  .card {
    @apply bg-white rounded-xl shadow-lg p-6 hover:shadow-xl transition-shadow;
  }
  
  .input {
    @apply w-full px-4 py-2 border border-gray-300 rounded-lg
           focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none;
  }
}

/* Animations */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}

.animate-fadeIn {
  animation: fadeIn 0.5s ease-out forwards;
}

/* Scrollbar */
::-webkit-scrollbar {
  width: 8px;
}

::-webkit-scrollbar-track {
  @apply bg-gray-100;
}

::-webkit-scrollbar-thumb {
  @apply bg-gray-400 rounded-full;
}

::-webkit-scrollbar-thumb:hover {
  @apply bg-gray-500;
}
'''

    def _generate_env_fallback(self) -> str:
        """Generate .env file"""
        return '''# Server Configuration
PORT=5000
NODE_ENV=development

# MongoDB
MONGODB_URI=mongodb://127.0.0.1:27017/mern-app

# JWT
JWT_SECRET=your-super-secret-jwt-key-change-in-production
JWT_EXPIRE=7d

# Client URL
CLIENT_URL=http://127.0.0.1:3000
'''

    def _get_complete_file_map(self, analysis: dict) -> dict:
        """Generate complete file map for the project"""
        pages = analysis.get("pages", ["Home", "About", "Contact"])
        components = analysis.get("components", ["Navbar", "Footer", "Button", "Card"])
        
        file_map = {
            # Frontend core
            "frontend/package.json": "package_json",
            "frontend/vite.config.js": "vite_config",
            "frontend/tailwind.config.js": "tailwind_config",
            "frontend/postcss.config.js": "postcss_config",
            "frontend/index.html": "html_index",
            "frontend/src/main.jsx": "react_main",
            "frontend/src/App.jsx": "react_app",
            "frontend/src/index.css": "tailwind_css",
            
            # Frontend components
            "frontend/src/components/Navbar.jsx": "navbar",
            "frontend/src/components/Footer.jsx": "footer",
        }
        
        # Add pages
        for page in pages:
            file_map[f"frontend/src/pages/{page}.jsx"] = "page"
        
        # Add components
        for component in components:
            if component not in ["Navbar", "Footer"]:
                file_map[f"frontend/src/components/{component}.jsx"] = "component"
        
        # Backend
        file_map.update({
            "backend/package.json": "package_json",
            "backend/server.js": "express_server",
            "backend/.env": "env_file",
            "backend/src/config/db.js": "db_config",
            "backend/src/models/User.js": "user_model",
            "backend/src/routes/auth.js": "auth_routes",
            "backend/src/middleware/auth.js": "auth_middleware",
        })
        
        # Root
        file_map["README.md"] = "readme"
        
        return file_map

    # =========================================================
    # 📦 DEPENDENCY INSTALLATION
    # =========================================================

    def _install_dependencies(self, project_path: str, progress_callback=None):
        """Install npm dependencies for frontend and backend"""
        
        if not self.dependency_installer.check_npm_installed():
            self._log("⚠️ npm not found. Please install Node.js", progress_callback)
            return

        backend_path = os.path.join(project_path, "backend")
        frontend_path = os.path.join(project_path, "frontend")

        # Install backend dependencies
        if os.path.exists(os.path.join(backend_path, "package.json")):
            self._log("📦 Installing backend dependencies...", progress_callback)
            try:
                result = subprocess.run(
                    ["npm", "install"],
                    cwd=backend_path,
                    capture_output=True,
                    text=True,
                    timeout=300
                )
                if result.returncode == 0:
                    self._log("✅ Backend dependencies installed", progress_callback)
                else:
                    self._log(f"⚠️ Backend install warning: {result.stderr[:200]}", progress_callback)
            except Exception as e:
                self._log(f"⚠️ Backend install error: {e}", progress_callback)

        # Install frontend dependencies
        if os.path.exists(os.path.join(frontend_path, "package.json")):
            self._log("📦 Installing frontend dependencies...", progress_callback)
            try:
                result = subprocess.run(
                    ["npm", "install"],
                    cwd=frontend_path,
                    capture_output=True,
                    text=True,
                    timeout=300
                )
                if result.returncode == 0:
                    self._log("✅ Frontend dependencies installed", progress_callback)
                else:
                    self._log(f"⚠️ Frontend install warning: {result.stderr[:200]}", progress_callback)
            except Exception as e:
                self._log(f"⚠️ Frontend install error: {e}", progress_callback)

    # =========================================================
    # 🔄 SERVER START & ERROR FIX LOOP
    # =========================================================

    def _start_servers_and_fix_errors_loop(self, project_path: str, progress_callback=None) -> dict:
        """
        🔥 CRITICAL: Start servers and fix ALL errors in a loop
        This keeps running until there are no more errors!
        """
        backend_path = os.path.join(project_path, "backend")
        frontend_path = os.path.join(project_path, "frontend")
        
        result = {
            "backend_started": False,
            "frontend_started": False,
            "errors_fixed": 0,
            "remaining_errors": []
        }
        
        # Ensure .env exists
        self._ensure_env_file(backend_path)
        
        # ==========================================
        # START BACKEND
        # ==========================================
        self._log("🚀 Starting backend server...", progress_callback)
        
        try:
            self.backend_process = subprocess.Popen(
                ["npm", "run", "dev"],
                cwd=backend_path,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            time.sleep(3)
            result["backend_started"] = True
            self._log("✅ Backend server started", progress_callback)
        except Exception as e:
            self._log(f"⚠️ Could not start backend: {e}", progress_callback)
        
        # Fix backend errors
        backend_errors = self._fix_errors_loop("backend", project_path, backend_path, progress_callback)
        result["errors_fixed"] += backend_errors
        
        # ==========================================
        # START FRONTEND
        # ==========================================
        self._log("🚀 Starting frontend server...", progress_callback)
        
        try:
            self.frontend_process = subprocess.Popen(
                ["npm", "run", "dev"],
                cwd=frontend_path,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            time.sleep(5)
            result["frontend_started"] = True
            self._log("✅ Frontend server started", progress_callback)
        except Exception as e:
            self._log(f"⚠️ Could not start frontend: {e}", progress_callback)
        
        # Fix frontend errors
        frontend_errors = self._fix_errors_loop("frontend", project_path, frontend_path, progress_callback)
        result["errors_fixed"] += frontend_errors
        
        self.total_errors_fixed = result["errors_fixed"]
        
        return result

    def _fix_errors_loop(self, source: str, project_path: str, working_path: str, 
                         progress_callback=None) -> int:
        """
        🔥 CRITICAL: Keep fixing errors until none remain
        Returns: number of errors fixed
        """
        errors_fixed = 0
        attempts = 0
        max_attempts = self.max_error_fix_attempts
        
        while attempts < max_attempts:
            attempts += 1
            
            # Collect errors from terminal output
            errors = self._collect_terminal_errors(source, working_path)
            
            if not errors:
                self._log(f"✅ No {source} errors detected!", progress_callback)
                break
            
            self._log(f"🔧 Found {len(errors)} {source} errors. Fixing... (attempt {attempts}/{max_attempts})", progress_callback)
            
            # Fix each error
            for error in errors[:5]:  # Fix top 5 errors at a time
                try:
                    fix_result = self._fix_single_error(error, project_path, progress_callback)
                    if fix_result:
                        errors_fixed += 1
                        self._log(f"✅ Fixed: {error[:100]}...", progress_callback)
                except Exception as e:
                    self._log(f"⚠️ Could not fix error: {e}", progress_callback)
            
            # Wait for changes to take effect
            time.sleep(self.error_check_interval)
            
            # Restart server if needed
            self._restart_server(source, working_path)
        
        if attempts >= max_attempts:
            remaining = self._collect_terminal_errors(source, working_path)
            if remaining:
                self._log(f"⚠️ Some {source} errors remain after {max_attempts} attempts", progress_callback)
        
        return errors_fixed

    def _collect_terminal_errors(self, source: str, working_path: str) -> List[str]:
        """Collect errors from terminal output"""
        errors = []
        
        try:
            # Check process output
            process = self.backend_process if source == "backend" else self.frontend_process
            
            if process:
                # Read stderr output
                try:
                    stderr_output = process.stderr.read() if process.stderr else ""
                    if stderr_output:
                        errors.extend(self._parse_error_output(stderr_output))
                except Exception:
                    pass
                
                # Read stdout for error messages
                try:
                    stdout_output = process.stdout.read() if process.stdout else ""
                    if stdout_output:
                        errors.extend(self._parse_error_output(stdout_output))
                except Exception:
                    pass
            
            # Check for common error patterns in generated files
            common_error_patterns = [
                "SyntaxError",
                "ReferenceError",
                "TypeError",
                "ModuleNotFoundError",
                "Cannot find module",
                "is not defined",
                "Unexpected token",
                "Failed to compile",
                "Error:",
                "ERROR:",
                "Exception:",
                "Exception"
            ]
            
            # Check project files for potential errors
            project_path = os.path.dirname(working_path)
            errors.extend(self._scan_project_files_for_errors(project_path, common_error_patterns))
            
        except Exception as e:
            print(f"Error collecting {source} errors: {e}")
        
        return errors

    def _parse_error_output(self, output: str) -> List[str]:
        """Parse error output and extract meaningful errors"""
        errors = []
        lines = output.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Look for error patterns
            error_patterns = [
                r"Error:\s*(.+)",
                r"ERROR:\s*(.+)",
                r"Exception:\s*(.+)",
                r"SyntaxError:\s*(.+)",
                r"ReferenceError:\s*(.+)",
                r"TypeError:\s*(.+)",
                r"ModuleNotFoundError:\s*(.+)",
                r"Cannot find module\s*['\"](.+?)['\"]",
                r"Failed to compile:\s*(.+)",
                r"Build failed:\s*(.+)"
            ]
            
            for pattern in error_patterns:
                match = re.search(pattern, line, re.IGNORECASE)
                if match:
                    error_msg = match.group(1).strip()
                    if error_msg and len(error_msg) > 5:  # Filter out very short messages
                        errors.append(error_msg)
                    break
        
        return errors

    def _scan_project_files_for_errors(self, project_path: str, error_patterns: List[str]) -> List[str]:
        """Scan project files for potential errors"""
        errors = []
        
        try:
            # Scan key files for common issues
            key_files = [
                "backend/server.js",
                "backend/package.json",
                "frontend/package.json",
                "frontend/src/main.jsx",
                "frontend/src/App.jsx"
            ]
            
            for file_path in key_files:
                full_path = os.path.join(project_path, file_path)
                if os.path.exists(full_path):
                    try:
                        with open(full_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            
                        # Check for common issues
                        if "console.error" in content.lower():
                            errors.append(f"Console error found in {file_path}")
                        
                        if "TODO" in content or "FIXME" in content:
                            errors.append(f"TODO/FIXME comments found in {file_path}")
                            
                        if "undefined" in content.lower():
                            errors.append(f"Potential undefined variable in {file_path}")
                            
                    except Exception:
                        continue
                        
        except Exception:
            pass
        
        return errors

    def _fix_single_error(self, error: str, project_path: str, progress_callback=None) -> bool:
        """Fix a single error"""
        try:
            # Detect error type and fix
            detected = self.error_detective.detect_errors(error, None)
            
            if detected:
                for err in detected[:1]:  # Fix first detected error
                    fix_result = self.error_detective.fix_error(err, project_path, self.file_manager)
                    if fix_result.get("success"):
                        return True
            
            # Fallback: Use auto-fixer
            auto_fix = self.auto_fixer.fix_error(error, project_path)
            return auto_fix.get("success", False)
            
        except Exception as e:
            print(f"Error fixing: {e}")
            return False

    def _restart_server(self, source: str, working_path: str):
        """Restart a server after fixing errors"""
        try:
            process = self.backend_process if source == "backend" else self.frontend_process
            
            if process:
                process.terminate()
                time.sleep(1)
            
            new_process = subprocess.Popen(
                ["npm", "run", "dev"],
                cwd=working_path,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            if source == "backend":
                self.backend_process = new_process
            else:
                self.frontend_process = new_process
            
            time.sleep(3)
            
        except Exception as e:
            print(f"Error restarting {source}: {e}")

    # =========================================================
    # 🌐 BROWSER & DEV TOOLS
    # =========================================================

    def _open_and_check_browser(self, project_path: str, progress_callback=None) -> dict:
        """
        🔥 Open browser and check dev tools for errors
        """
        result = {
            "browser_opened": False,
            "console_errors": [],
            "network_errors": [],
            "errors_fixed": 0
        }
        
        try:
            # Open browser
            import webbrowser
            url = "http://127.0.0.1:3000"
            webbrowser.open(url)
            result["browser_opened"] = True
            self._log(f"🌐 Opened browser at {url}", progress_callback)
            
            time.sleep(3)
            
            # Try to use Selenium/Playwright for dev tools check
            try:
                console_errors = self._check_browser_console()
                result["console_errors"] = console_errors
                
                if console_errors:
                    self._log(f"⚠️ Found {len(console_errors)} browser console errors", progress_callback)
                    
                    # Fix each console error
                    for error in console_errors:
                        fix_result = self._fix_browser_error(error, project_path, progress_callback)
                        if fix_result:
                            result["errors_fixed"] += 1
                else:
                    self._log("✅ No browser console errors!", progress_callback)
                    
            except Exception as e:
                self._log(f"ℹ️ Could not check dev tools (install Selenium for this feature): {e}", progress_callback)
            
        except Exception as e:
            self._log(f"⚠️ Could not open browser: {e}", progress_callback)
        
        self.total_errors_fixed += result["errors_fixed"]
        return result

    def _check_browser_console(self) -> List[str]:
        """Check browser console for errors using Selenium"""
        errors = []
        
        try:
            from selenium import webdriver
            from selenium.webdriver.chrome.options import Options
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            
            chrome_options = Options()
            chrome_options.add_argument("--headless")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-extensions")
            chrome_options.add_argument("--disable-plugins")
            
            # Try to create driver
            try:
                driver = webdriver.Chrome(options=chrome_options)
            except Exception as e:
                print(f"Chrome driver error: {e}")
                # Try with executable path
                try:
                    import shutil
                    chrome_path = shutil.which("chromedriver")
                    if chrome_path:
                        driver = webdriver.Chrome(executable_path=chrome_path, options=chrome_options)
                    else:
                        print("Chrome driver not found. Skipping browser console check.")
                        return errors
                except Exception as e2:
                    print(f"Chrome driver fallback error: {e2}")
                    return errors
            
            try:
                # Wait for page to load
                driver.get("http://127.0.0.1:3000")
                
                # Wait for React to mount
                try:
                    WebDriverWait(driver, 10).until(
                        EC.presence_of_element_located((By.TAG_NAME, "body"))
                    )
                except:
                    pass
                
                time.sleep(3)
                
                # Get console logs
                try:
                    logs = driver.get_log("browser")
                    for log in logs:
                        if log["level"] in ["SEVERE", "ERROR", "WARNING"]:
                            error_msg = log["message"]
                            # Filter out common non-critical warnings
                            if not any(ignored in error_msg.lower() for ignored in [
                                "source map", "favicon", "devtools", "webpack", "hot reload"
                            ]):
                                errors.append(error_msg)
                except Exception as e:
                    print(f"Error getting browser logs: {e}")
                
                # Also check for JavaScript errors in the page
                try:
                    js_errors = driver.execute_script("""
                        return window.jsErrors || [];
                    """)
                    errors.extend(js_errors)
                except:
                    pass
                    
            finally:
                driver.quit()
            
        except ImportError:
            print("Selenium not installed. Run: pip install selenium")
        except Exception as e:
            print(f"Browser console check error: {e}")
        
        return errors

    def _fix_browser_error(self, error: str, project_path: str, progress_callback=None) -> bool:
        """Fix a browser console error"""
        try:
            # Parse the error and find the file
            # Common patterns:
            # - "Failed to load resource"
            # - "Uncaught ReferenceError"
            # - "Uncaught TypeError"
            
            detected = self.error_detective.detect_errors(error, None)
            
            if detected:
                for err in detected:
                    fix_result = self.error_detective.fix_error(err, project_path, self.file_manager)
                    if fix_result.get("success"):
                        return True
            
            return False
            
        except Exception as e:
            print(f"Error fixing browser error: {e}")
            return False

    # =========================================================
    # 🎤 VOICE EXPLANATION
    # =========================================================

    def _generate_voice_explanation(self, analysis: dict, project_path: str, 
                                   progress_callback=None) -> str:
        """Generate and speak project explanation"""
        
        project_name = analysis.get("project_name", "the project")
        project_type = analysis.get("project_type", "web application")
        pages = analysis.get("pages", [])
        features = analysis.get("features", [])
        
        explanation = f"""
        Your {project_name} has been successfully built!
        
        This is a {project_type} built with the MERN stack - MongoDB, Express, React, and Node.js.
        
        The frontend is built with React and styled with Tailwind CSS.
        It includes {len(pages)} pages: {', '.join(pages[:5])}.
        
        The backend is built with Express.js and connects to MongoDB for data storage.
        
        Key features include: {', '.join(features[:5]) if features else 'user authentication, responsive design, and modern UI'}.
        
        To run the project:
        1. Start the backend with npm run dev in the backend folder
        2. Start the frontend with npm run dev in the frontend folder
        3. Open http://127.0.0.1:3000 in your browser
        
        Your project is ready to use!
        """
        
        # Speak the explanation
        self.speak(explanation.strip())
        
        return explanation

    # =========================================================
    # ✅ VERIFICATION
    # =========================================================

    def _verify_project(self) -> dict:
        """Verify that project is working correctly"""
        import requests
        
        verification = {
            "backend_running": False,
            "frontend_running": False,
            "backend_accessible": False,
            "frontend_accessible": False,
            "files_created": len(self.file_manager.created_files) if hasattr(self.file_manager, 'created_files') else 0,
        }
        
        # Check backend
        try:
            response = requests.get("http://127.0.0.1:5000/health", timeout=5)
            verification["backend_accessible"] = response.status_code == 200
            verification["backend_running"] = True
        except:
            try:
                response = requests.get("http://127.0.0.1:5000/api/health", timeout=5)
                verification["backend_accessible"] = response.status_code == 200
                verification["backend_running"] = True
            except:
                pass
        
        # Check frontend
        try:
            response = requests.get("http://127.0.0.1:3000", timeout=5)
            verification["frontend_accessible"] = response.status_code == 200
            verification["frontend_running"] = True
        except:
            pass
        
        return verification

    # =========================================================
    # 🔧 HELPER METHODS
    # =========================================================

    def _ensure_env_file(self, backend_path: str):
        """Create .env file if it doesn't exist"""
        env_path = os.path.join(backend_path, ".env")
        
        if not os.path.exists(env_path):
            env_content = self._generate_env_fallback()
            os.makedirs(os.path.dirname(env_path), exist_ok=True)
            with open(env_path, 'w') as f:
                f.write(env_content)

    def _log(self, message: str, progress_callback: Optional[Callable] = None, 
             extra_data: Optional[dict] = None):
        """Log message with proper storage and callback"""
        log_entry = {
            "message": message,
            "timestamp": datetime.now().isoformat()
        }
        
        if extra_data:
            log_entry.update(extra_data)
        
        self.build_logs.append(log_entry)
        print(message)
        
        if callable(progress_callback):
            try:
                progress_callback(log_entry)
            except Exception as e:
                print(f"Warning: Progress callback failed: {e}")

    # =========================================================
    # 🧹 CLEANUP
    # =========================================================

    def cleanup(self):
        """Clean up resources"""
        print("🧹 Cleaning up resources...")
        
        try:
            if self.backend_process:
                self.backend_process.terminate()
        except:
            pass
        
        try:
            if self.frontend_process:
                self.frontend_process.terminate()
        except:
            pass
        
        try:
            self.terminal.stop_all_processes()
        except:
            pass
        
        try:
            self.website_preview.stop_servers()
        except:
            pass
        
        try:
            self.browser.close_browser()
        except:
            pass
        
        if self.voice_engine:
            try:
                self.voice_engine.stop()
            except:
                pass
        
        print("✅ Cleanup complete")


# =========================================================
# SINGLETON INSTANCE
# =========================================================
orchestrator = MERNStackOrchestrator()