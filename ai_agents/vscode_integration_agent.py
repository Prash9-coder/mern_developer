#!/usr/bin/env python3
"""
Advanced VS Code Integration and Project Persistence Agent
Provides automatic VS Code integration and continuous development capabilities
"""

import os
import json
import subprocess
import time
import threading
import shutil
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from pathlib import Path
import psutil
import sqlite3
import pickle
from dataclasses import dataclass, asdict
from enum import Enum

class ProjectStatus(Enum):
    """Project status enumeration"""
    ACTIVE = "active"
    IDLE = "idle"
    BACKED_UP = "backed_up"
    ARCHIVED = "archived"
    CORRUPTED = "corrupted"

class SessionState(Enum):
    """Session state enumeration"""
    OPEN = "open"
    CLOSED = "closed"
    SUSPENDED = "suspended"
    FAILED = "failed"

@dataclass
class ProjectSession:
    """Project session data structure"""
    session_id: str
    project_path: str
    project_name: str
    status: ProjectStatus
    session_state: SessionState
    created_at: datetime
    last_activity: datetime
    user_id: str
    vscode_settings: Dict[str, Any]
    workspace_config: Dict[str, Any]
    active_files: List[str]
    breakpoints: Dict[str, List[int]]
    terminal_history: List[Dict[str, Any]]
    git_status: Dict[str, Any]
    extension_recommendations: List[str]
    performance_metrics: Dict[str, float]

@dataclass
class DevelopmentContext:
    """Development context for persistent sessions"""
    current_focus: str
    recent_changes: List[Dict[str, Any]]
    open_tabs: List[str]
    debug_state: Dict[str, Any]
    test_status: Dict[str, Any]
    build_status: Dict[str, Any]
    dependencies: Dict[str, str]
    environment_vars: Dict[str, str]
    custom_commands: List[Dict[str, str]]

class AdvancedVSCodeIntegration:
    """
    Advanced VS Code Integration and Project Persistence Agent
    
    Features:
    - Automatic VS Code project opening
    - Persistent development sessions
    - Advanced workspace configuration
    - Extension
    - Terminal management and recommendations integration and command history
    - Debug configuration management
    - Git integration and status tracking
    - Performance monitoring
    - Project backup and recovery
    - Multi-project session management
    """
    
    def __init__(self, db_path: str = None):
        self.logger = logging.getLogger(__name__)
        self.db_path = db_path or os.path.join(os.getcwd(), "persistent_sessions.db")
        self.active_sessions = {}
        self.development_contexts = {}
        
        # VS Code integration settings
        self.vscode_config = {
            'auto_open': True,
            'auto_save': True,
            'auto_format': True,
            'auto_intellisense': True,
            'extension_recommendations': True,
            'terminal_integration': True,
            'debug_configuration': True,
            'git_integration': True
        }
        
        # Initialize database
        self._init_database()
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
    
    def _init_database(self):
        """Initialize SQLite database for session persistence"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Create projects table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS projects (
                    project_id TEXT PRIMARY KEY,
                    project_name TEXT NOT NULL,
                    project_path TEXT NOT NULL,
                    project_type TEXT,
                    status TEXT DEFAULT 'active',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_accessed TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    metadata TEXT,
                    configuration TEXT
                )
            ''')
            
            # Create sessions table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS sessions (
                    session_id TEXT PRIMARY KEY,
                    project_id TEXT,
                    user_id TEXT,
                    status TEXT DEFAULT 'active',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_activity TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    session_data TEXT,
                    context_data TEXT,
                    FOREIGN KEY (project_id) REFERENCES projects (project_id)
                )
            ''')
            
            # Create file_history table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS file_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT,
                    file_path TEXT,
                    action TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    content_hash TEXT,
                    FOREIGN KEY (session_id) REFERENCES sessions (session_id)
                )
            ''')
            
            # Create command_history table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS command_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT,
                    command TEXT,
                    working_directory TEXT,
                    exit_code INTEGER,
                    execution_time REAL,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES sessions (session_id)
                )
            ''')
            
            # Create performance_metrics table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS performance_metrics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT,
                    metric_type TEXT,
                    metric_value REAL,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES sessions (session_id)
                )
            ''')
            
            conn.commit()
            conn.close()
            
            self.logger.info(f"Database initialized at {self.db_path}")
            
        except Exception as e:
            self.logger.error(f"Error initializing database: {e}")
    
    def create_persistent_session(self, project_path: str, user_id: str = None) -> Dict:
        """
        Create a persistent development session
        
        Args:
            project_path: Path to the project
            user_id: User identifier
            
        Returns:
            Dictionary with session information
        """
        try:
            if not os.path.exists(project_path):
                return {
                    'success': False,
                    'error': f'Project path does not exist: {project_path}'
                }
            
            # Generate unique session ID
            session_id = f"session_{int(time.time())}_{hash(project_path) % 10000}"
            
            # Analyze project structure
            project_analysis = self._analyze_project_structure(project_path)
            
            # Create project session
            session = ProjectSession(
                session_id=session_id,
                project_path=project_path,
                project_name=os.path.basename(project_path),
                status=ProjectStatus.ACTIVE,
                session_state=SessionState.OPEN,
                created_at=datetime.now(),
                last_activity=datetime.now(),
                user_id=user_id or 'anonymous',
                vscode_settings=self._generate_vscode_settings(project_analysis),
                workspace_config=self._generate_workspace_config(project_analysis),
                active_files=[],
                breakpoints={},
                terminal_history=[],
                git_status={},
                extension_recommendations=self._get_extension_recommendations(project_analysis),
                performance_metrics={}
            )
            
            # Create development context
            context = DevelopmentContext(
                current_focus='project_setup',
                recent_changes=[],
                open_tabs=[],
                debug_state={},
                test_status={},
                build_status={},
                dependencies=project_analysis.get('dependencies', {}),
                environment_vars={},
                custom_commands=self._generate_custom_commands(project_analysis)
            )
            
            # Store session and context
            self.active_sessions[session_id] = session
            self.development_contexts[session_id] = context
            
            # Save to database
            self._save_session_to_db(session, context)
            
            # Auto-open in VS Code
            if self.vscode_config['auto_open']:
                self._open_in_vscode(project_path, session_id)
            
            self.logger.info(f"Created persistent session {session_id} for project: {project_path}")
            
            return {
                'success': True,
                'session_id': session_id,
                'project_path': project_path,
                'project_name': session.project_name,
                'vscode_opened': self.vscode_config['auto_open'],
                'workspace_config': session.workspace_config,
                'message': 'Persistent session created successfully'
            }
            
        except Exception as e:
            self.logger.error(f"Error creating persistent session: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _analyze_project_structure(self, project_path: str) -> Dict:
        """Analyze project structure for VS Code configuration"""
        analysis = {
            'project_type': 'unknown',
            'languages': [],
            'frameworks': [],
            'dependencies': {},
            'has_package_json': False,
            'has_requirements_txt': False,
            'has_python': False,
            'has_node': False,
            'has_git': False,
            'has_tests': False,
            'docker_files': [],
            'config_files': []
        }
        
        try:
            # Check for common files and directories
            for item in os.listdir(project_path):
                item_path = os.path.join(project_path, item)
                
                if item == 'package.json':
                    analysis['has_package_json'] = True
                    analysis['has_node'] = True
                    with open(item_path, 'r') as f:
                        package_data = json.load(f)
                        analysis['dependencies'] = package_data.get('dependencies', {})
                        analysis['devDependencies'] = package_data.get('devDependencies', {})
                        
                        # Determine frameworks
                        deps = {**analysis['dependencies'], **analysis['devDependencies']}
                        if 'react' in deps:
                            analysis['frameworks'].append('React')
                        if 'vue' in deps:
                            analysis['frameworks'].append('Vue.js')
                        if 'angular' in deps:
                            analysis['frameworks'].append('Angular')
                        if 'express' in deps:
                            analysis['frameworks'].append('Express.js')
                        if 'next' in deps:
                            analysis['frameworks'].append('Next.js')
                        if 'nuxt' in deps:
                            analysis['frameworks'].append('Nuxt.js')
                
                elif item == 'requirements.txt':
                    analysis['has_requirements_txt'] = True
                    analysis['has_python'] = True
                    with open(item_path, 'r') as f:
                        requirements = f.read().strip().split('\n')
                        analysis['dependencies'] = {req.split('==')[0]: 'latest' for req in requirements if req.strip()}
                
                elif item == '.git':
                    analysis['has_git'] = True
                
                elif item == 'tests' or item == 'test' or item.endswith('.test.js') or item.endswith('.spec.js'):
                    analysis['has_tests'] = True
                
                elif item in ['Dockerfile', 'docker-compose.yml', 'docker-compose.yaml']:
                    analysis['docker_files'].append(item)
                
                elif item in ['.vscode', '.idea', 'settings.json', 'launch.json']:
                    analysis['config_files'].append(item)
                
                # Check for specific language indicators
                if item.endswith('.py'):
                    analysis['has_python'] = True
                    analysis['languages'].append('Python')
                elif item.endswith('.js') or item.endswith('.jsx'):
                    analysis['has_node'] = True
                    analysis['languages'].append('JavaScript')
                elif item.endswith('.ts') or item.endswith('.tsx'):
                    analysis['has_node'] = True
                    analysis['languages'].append('TypeScript')
                elif item.endswith('.java'):
                    analysis['languages'].append('Java')
                elif item.endswith('.cs'):
                    analysis['languages'].append('C#')
                elif item.endswith('.cpp') or item.endswith('.cc'):
                    analysis['languages'].append('C++')
            
            # Determine project type
            analysis['project_type'] = self._determine_project_type(analysis)
            
        except Exception as e:
            self.logger.error(f"Error analyzing project structure: {e}")
        
        return analysis
    
    def _determine_project_type(self, analysis: Dict) -> str:
        """Determine project type from analysis"""
        frameworks = analysis.get('frameworks', [])
        languages = analysis.get('languages', [])
        
        if 'React' in frameworks:
            return 'react_application'
        elif 'Vue.js' in frameworks:
            return 'vue_application'
        elif 'Angular' in frameworks:
            return 'angular_application'
        elif 'Express.js' in frameworks:
            return 'node_backend'
        elif 'Next.js' in frameworks:
            return 'nextjs_application'
        elif 'Nuxt.js' in frameworks:
            return 'nuxt_application'
        elif 'Python' in languages:
            if any(fw in frameworks for fw in ['Django', 'Flask']):
                return 'python_web_app'
            else:
                return 'python_application'
        else:
            return 'generic_project'
    
    def _generate_vscode_settings(self, analysis: Dict) -> Dict:
        """Generate VS Code settings based on project analysis"""
        settings = {
            "files.autoSave": "afterDelay" if self.vscode_config['auto_save'] else "off",
            "files.autoSaveDelay": 1000,
            "editor.formatOnSave": self.vscode_config['auto_format'],
            "editor.formatOnPaste": self.vscode_config['auto_format'],
            "editor.suggestSelection": "first",
            "vsintellicode.modify.editor.suggestSelection": "automaticallyOverrodeDefaultValue",
            "editor.wordWrap": "on",
            "terminal.integrated.defaultProfile.windows": "PowerShell",
            "terminal.integrated.defaultProfile.osx": "zsh",
            "terminal.integrated.defaultProfile.linux": "bash"
        }
        
        # Language-specific settings
        languages = analysis.get('languages', [])
        
        if 'JavaScript' in languages or 'TypeScript' in languages:
            settings.update({
                "typescript.preferences.importModuleSpecifier": "relative",
                "javascript.preferences.importModuleSpecifier": "relative",
                "editor.codeActionsOnSave": {
                    "source.fixAll.eslint": True,
                    "source.organizeImports": True
                }
            })
        
        if 'Python' in languages:
            settings.update({
                "python.defaultInterpreterPath": "./venv/bin/python",
                "python.linting.enabled": True,
                "python.linting.pylintEnabled": True,
                "python.formatting.provider": "autopep8",
                "python.testing.pytestEnabled": True
            })
        
        # Framework-specific settings
        frameworks = analysis.get('frameworks', [])
        
        if 'React' in frameworks:
            settings.update({
                "emmet.includeLanguages": {
                    "javascript": "javascriptreact"
                },
                "emmet.triggerExpansionOnTab": True
            })
        
        return settings
    
    def _generate_workspace_config(self, analysis: Dict) -> Dict:
        """Generate workspace configuration"""
        config = {
            "folders": [],
            "settings": self._generate_vscode_settings(analysis),
            "extensions": {
                "recommendations": self._get_extension_recommendations(analysis)
            },
            "debuggers": self._generate_debug_config(analysis)
        }
        
        # Add project folder
        config["folders"].append({
            "path": ".",
            "name": analysis.get('project_name', 'Project')
        })
        
        # Add subdirectories for multi-project workspaces
        project_path = analysis.get('project_path', '.')
        if os.path.exists(project_path):
            for item in os.listdir(project_path):
                item_path = os.path.join(project_path, item)
                if os.path.isdir(item_path) and not item.startswith('.'):
                    if any(keyword in item.lower() for keyword in ['frontend', 'client', 'api', 'server', 'backend', 'admin']):
                        config["folders"].append({
                            "path": item,
                            "name": item.replace('_', ' ').title()
                        })
        
        return config
    
    def _generate_debug_config(self, analysis: Dict) -> Dict:
        """Generate debug configuration"""
        debuggers = []
        
        languages = analysis.get('languages', [])
        frameworks = analysis.get('frameworks', [])
        
        # Node.js/JavaScript debugging
        if 'JavaScript' in languages or 'TypeScript' in languages:
            debuggers.append({
                "type": "node",
                "request": "launch",
                "name": "Debug Node.js",
                "skipFiles": ["<node_internals>/**"],
                "program": "${workspaceFolder}/server.js",
                "cwd": "${workspaceFolder}",
                "env": {
                    "NODE_ENV": "development"
                }
            })
            
            # React debugging
            if 'React' in frameworks:
                debuggers.append({
                    "type": "node",
                    "request": "attach",
                    "name": "Attach to Chrome",
                    "port": 9229,
                    "webRoot": "${workspaceFolder}/src"
                })
        
        # Python debugging
        if 'Python' in languages:
            debuggers.append({
                "type": "python",
                "request": "launch",
                "name": "Python: Current File",
                "program": "${file}",
                "console": "integratedTerminal"
            })
        
        return debuggers
    
    def _get_extension_recommendations(self, analysis: Dict) -> List[str]:
        """Get extension recommendations based on project analysis"""
        extensions = []
        
        languages = analysis.get('languages', [])
        frameworks = analysis.get('frameworks', [])
        
        # Universal extensions
        extensions.extend([
            "ms-vscode.vscode-json",
            "redhat.vscode-yaml",
            "ms-vscode.vscode-eslint",
            "ms-vscode.vscode-typescript-next"
        ])
        
        # JavaScript/TypeScript extensions
        if 'JavaScript' in languages or 'TypeScript' in languages:
            extensions.extend([
                "ms-vscode.vscode-jest",
                "bradlc.vscode-tailwindcss",
                "formulahendry.auto-rename-tag",
                "christian-kohler.path-intellisense",
                "ms-vscode.vscode-typescript-next"
            ])
        
        # Python extensions
        if 'Python' in languages:
            extensions.extend([
                "ms-python.python",
                "ms-python.vscode-pylance",
                "ms-python.black-formatter",
                "ms-python.flake8"
            ])
        
        # Framework-specific extensions
        if 'React' in frameworks:
            extensions.extend([
                "ms-vscode.vscode-react-native",
                "dsznajder.es7-react-js-snippets"
            ])
        
        if 'Vue.js' in frameworks:
            extensions.extend([
                "vue.volar",
                "vue.vscode-typescript-vue-plugin"
            ])
        
        if 'Angular' in frameworks:
            extensions.extend([
                "angular.ng-template",
                "johnpapa.angular2"
            ])
        
        # Development tools
        extensions.extend([
            "ms-vscode.vscode-git",
            "eamodio.gitlens",
            "ms-vscode.vscode-docker",
            "ms-vscode.remote-containers",
            "ms-vscode.vscode-github",
            "github.copilot",
            "github.copilot-chat"
        ])
        
        # Remove duplicates and return
        return list(set(extensions))
    
    def _generate_custom_commands(self, analysis: Dict) -> List[Dict[str, str]]:
        """Generate custom commands for the project"""
        commands = []
        
        # Common development commands
        commands.extend([
            {
                "title": "Start Development Server",
                "command": "npm run dev",
                "args": [],
                "group": "build"
            },
            {
                "title": "Install Dependencies",
                "command": "npm install",
                "args": [],
                "group": "build"
            },
            {
                "title": "Run Tests",
                "command": "npm test",
                "args": [],
                "group": "test"
            },
            {
                "title": "Build for Production",
                "command": "npm run build",
                "args": [],
                "group": "build"
            },
            {
                "title": "Lint Code",
                "command": "npm run lint",
                "args": [],
                "group": "build"
            }
        ])
        
        # Python-specific commands
        if 'Python' in analysis.get('languages', []):
            commands.extend([
                {
                    "title": "Start Python Server",
                    "command": "python manage.py runserver",
                    "args": [],
                    "group": "build"
                },
                {
                    "title": "Install Python Dependencies",
                    "command": "pip install -r requirements.txt",
                    "args": [],
                    "group": "build"
                },
                {
                    "title": "Run Python Tests",
                    "command": "pytest",
                    "args": [],
                    "group": "test"
                }
            ])
        
        return commands
    
    def _open_in_vscode(self, project_path: str, session_id: str) -> bool:
        """
        Open project in VS Code with enhanced configuration
        
        Args:
            project_path: Path to project
            session_id: Session ID for tracking
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Create VS Code workspace file
            workspace_path = os.path.join(project_path, f"{session_id}.code-workspace")
            
            # Get or create workspace config
            if session_id in self.active_sessions:
                workspace_config = self.active_sessions[session_id].workspace_config
            else:
                analysis = self._analyze_project_structure(project_path)
                workspace_config = self._generate_workspace_config(analysis)
            
            # Write workspace file
            with open(workspace_path, 'w') as f:
                json.dump(workspace_config, f, indent=2)
            
            # Try to open with VS Code
            if os.name == 'nt':  # Windows
                cmd = f'code "{workspace_path}"'
            elif os.name == 'posix':  # macOS/Linux
                cmd = f'code "{workspace_path}"'
            else:
                cmd = f'code "{workspace_path}"'
            
            # Execute command
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.logger.info(f"Opened project in VS Code: {project_path}")
                
                # Record the action
                self._record_vscode_action(session_id, "open_project", {
                    "project_path": project_path,
                    "workspace_path": workspace_path
                })
                
                return True
            else:
                self.logger.warning(f"Failed to open VS Code: {result.stderr}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error opening VS Code: {e}")
            return False
    
    def restore_session(self, session_id: str) -> Dict:
        """
        Restore a previous development session
        
        Args:
            session_id: Session ID to restore
            
        Returns:
            Dictionary with restoration information
        """
        try:
            # Load session from database
            session_data = self._load_session_from_db(session_id)
            if not session_data:
                return {
                    'success': False,
                    'error': f'Session {session_id} not found'
                }
            
            # Restore session object
            session = ProjectSession(**session_data['session'])
            context = DevelopmentContext(**session_data['context'])
            
            # Store in memory
            self.active_sessions[session_id] = session
            self.development_contexts[session_id] = context
            
            # Restore file state
            self._restore_file_state(session_id, session)
            
            # Restore terminal state
            self._restore_terminal_state(session_id, session)
            
            # Update last activity
            session.last_activity = datetime.now()
            session.session_state = SessionState.OPEN
            
            # Auto-open in VS Code
            if self.vscode_config['auto_open']:
                self._open_in_vscode(session.project_path, session_id)
            
            self.logger.info(f"Restored session {session_id}")
            
            return {
                'success': True,
                'session_id': session_id,
                'project_path': session.project_path,
                'restored_files': len(session.active_files),
                'restored_terminals': len(session.terminal_history),
                'vscode_reopened': self.vscode_config['auto_open'],
                'message': 'Session restored successfully'
            }
            
        except Exception as e:
            self.logger.error(f"Error restoring session: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def save_session_state(self, session_id: str, state_updates: Dict[str, Any]) -> Dict:
        """
        Save current session state
        
        Args:
            session_id: Session ID
            state_updates: State updates to save
            
        Returns:
            Dictionary with save status
        """
        try:
            if session_id not in self.active_sessions:
                return {
                    'success': False,
                    'error': f'Session {session_id} not found'
                }
            
            session = self.active_sessions[session_id]
            context = self.development_contexts[session_id]
            
            # Update session data
            if 'active_files' in state_updates:
                session.active_files = state_updates['active_files']
            
            if 'breakpoints' in state_updates:
                session.breakpoints = state_updates['breakpoints']
            
            if 'performance_metrics' in state_updates:
                session.performance_metrics.update(state_updates['performance_metrics'])
            
            # Update context data
            if 'current_focus' in state_updates:
                context.current_focus = state_updates['current_focus']
            
            if 'recent_changes' in state_updates:
                context.recent_changes.extend(state_updates['recent_changes'])
                # Keep only last 50 changes
                context.recent_changes = context.recent_changes[-50:]
            
            if 'open_tabs' in state_updates:
                context.open_tabs = state_updates['open_tabs']
            
            # Update timestamp
            session.last_activity = datetime.now()
            
            # Save to database
            self._save_session_to_db(session, context)
            
            self.logger.debug(f"Saved state for session {session_id}")
            
            return {
                'success': True,
                'session_id': session_id,
                'saved_at': session.last_activity.isoformat(),
                'message': 'Session state saved successfully'
            }
            
        except Exception as e:
            self.logger.error(f"Error saving session state: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_active_sessions(self) -> Dict:
        """Get all active development sessions"""
        active_sessions = []
        
        for session_id, session in self.active_sessions.items():
            if session.session_state == SessionState.OPEN:
                active_sessions.append({
                    'session_id': session_id,
                    'project_name': session.project_name,
                    'project_path': session.project_path,
                    'status': session.status.value,
                    'created_at': session.created_at.isoformat(),
                    'last_activity': session.last_activity.isoformat(),
                    'user_id': session.user_id,
                    'active_files_count': len(session.active_files),
                    'performance_metrics': session.performance_metrics
                })
        
        return {
            'success': True,
            'active_sessions': active_sessions,
            'total_active': len(active_sessions)
        }
    
    def suspend_session(self, session_id: str) -> Dict:
        """Suspend a development session"""
        try:
            if session_id not in self.active_sessions:
                return {
                    'success': False,
                    'error': f'Session {session_id} not found'
                }
            
            session = self.active_sessions[session_id]
            session.session_state = SessionState.SUSPENDED
            session.status = ProjectStatus.IDLE
            
            # Save final state
            self._save_session_to_db(session, self.development_contexts[session_id])
            
            self.logger.info(f"Suspended session {session_id}")
            
            return {
                'success': True,
                'session_id': session_id,
                'suspended_at': datetime.now().isoformat(),
                'message': 'Session suspended successfully'
            }
            
        except Exception as e:
            self.logger.error(f"Error suspending session: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def backup_project(self, session_id: str, backup_path: str = None) -> Dict:
        """
        Create a backup of the project
        
        Args:
            session_id: Session ID
            backup_path: Custom backup path
            
        Returns:
            Dictionary with backup information
        """
        try:
            if session_id not in self.active_sessions:
                return {
                    'success': False,
                    'error': f'Session {session_id} not found'
                }
            
            session = self.active_sessions[session_id]
            
            # Generate backup path if not provided
            if not backup_path:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                backup_name = f"{session.project_name}_backup_{timestamp}"
                backup_path = os.path.join(os.getcwd(), "backups", backup_name)
            
            # Ensure backup directory exists
            os.makedirs(os.path.dirname(backup_path), exist_ok=True)
            
            # Create backup
            shutil.copytree(session.project_path, backup_path, dirs_exist_ok=True)
            
            # Update session status
            session.status = ProjectStatus.BACKED_UP
            
            # Save session info to backup
            backup_info = {
                'session_id': session_id,
                'backup_created': datetime.now().isoformat(),
                'original_path': session.project_path,
                'project_name': session.project_name,
                'session_data': asdict(session)
            }
            
            backup_info_path = os.path.join(backup_path, '.backup_info.json')
            with open(backup_info_path, 'w') as f:
                json.dump(backup_info, f, indent=2)
            
            self.logger.info(f"Created backup for session {session_id}: {backup_path}")
            
            return {
                'success': True,
                'session_id': session_id,
                'backup_path': backup_path,
                'backup_created': datetime.now().isoformat(),
                'message': 'Project backup created successfully'
            }
            
        except Exception as e:
            self.logger.error(f"Error creating backup: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _save_session_to_db(self, session: ProjectSession, context: DevelopmentContext):
        """Save session data to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Save project info
            cursor.execute('''
                INSERT OR REPLACE INTO projects 
                (project_id, project_name, project_path, project_type, status, last_accessed, metadata, configuration)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                session.session_id,
                session.project_name,
                session.project_path,
                session.status.value,
                session.session_state.value,
                session.last_activity.isoformat(),
                json.dumps(asdict(session)),
                json.dumps(asdict(context))
            ))
            
            # Save session info
            cursor.execute('''
                INSERT OR REPLACE INTO sessions 
                (session_id, project_id, user_id, status, last_activity, session_data, context_data)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                session.session_id,
                session.session_id,
                session.user_id,
                session.session_state.value,
                session.last_activity.isoformat(),
                json.dumps(asdict(session)),
                json.dumps(asdict(context))
            ))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            self.logger.error(f"Error saving to database: {e}")
    
    def _load_session_from_db(self, session_id: str) -> Dict:
        """Load session data from database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT session_data, context_data FROM sessions WHERE session_id = ?
            ''', (session_id,))
            
            result = cursor.fetchone()
            conn.close()
            
            if result:
                session_data = json.loads(result[0])
                context_data = json.loads(result[1])
                return {
                    'session': session_data,
                    'context': context_data
                }
            
            return None
            
        except Exception as e:
            self.logger.error(f"Error loading from database: {e}")
            return None
    
    def _record_vscode_action(self, session_id: str, action: str, data: Dict):
        """Record VS Code actions for analytics"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO command_history (session_id, command, working_directory, timestamp)
                VALUES (?, ?, ?, ?)
            ''', (
                session_id,
                f"vscode_action: {action}",
                data.get('project_path', ''),
                datetime.now().isoformat()
            ))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            self.logger.error(f"Error recording VS Code action: {e}")
    
    def _restore_file_state(self, session_id: str, session: ProjectSession):
        """Restore file state from session data"""
        try:
            # This would restore open files, breakpoints, etc.
            # Implementation depends on VS Code extension APIs
            self.logger.info(f"Restoring file state for session {session_id}")
            
        except Exception as e:
            self.logger.error(f"Error restoring file state: {e}")
    
    def _restore_terminal_state(self, session_id: str, session: ProjectSession):
        """Restore terminal state from session data"""
        try:
            # This would restore terminal history, commands, etc.
            # Implementation depends on VS Code terminal APIs
            self.logger.info(f"Restoring terminal state for session {session_id}")
            
        except Exception as e:
            self.logger.error(f"Error restoring terminal state: {e}")
    
    def get_performance_metrics(self, session_id: str = None) -> Dict:
        """Get performance metrics for sessions"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            if session_id:
                cursor.execute('''
                    SELECT metric_type, metric_value, timestamp 
                    FROM performance_metrics 
                    WHERE session_id = ? 
                    ORDER BY timestamp DESC 
                    LIMIT 100
                ''', (session_id,))
            else:
                cursor.execute('''
                    SELECT session_id, metric_type, metric_value, timestamp 
                    FROM performance_metrics 
                    ORDER BY timestamp DESC 
                    LIMIT 500
                ''')
            
            results = cursor.fetchall()
            conn.close()
            
            metrics = []
            for row in results:
                if session_id:
                    metrics.append({
                        'type': row[0],
                        'value': row[1],
                        'timestamp': row[2]
                    })
                else:
                    metrics.append({
                        'session_id': row[0],
                        'type': row[1],
                        'value': row[2],
                        'timestamp': row[3]
                    })
            
            return {
                'success': True,
                'metrics': metrics,
                'total_metrics': len(metrics)
            }
            
        except Exception as e:
            self.logger.error(f"Error getting performance metrics: {e}")
            return {
                'success': False,
                'error': str(e)
            }


# Singleton instance
vscode_integration = AdvancedVSCodeIntegration()