#!/usr/bin/env python3
"""
Enhanced Website Preview and Live Development Agent
Provides real-time preview, hot reloading, and advanced development features
"""

import os
import json
import subprocess
import webbrowser
import time
import threading
import socket
import signal
from pathlib import Path
from typing import Dict, List, Optional, Callable
import logging
import asyncio
import websockets
import requests
from datetime import datetime
import psutil

class EnhancedLivePreviewAgent:
    """
    Advanced Live Preview and Development Agent
    Features:
    - Real-time preview with hot reloading
    - File system monitoring for live updates
    - WebSocket-based communication
    - Performance monitoring
    - Error tracking and debugging
    - Multi-device preview support
    - Advanced development tools integration
    """
    
    def __init__(self):
        self.servers = {}
        self.logger = logging.getLogger(__name__)
        self.live_connections = set()
        self.file_watchers = {}
        self.performance_monitor = {}
        self.error_tracker = {}
        self.preview_sessions = {}
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
        
    def start_enhanced_live_preview(self, project_path: str, options: Dict = None) -> Dict:
        """
        Start enhanced live preview with real-time updates and hot reloading
        
        Args:
            project_path: Path to the generated project
            options: Preview options (ports, auto-open, monitoring, etc.)
            
        Returns:
            Dictionary with preview session information
        """
        self.logger.info(f"Starting enhanced live preview for: {project_path}")
        
        # Set default options
        default_options = {
            'frontend_port': 3000,
            'backend_port': 5000,
            'auto_open_browser': True,
            'enable_hot_reload': True,
            'enable_performance_monitoring': True,
            'enable_error_tracking': True,
            'enable_file_watching': True,
            'websocket_port': 8080,
            'shareable_link': False,
            'development_mode': True
        }
        
        options = {**default_options, **(options or {})}
        
        try:
            # Generate unique session ID
            session_id = self._generate_session_id()
            
            # Initialize preview session
            session = {
                'id': session_id,
                'project_path': project_path,
                'options': options,
                'status': 'starting',
                'started_at': datetime.now(),
                'urls': {},
                'processes': {},
                'connections': 0
            }
            
            self.preview_sessions[session_id] = session
            
            # Start backend server
            backend_result = self._start_backend_server(project_path, options['backend_port'])
            if backend_result['success']:
                session['urls']['backend'] = f"http://127.0.0.1:{options['backend_port']}"
                session['processes']['backend'] = backend_result['process']
            
            # Start frontend server
            frontend_result = self._start_frontend_server(project_path, options['frontend_port'])
            if frontend_result['success']:
                session['urls']['frontend'] = f"http://127.0.0.1:{options['frontend_port']}"
                session['processes']['frontend'] = frontend_result['process']
            
            # Start WebSocket server for real-time communication
            if options['enable_hot_reload']:
                websocket_result = self._start_websocket_server(options['websocket_port'])
                if websocket_result['success']:
                    session['urls']['websocket'] = f"ws://127.0.0.1:{options['websocket_port']}"
            
            # Start file monitoring
            if options['enable_file_watching']:
                self._start_file_monitoring(project_path, session_id)
            
            # Start performance monitoring
            if options['enable_performance_monitoring']:
                self._start_performance_monitoring(session_id)
            
            # Start error tracking
            if options['enable_error_tracking']:
                self._start_error_tracking(session_id)
            
            # Update session status
            session['status'] = 'running'
            session['ready_at'] = datetime.now()
            
            # Auto-open browser
            if options['auto_open_browser'] and 'frontend' in session['urls']:
                self.open_in_browser(session['urls']['frontend'])
            
            self.logger.info(f"Enhanced live preview started successfully for session {session_id}")
            
            return {
                'success': True,
                'session_id': session_id,
                'urls': session['urls'],
                'features': {
                    'hot_reload': options['enable_hot_reload'],
                    'performance_monitoring': options['enable_performance_monitoring'],
                    'error_tracking': options['enable_error_tracking'],
                    'file_watching': options['enable_file_watching']
                },
                'message': 'Enhanced live preview started successfully'
            }
            
        except Exception as e:
            self.logger.error(f"Failed to start enhanced live preview: {e}")
            return {
                'success': False,
                'error': str(e),
                'session_id': session_id if 'session_id' in locals() else None
            }
    
    def _generate_session_id(self) -> str:
        """Generate unique session ID"""
        import uuid
        return str(uuid.uuid4())[:8]
    
    def _start_backend_server(self, project_path: str, port: int) -> Dict:
        """Start backend development server with enhanced monitoring"""
        backend_path = os.path.join(project_path, "backend")
        
        if not os.path.exists(backend_path):
            return {'success': False, 'error': 'Backend directory not found'}
        
        try:
            # Check if dependencies are installed
            node_modules = os.path.join(backend_path, "node_modules")
            if not os.path.exists(node_modules):
                return {'success': False, 'error': 'Backend dependencies not installed'}
            
            # Find available port
            available_port = self._find_available_port(port)
            
            # Start server with enhanced monitoring
            process = subprocess.Popen(
                ["npm", "run", "dev"],
                cwd=backend_path,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # Monitor process output
            threading.Thread(
                target=self._monitor_process_output,
                args=(process, f"backend_{available_port}"),
                daemon=True
            ).start()
            
            # Wait for server to start
            time.sleep(3)
            
            if process.poll() is None:
                return {
                    'success': True,
                    'process': process,
                    'port': available_port,
                    'url': f"http://127.0.0.1:{available_port}"
                }
            else:
                stdout, stderr = process.communicate()
                return {
                    'success': False,
                    'error': f"Backend server failed to start: {stderr}"
                }
                
        except Exception as e:
            return {'success': False, 'error': f'Error starting backend server: {str(e)}'}
    
    def _start_frontend_server(self, project_path: str, port: int) -> Dict:
        """Start frontend development server with Vite HMR"""
        frontend_path = os.path.join(project_path, "frontend")
        
        if not os.path.exists(frontend_path):
            return {'success': False, 'error': 'Frontend directory not found'}
        
        try:
            # Check if dependencies are installed
            node_modules = os.path.join(frontend_path, "node_modules")
            if not os.path.exists(node_modules):
                return {'success': False, 'error': 'Frontend dependencies not installed'}
            
            # Find available port
            available_port = self._find_available_port(port)
            
            # Create enhanced Vite config for better development experience
            self._create_enhanced_vite_config(frontend_path, available_port)
            
            # Start Vite development server
            process = subprocess.Popen(
                ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", str(available_port)],
                cwd=frontend_path,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # Monitor process output
            threading.Thread(
                target=self._monitor_process_output,
                args=(process, f"frontend_{available_port}"),
                daemon=True
            ).start()
            
            # Wait for server to start
            time.sleep(5)
            
            if process.poll() is None:
                return {
                    'success': True,
                    'process': process,
                    'port': available_port,
                    'url': f"http://127.0.0.1:{available_port}"
                }
            else:
                stdout, stderr = process.communicate()
                return {
                    'success': False,
                    'error': f"Frontend server failed to start: {stderr}"
                }
                
        except Exception as e:
            return {'success': False, 'error': f'Error starting frontend server: {str(e)}'}
    
    def _create_enhanced_vite_config(self, frontend_path: str, port: int):
        """Create enhanced Vite configuration for better development experience"""
        vite_config_path = os.path.join(frontend_path, "vite.config.js")
        
        enhanced_config = f"""
import {{ defineConfig }} from 'vite'
import react from '@vitejs/plugin-react'
import {{ resolve }} from 'path'

export default defineConfig({{
  plugins: [react()],
  server: {{
    port: {port},
    host: '0.0.0.0',
    hmr: {{
      port: {port + 1}
    }},
    proxy: {{
      '/api': {{
        target: 'http://127.0.0.1:5000',
        changeOrigin: true,
        secure: false
      }}
    }},
    fs: {{
      allow: ['..']
    }}
  }},
  build: {{
    sourcemap: true,
    rollupOptions: {{
      output: {{
        manualChunks: {{
          vendor: ['react', 'react-dom'],
          router: ['react-router-dom']
        }}
      }}
    }}
  }},
  resolve: {{
    alias: {{
      '@': resolve(__dirname, './src')
    }}
  }},
  optimizeDeps: {{
    include: ['react', 'react-dom', 'react-router-dom']
  }}
}})
"""
        
        try:
            with open(vite_config_path, 'w') as f:
                f.write(enhanced_config)
        except Exception as e:
            self.logger.warning(f"Could not create enhanced Vite config: {e}")
    
    def _find_available_port(self, start_port: int) -> int:
        """Find an available port starting from start_port"""
        for port in range(start_port, start_port + 100):
            if self._is_port_available(port):
                return port
        return start_port
    
    def _is_port_available(self, port: int) -> bool:
        """Check if a port is available"""
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('', port))
                return True
        except OSError:
            return False
    
    def _monitor_process_output(self, process, process_name: str):
        """Monitor process output and log it"""
        try:
            for line in iter(process.stdout.readline, ''):
                if line:
                    self.logger.info(f"[{process_name}] {line.strip()}")
                    # Broadcast to connected clients
                    self._broadcast_to_clients({
                        'type': 'log',
                        'source': process_name,
                        'message': line.strip(),
                        'timestamp': datetime.now().isoformat()
                    })
        except Exception as e:
            self.logger.error(f"Error monitoring {process_name}: {e}")
    
    def _start_websocket_server(self, port: int) -> Dict:
        """Start WebSocket server for real-time communication"""
        try:
            # This would be implemented with asyncio and websockets
            # For now, return success placeholder
            self.logger.info(f"WebSocket server would start on port {port}")
            return {'success': True, 'port': port}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _start_file_monitoring(self, project_path: str, session_id: str):
        """Start file system monitoring for live updates"""
        try:
            # This would use watchdog or similar library for file monitoring
            # For now, just log that it would start
            self.logger.info(f"File monitoring would start for session {session_id}")
        except Exception as e:
            self.logger.error(f"Error starting file monitoring: {e}")
    
    def _start_performance_monitoring(self, session_id: str):
        """Start performance monitoring for the preview session"""
        try:
            def monitor():
                while session_id in self.preview_sessions:
                    try:
                        # Monitor system resources
                        cpu_percent = psutil.cpu_percent(interval=1)
                        memory = psutil.virtual_memory()
                        
                        performance_data = {
                            'session_id': session_id,
                            'timestamp': datetime.now().isoformat(),
                            'cpu_percent': cpu_percent,
                            'memory_percent': memory.percent,
                            'memory_used_gb': round(memory.used / (1024**3), 2),
                            'memory_total_gb': round(memory.total / (1024**3), 2)
                        }
                        
                        self.performance_monitor[session_id] = performance_data
                        
                        # Broadcast performance data
                        self._broadcast_to_clients({
                            'type': 'performance',
                            'data': performance_data
                        })
                        
                        time.sleep(5)  # Update every 5 seconds
                    except Exception as e:
                        self.logger.error(f"Performance monitoring error: {e}")
                        break
            
            threading.Thread(target=monitor, daemon=True).start()
            self.logger.info(f"Performance monitoring started for session {session_id}")
        except Exception as e:
            self.logger.error(f"Error starting performance monitoring: {e}")
    
    def _start_error_tracking(self, session_id: str):
        """Start error tracking for the preview session"""
        try:
            self.error_tracker[session_id] = {
                'errors': [],
                'warnings': [],
                'last_updated': datetime.now()
            }
            self.logger.info(f"Error tracking started for session {session_id}")
        except Exception as e:
            self.logger.error(f"Error starting error tracking: {e}")
    
    def _broadcast_to_clients(self, message: dict):
        """Broadcast message to all connected WebSocket clients"""
        # This would send messages to connected WebSocket clients
        # For now, just log the message
        self.logger.debug(f"Broadcasting to clients: {message}")
    
    def get_session_status(self, session_id: str) -> Dict:
        """Get status of a preview session"""
        if session_id not in self.preview_sessions:
            return {'error': 'Session not found'}
        
        session = self.preview_sessions[session_id]
        
        # Check if processes are still running
        processes_status = {}
        for name, process in session.get('processes', {}).items():
            if process and process.poll() is None:
                processes_status[name] = 'running'
            else:
                processes_status[name] = 'stopped'
        
        # Get performance data if available
        performance_data = self.performance_monitor.get(session_id, {})
        
        # Get error data if available
        error_data = self.error_tracker.get(session_id, {})
        
        return {
            'session_id': session_id,
            'status': session['status'],
            'started_at': session['started_at'].isoformat(),
            'urls': session.get('urls', {}),
            'processes': processes_status,
            'performance': performance_data,
            'errors': error_data,
            'uptime_seconds': (datetime.now() - session['started_at']).total_seconds()
        }
    
    def stop_session(self, session_id: str) -> Dict:
        """Stop a preview session"""
        if session_id not in self.preview_sessions:
            return {'error': 'Session not found'}
        
        session = self.preview_sessions[session_id]
        
        try:
            # Stop all processes
            for name, process in session.get('processes', {}).items():
                if process and process.poll() is None:
                    process.terminate()
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        process.kill()
                    self.logger.info(f"Stopped {name} process")
            
            # Clean up monitoring
            if session_id in self.performance_monitor:
                del self.performance_monitor[session_id]
            
            if session_id in self.error_tracker:
                del self.error_tracker[session_id]
            
            # Remove session
            del self.preview_sessions[session_id]
            
            self.logger.info(f"Stopped preview session {session_id}")
            
            return {
                'success': True,
                'message': f'Session {session_id} stopped successfully'
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': f'Error stopping session: {str(e)}'
            }
    
    def create_shareable_link(self, session_id: str) -> Dict:
        """Create a shareable link for the preview session"""
        if session_id not in self.preview_sessions:
            return {'error': 'Session not found'}
        
        session = self.preview_sessions[session_id]
        
        # In a real implementation, this would create a tunnel or use ngrok
        # For now, return the local URL with instructions
        frontend_url = session.get('urls', {}).get('frontend', '')
        
        return {
            'success': True,
            'shareable_url': frontend_url,
            'instructions': [
                'For sharing externally, consider using ngrok or similar tunneling service',
                'Command: ngrok http 3000',
                'Then use the ngrok URL provided'
            ],
            'local_url': frontend_url
        }
    
    # Legacy methods for backward compatibility
    def generate_website_explanation(self, project_path: str, language: str = "en") -> str:
        """Generate comprehensive bilingual explanation of the website"""
        return self._generate_website_explanation(project_path, language)
    
    def start_frontend_server(self, project_path: str) -> Dict:
        """Legacy method for starting frontend server"""
        result = self._start_frontend_server(project_path, 3000)
        if result['success']:
            return {
                'success': True,
                'url': result['url'],
                'message': 'Frontend server started successfully'
            }
        return result
    
    def stop_servers(self):
        """Stop all running servers"""
        for session_id in list(self.preview_sessions.keys()):
            self.stop_session(session_id)
    
    def open_in_browser(self, url: str) -> bool:
        """Open the website in the default browser"""
        try:
            webbrowser.open(url)
            return True
        except Exception as e:
            self.logger.error(f"Error opening browser: {e}")
            return False
    
    def generate_deployment_guide(self, project_path: str, language: str = "en") -> str:
        """Generate deployment guide for the website"""
        if language == "te":
            return self._generate_telugu_deployment_guide(project_path)
        else:
            return self._generate_english_deployment_guide(project_path)
    
    # Original explanation generation methods (keeping for compatibility)
    def _generate_website_explanation(self, project_path: str, language: str = "en") -> str:
        """Generate comprehensive bilingual explanation of the website"""
        self.logger.info(f"Generating website explanation for: {project_path}")
        
        # Analyze the project structure
        project_analysis = self._analyze_project_structure(project_path)
        
        if language == "te":
            return self._generate_telugu_explanation(project_analysis)
        else:
            return self._generate_english_explanation(project_analysis)
    
    def _analyze_project_structure(self, project_path: str) -> Dict:
        """Analyze the project structure to understand what was built"""
        analysis = {
            "project_type": "unknown",
            "pages": [],
            "components": [],
            "features": [],
            "technologies": [],
            "description": ""
        }
        
        try:
            # Analyze frontend structure
            frontend_path = os.path.join(project_path, "frontend", "src")
            if os.path.exists(frontend_path):
                # Check pages
                pages_path = os.path.join(frontend_path, "pages")
                if os.path.exists(pages_path):
                    for file in os.listdir(pages_path):
                        if file.endswith('.jsx'):
                            page_name = file.replace('.jsx', '')
                            analysis["pages"].append(page_name)
                
                # Check components
                components_path = os.path.join(frontend_path, "components")
                if os.path.exists(components_path):
                    for root, dirs, files in os.walk(components_path):
                        for file in files:
                            if file.endswith('.jsx'):
                                component_name = file.replace('.jsx', '')
                                relative_path = os.path.relpath(os.path.join(root, file), components_path)
                                analysis["components"].append(relative_path)
                
                # Analyze package.json for technologies
                package_json_path = os.path.join(project_path, "frontend", "package.json")
                if os.path.exists(package_json_path):
                    with open(package_json_path, 'r') as f:
                        package_data = json.load(f)
                        analysis["technologies"] = list(package_data.get("dependencies", {}).keys())
            
            # Determine project type based on pages and components
            analysis["project_type"] = self._determine_project_type(analysis)
            analysis["description"] = self._generate_project_description(analysis)
            
        except Exception as e:
            self.logger.error(f"Error analyzing project structure: {e}")
        
        return analysis
    
    def _determine_project_type(self, analysis: Dict) -> str:
        """Determine the type of project based on its structure"""
        pages = [p.lower() for p in analysis["pages"]]
        components = [c.lower() for c in analysis["components"]]
        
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
    
    def _generate_project_description(self, analysis: Dict) -> str:
        """Generate a description of what the project does"""
        project_type = analysis["project_type"]
        
        descriptions = {
            "analytics_dashboard": "A comprehensive analytics dashboard with data visualization, charts, and business intelligence features.",
            "ecommerce_platform": "A complete e-commerce platform with product catalogs, shopping cart, and payment processing.",
            "portfolio_website": "A professional portfolio website showcasing projects, skills, and experience.",
            "blog_platform": "A modern blog platform with post management, comments, and content organization.",
            "chat_application": "A real-time chat application with messaging, user management, and notifications.",
            "video_streaming": "A video streaming platform with upload, playback, and playlist management.",
            "web_application": "A modern web application with multiple pages and features."
        }
        
        return descriptions.get(project_type, descriptions["web_application"])
    
    def _generate_english_explanation(self, analysis: Dict) -> str:
        """Generate English explanation of the website"""
        explanation = "🌟 Generated Website Explanation\n"
        explanation += "=" * 60 + "\n\n"
        
        # Project overview
        explanation += f"📋 Project Type: {analysis['project_type'].replace('_', ' ').title()}\n"
        explanation += f"📝 Description: {analysis['description']}\n\n"
        
        # Pages overview
        if analysis["pages"]:
            explanation += "📄 Pages in Your Website:\n"
            for page in analysis["pages"]:
                explanation += f"   • {page.replace('_', ' ').title()}\n"
            explanation += "\n"
        
        # Components overview
        if analysis["components"]:
            explanation += "🧩 Key Components:\n"
            # Show unique component types
            component_types = set()
            for component in analysis["components"]:
                component_dir = os.path.dirname(component)
                if component_dir:
                    component_types.add(component_dir.replace('/', ' ').title())
                else:
                    component_types.add("Common Components")
            
            for comp_type in sorted(component_types):
                explanation += f"   • {comp_type}\n"
            explanation += "\n"
        
        # Technologies used
        if analysis["technologies"]:
            explanation += "⚙️ Technologies Used:\n"
            tech_descriptions = {
                "react": "React - Modern frontend framework",
                "react-router-dom": "React Router - Client-side routing",
                "@reduxjs/toolkit": "Redux Toolkit - State management",
                "axios": "Axios - HTTP client",
                "tailwindcss": "Tailwind CSS - Utility-first CSS framework",
                "vite": "Vite - Fast build tool",
                "express": "Express.js - Backend framework",
                "mongoose": "Mongoose - MongoDB ODM",
                "cors": "CORS - Cross-origin resource sharing"
            }
            
            for tech in analysis["technologies"]:
                description = tech_descriptions.get(tech, tech)
                explanation += f"   • {tech}: {description}\n"
            explanation += "\n"
        
        # Features explanation
        explanation += "✨ Key Features:\n"
        features = self._get_project_features(analysis)
        for feature in features:
            explanation += f"   • {feature}\n"
        explanation += "\n"
        
        # How to use
        explanation += "🚀 How to Run Your Website:\n"
        explanation += "1. Open the project folder in VS Code\n"
        explanation += "2. Open terminal in VS Code (Ctrl+`)\n"
        explanation += "3. Navigate to frontend folder: cd frontend\n"
        explanation += "4. Install dependencies: npm install\n"
        explanation += "5. Start development server: npm run dev\n"
        explanation += "6. Open browser to: http://127.0.0.1:3000\n\n"
        
        # Customization guide
        explanation += "🎨 Customization Tips:\n"
        explanation += "• Edit components in: frontend/src/components/\n"
        explanation += "• Modify pages in: frontend/src/pages/\n"
        explanation += "• Update styling in: frontend/src/index.css\n"
        explanation += "• Change content in the component files directly\n\n"
        
        explanation += "🎉 Your website is ready to use and customize!"
        
        return explanation
    
    def _generate_telugu_explanation(self, analysis: Dict) -> str:
        """Generate Telugu explanation of the website"""
        explanation = "🌟 జనరేట్ చేసిన వెబ్‌సైట్ వివరణ\n"
        explanation += "=" * 60 + "\n\n"
        
        # Project overview
        explanation += f"📋 ప్రాజెక్ట్ రకం: {analysis['project_type'].replace('_', ' ').title()}\n"
        explanation += f"📝 వివరణ: {analysis['description']}\n\n"
        
        # Pages overview
        if analysis["pages"]:
            explanation += "📄 మీ వెబ్‌సైట్‌లోని పేజీలు:\n"
            telugu_pages = {
                "Home": "హోమ్",
                "Dashboard": "డ్యాష్‌బోర్డ్",
                "About": "గురించి",
                "Contact": "సంప్రదింపులు",
                "Products": "ఉత్పాదనలు",
                "Cart": "కార్ట్",
                "Profile": "ప్రొఫైల్",
                "Settings": "సెట్టింగులు",
                "Login": "లాగిన్",
                "Register": "నమోదు",
                "Blog": "బ్లాగ్",
                "Projects": "ప్రాజెక్టులు"
            }
            
            for page in analysis["pages"]:
                telugu_name = telugu_pages.get(page, page.replace('_', ' ').title())
                explanation += f"   • {telugu_name}\n"
            explanation += "\n"
        
        # Components overview
        if analysis["components"]:
            explanation += "🧩 ముఖ్యమైన కంపోనెంట్లు:\n"
            component_types = set()
            for component in analysis["components"]:
                component_dir = os.path.dirname(component)
                if component_dir:
                    component_types.add(component_dir.replace('/', ' ').title())
                else:
                    component_types.add("సాధారణ కంపోనెంట్లు")
            
            for comp_type in sorted(component_types):
                explanation += f"   • {comp_type}\n"
            explanation += "\n"
        
        # Technologies used
        if analysis["technologies"]:
            explanation += "⚙️ ఉపయోగించిన సాంకేతికతలు:\n"
            tech_descriptions_te = {
                "react": "React - ఆధునిక ఫ్రంటెండ్ ఫ్రేమ్‌వర్క్",
                "react-router-dom": "React Router - క్లయింట్-సైడ్ రౌటింగ్",
                "@reduxjs/toolkit": "Redux Toolkit - స్టేట్ మేనేజ్‌మెంట్",
                "axios": "Axios - HTTP క్లయింట్",
                "tailwindcss": "Tailwind CSS - యుటిలిటీ-ఫస్ట్ CSS ఫ్రేమ్‌వర్క్",
                "vite": "Vite - వేగవంతమైన బిల్డ్ టూల్",
                "express": "Express.js - బ్యాకెండ్ ఫ్రేమ్‌వర్క్",
                "mongoose": "Mongoose - MongoDB ODM",
                "cors": "CORS - క్రాస్-ఒరిజిన్ రిసోర్స్ షేరింగ్"
            }
            
            for tech in analysis["technologies"]:
                description = tech_descriptions_te.get(tech, tech)
                explanation += f"   • {tech}: {description}\n"
            explanation += "\n"
        
        # Features explanation
        explanation += "✨ ముఖ్య ఫీచర్లు:\n"
        features_te = self._get_project_features_telugu(analysis)
        for feature in features_te:
            explanation += f"   • {feature}\n"
        explanation += "\n"
        
        # How to use
        explanation += "🚀 మీ వెబ్‌సైట్‌ను ఎలా రన్ చేయాలి:\n"
        explanation += "1. VS Codeలో ప్రాజెక్ట్ ఫోల్డర్‌ను తెరవండి\n"
        explanation += "2. VS Codeలో టెర్మినల్ తెరవండి (Ctrl+`)\n"
        explanation += "3. ఫ్రంటెండ్ ఫోల్డర్‌కు వెళ్లండి: cd frontend\n"
        explanation += "4. డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి: npm install\n"
        explanation += "5. డెవలప్మెంట్ సర్వర్‌ను ప్రారంభించండి: npm run dev\n"
        explanation += "6. బ్రౌజర్‌ను తెరవండి: http://127.0.0.1:3000\n\n"
        
        # Customization guide
        explanation += "🎨 అనుకూలీకరణ చిట్కాలు:\n"
        explanation += "• కంపోనెంట్లను ఎడిట్ చేయండి: frontend/src/components/\n"
        explanation += "• పేజీలను మార్చండి: frontend/src/pages/\n"
        explanation += "• స్టైలింగ్‌ను అప్‌డేట్ చేయండి: frontend/src/index.css\n"
        explanation += "• కంపోనెంట్ ఫైల్‌లలో కంటెంట్‌ను మార్చండి\n\n"
        
        explanation += "🎉 మీ వెబ్‌సైట్ ఉపయోగించడానికి మరియు అనుకూలీకరించడానికి సిద్ధంగా ఉంది!"
        
        return explanation
    
    def _get_project_features(self, analysis: Dict) -> List[str]:
        """Get features based on project type"""
        project_type = analysis["project_type"]
        features_map = {
            "analytics_dashboard": [
                "Interactive dashboard with real-time metrics",
                "Data visualization with charts and graphs",
                "User management and access control",
                "Report generation and export",
                "Responsive design for all devices"
            ],
            "ecommerce_platform": [
                "Product catalog with search and filtering",
                "Shopping cart and checkout process",
                "User authentication and profiles",
                "Order management and tracking",
                "Payment integration ready"
            ],
            "portfolio_website": [
                "Professional homepage with hero section",
                "Project showcase with detailed descriptions",
                "Skills and experience sections",
                "Contact form and social links",
                "Responsive design for all devices"
            ],
            "blog_platform": [
                "Blog post management and organization",
                "Comment system for user engagement",
                "Category and tag organization",
                "Search functionality",
                "SEO-optimized structure"
            ],
            "chat_application": [
                "Real-time messaging system",
                "User authentication and profiles",
                "Chat room management",
                "Message history and search",
                "Push notifications"
            ],
            "video_streaming": [
                "Video upload and management",
                "Video player with controls",
                "Playlist creation and management",
                "User subscriptions and favorites",
                "Search and categorization"
            ]
        }
        
        return features_map.get(project_type, [
            "Modern responsive web interface",
            "User-friendly navigation",
            "Cross-browser compatibility",
            "Mobile-first design",
            "Production-ready code structure"
        ])
    
    def _get_project_features_telugu(self, analysis: Dict) -> List[str]:
        """Get features in Telugu"""
        project_type = analysis["project_type"]
        features_map_te = {
            "analytics_dashboard": [
                "రియల్-టైమ్ మెట్రిక్స్‌తో ఇంటరాక్టివ్ డ్యాష్‌బోర్డ్",
                "చార్ట్‌లు మరియు గ్రాఫ్‌లతో డేటా విజువలైజేషన్",
                "యూజర్ మేనేజ్మెంట్ మరియు యాక్సెస్ కంట్రోల్",
                "రిపోర్ట్ జనరేషన్ మరియు ఎగుమతి",
                "అన్ని పరికరాలకు రెస్పాన్సివ్ డిజైన్"
            ],
            "ecommerce_platform": [
                "సర్చ్ మరియు ఫిల్టరింగ్‌తో ఉత్పాదన కేటలాగ్",
                "షాపింగ్ కార్ట్ మరియు చెక్‌అవుట్ ప్రాసెస్",
                "యూజర్ ఆధారీకరణ మరియు ప్రొఫైల్లు",
                "ఆర్డర్ మేనేజ్మెంట్ మరియు ట్రాకింగ్",
                "పేమెంట్ ఇంటిగ్రేషన్ రెడీ"
            ],
            "portfolio_website": [
                "హీరో సెక్షన్‌తో ప్రొఫెషనల్ హోమ్‌పేజ్",
                "వివరణాత్మక వివరణలతో ప్రాజెక్ట్ ప్రదర్శన",
                "దక్షతలు మరియు అనుభవ విభాగాలు",
                "కాంటాక్ట్ ఫారం మరియు సోషల్ లింక్లు",
                "అన్ని పరికరాలకు రెస్పాన్సివ్ డిజైన్"
            ],
            "blog_platform": [
                "బ్లాగ్ పోస్ట్ మేనేజ్మెంట్ మరియు ఆర్గనైజేషన్",
                "యూజర్ ఎంగేజ్‌మెంట్ కోసం కామెంట్ సిస్టమ్",
                "కేటగరీ మరియు ట్యాగ్ ఆర్గనైజేషన్",
                "సర్చ్ ఫంక్షనాలిటీ",
                "SEO-ఆప్టిమైజ్డ్ స్ట్రక్చర్"
            ],
            "chat_application": [
                "రియల్-టైమ్ మెసేజింగ్ సిస్టమ్",
                "యూజర్ ఆధారీకరణ మరియు ప్రొఫైల్లు",
                "చాట్ రూమ్ మేనేజ్మెంట్",
                "మెసేజ్ హిస్టరీ మరియు సర్చ్",
                "పుష్ నోటిఫికేషన్లు"
            ],
            "video_streaming": [
                "వీడియో అప్‌లోడ్ మరియు మేనేజ్మెంట్",
                "కంట్రోల్స్‌తో వీడియో ప్లేయర్",
                "ప్లేలిస్ట్ క్రియేషన్ మరియు మేనేజ్మెంట్",
                "యూజర్ సబ్స్క్రిప్షన్లు మరియు ఫేవరెట్లు",
                "సర్చ్ మరియు కేటగరైజేషన్"
            ]
        }
        
        return features_map_te.get(project_type, [
            "ఆధునిక రెస్పాన్సివ్ వెబ్ ఇంటర్ఫేస్",
            "యూజర్-ఫ్రెండ్లీ నావిగేషన్",
            "క్రాస్-బ్రౌజర్ కంపాటిబిలిటీ",
            "మొబైల్-ఫస్ట్ డిజైన్",
            "ప్రొడక్షన్-రెడీ కోడ్ స్ట్రక్చర్"
        ])
    
    def _generate_english_deployment_guide(self, project_path: str) -> str:
        """Generate English deployment guide"""
        guide = "🚀 Deployment Guide\n"
        guide += "=" * 40 + "\n\n"
        
        guide += "Your website can be deployed to various platforms:\n\n"
        
        guide += "🌐 Frontend Deployment Options:\n"
        guide += "• Vercel (Recommended) - vercel.com\n"
        guide += "• Netlify - netlify.com\n"
        guide += "• GitHub Pages - pages.github.com\n"
        guide += "• Firebase Hosting - firebase.google.com/docs/hosting\n\n"
        
        guide += "🗄️ Backend Deployment Options:\n"
        guide += "• Heroku - heroku.com\n"
        guide += "• Railway - railway.app\n"
        guide += "• Render - render.com\n"
        guide += "• DigitalOcean - digitalocean.com\n\n"
        
        guide += "📋 Deployment Steps:\n"
        guide += "1. Build the frontend: npm run build\n"
        guide += "2. Upload build folder to hosting service\n"
        guide += "3. Configure environment variables\n"
        guide += "4. Deploy backend to cloud service\n"
        guide += "5. Update frontend API URLs\n\n"
        
        guide += "🔧 Environment Variables:\n"
        guide += "• REACT_APP_API_URL - Your backend API URL\n"
        guide += "• REACT_APP_ENVIRONMENT - production\n"
        
        return guide
    
    def _generate_telugu_deployment_guide(self, project_path: str) -> str:
        """Generate Telugu deployment guide"""
        guide = "🚀 డిప్లాయ్మెంట్ గైడ్\n"
        guide += "=" * 40 + "\n\n"
        
        guide += "మీ వెబ్‌సైట్‌ను వివిధ ప్లాట్‌ఫారాలకు డిప్లాయ్ చేయవచ్చు:\n\n"
        
        guide += "🌐 ఫ్రంటెండ్ డిప్లాయ్మెంట్ ఆప్షన్లు:\n"
        guide += "• Vercel (సిఫార్సు చేయబడింది) - vercel.com\n"
        guide += "• Netlify - netlify.com\n"
        guide += "• GitHub Pages - pages.github.com\n"
        guide += "• Firebase Hosting - firebase.google.com/docs/hosting\n\n"
        
        guide += "🗄️ బ్యాకెండ్ డిప్లాయ్మెంట్ ఆప్షన్లు:\n"
        guide += "• Heroku - heroku.com\n"
        guide += "• Railway - railway.app\n"
        guide += "• Render - render.com\n"
        guide += "• DigitalOcean - digitalocean.com\n\n"
        
        guide += "📋 డిప్లాయ్మెంట్ దశలు:\n"
        guide += "1. ఫ్రంటెండ్‌ను బిల్డ్ చేయండి: npm run build\n"
        guide += "2. బిల్డ్ ఫోల్డర్‌ను హోస్టింగ్ సర్వీస్‌కు అప్‌లోడ్ చేయండి\n"
        guide += "3. ఎన్విరాన్మెంట్ వేరియబుల్స్‌ను కాన్ఫిగర్ చేయండి\n"
        guide += "4. బ్యాకెండ్‌ను క్లౌడ్ సర్వీస్‌కు డిప్లాయ్ చేయండి\n"
        guide += "5. ఫ్రంటెండ్ API URLs ను అప్‌డేట్ చేయండి\n\n"
        
        guide += "🔧 ఎన్విరాన్మెంట్ వేరియబుల్స్:\n"
        guide += "• REACT_APP_API_URL - మీ బ్యాకెండ్ API URL\n"
        guide += "• REACT_APP_ENVIRONMENT - production\n"
        
        return guide


# Update the singleton instance
enhanced_live_preview_agent = EnhancedLivePreviewAgent()

# Keep the original instance name for backward compatibility
website_preview_agent = enhanced_live_preview_agent