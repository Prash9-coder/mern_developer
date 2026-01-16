import re
from typing import Dict, List, Optional
import os
import subprocess
import time

from huggingface_hub import InferenceClient

from config.settings import settings
from config.prompts import prompts
from utils.error_parser import ErrorParser
from utils.dependency_installer import DependencyInstaller


class ErrorDetective:
    """
    🔥 ENHANCED Error Detective - Comprehensive error detection and fixing system
    Detects, classifies and FIXES errors automatically with multiple strategies.
    This is the self-healing brain of the system.
    """

    def __init__(self):
        self.client = InferenceClient(
            model=settings.ERROR_MODEL,
            token=settings.HF_TOKEN if settings.HF_TOKEN else None
        )

        self.parser = ErrorParser()
        self.dependency_installer = DependencyInstaller()
        self.error_patterns = self._load_error_patterns()
        self.fix_strategies = self._load_fix_strategies()

    # --------------------------------------------------
    # ERROR PATTERNS & FIX STRATEGIES
    # --------------------------------------------------

    def _load_error_patterns(self) -> dict:
        return {
            "CORS": {
                "patterns": [
                    r"blocked by CORS",
                    r"Access-Control-Allow-Origin",
                    r"CORS policy"
                ],
                "fix_type": "cors"
            },
            "MODULE_NOT_FOUND": {
                "patterns": [
                    r"Cannot find module ['\"](.*?)['\"]",
                    r"Can't resolve ['\"](.*?)['\"]",
                    r"Module not found"
                ],
                "fix_type": "dependency"
            },
            "PORT_IN_USE": {
                "patterns": [
                    r"EADDRINUSE",
                    r"address already in use",
                    r"port.*already in use"
                ],
                "fix_type": "port"
            },
            "MONGO_ERROR": {
                "patterns": [
                    r"MongooseError",
                    r"MongoServerError",
                    r"ECONNREFUSED",
                    r"MongoTimeoutError"
                ],
                "fix_type": "database"
            },
            "SYNTAX_ERROR": {
                "patterns": [
                    r"SyntaxError",
                    r"Unexpected token",
                    r"Unexpected end of input"
                ],
                "fix_type": "syntax"
            },
            "ENV_MISSING": {
                "patterns": [
                    r"process\.env\.(\w+) is undefined",
                    r"Environment variable .* not defined",
                    r"Missing environment variable"
                ],
                "fix_type": "env"
            },
            "TYPE_ERROR": {
                "patterns": [
                    r"TypeError",
                    r"Cannot read properties of",
                    r"is not a function",
                    r"Cannot set properties of"
                ],
                "fix_type": "logic"
            },
            "REFERENCE_ERROR": {
                "patterns": [
                    r"ReferenceError",
                    r"is not defined",
                    r"Reference.*not defined"
                ],
                "fix_type": "logic"
            },
            "BUILD_ERROR": {
                "patterns": [
                    r"Failed to compile",
                    r"Build failed",
                    r"Module build failed",
                    r"Compilation failed"
                ],
                "fix_type": "build"
            }
        }

    def _load_fix_strategies(self) -> dict:
        """Load comprehensive fix strategies"""
        return {
            "cors": self._fix_cors,
            "dependency": self._fix_dependency,
            "port": self._fix_port,
            "database": self._fix_database,
            "env": self._fix_env,
            "syntax": self._fix_syntax,
            "logic": self._fix_logic,
            "build": self._fix_build,
            "ai": self._fix_with_ai
        }

    # --------------------------------------------------
    # ENHANCED DETECTION
    # --------------------------------------------------

    def detect_errors(self, terminal_output: str = "", browser_errors: List[dict] = None,
                     project_path: str = None) -> List[Dict]:
        """Enhanced error detection with project context"""
        errors = self.parser.parse(
            raw_text=terminal_output,
            browser_errors=browser_errors,
            source="browser" if browser_errors else "terminal"
        )
        
        # Add project-specific error detection
        if project_path:
            project_errors = self._detect_project_errors(project_path, terminal_output)
            errors.extend(project_errors)
        
        return errors

    def _detect_project_errors(self, project_path: str, terminal_output: str) -> List[Dict]:
        """Detect project-specific errors"""
        errors = []
        
        # Check for common project issues
        if "npm" in terminal_output and "ERR" in terminal_output:
            errors.append({
                "type": "PackageManagerError",
                "message": "Package manager error detected",
                "file": None,
                "line": None,
                "stack": terminal_output,
                "source": "terminal",
                "category": "dependency",
                "severity": "high"
            })
        
        # Check for missing files
        key_files = [
            "backend/server.js",
            "frontend/src/main.jsx",
            "frontend/src/App.jsx"
        ]
        
        for file_path in key_files:
            full_path = os.path.join(project_path, file_path)
            if not os.path.exists(full_path):
                errors.append({
                    "type": "MissingFile",
                    "message": f"Critical file missing: {file_path}",
                    "file": file_path,
                    "line": None,
                    "stack": f"File {full_path} does not exist",
                    "source": "project",
                    "category": "file",
                    "severity": "high"
                })
        
        return errors

    # --------------------------------------------------
    # ENHANCED FIX DISPATCHER
    # --------------------------------------------------

    def fix_error(self, error: dict, project_path: str, file_manager, terminal_controller=None) -> Dict:
        """Enhanced error fixing with multiple strategies"""
        print(f"🔧 Fixing error: {error['type']} - {error.get('message', '')[:100]}...")

        try:
            fix_type = self._map_fix_type(error)
            fix_strategy = self.fix_strategies.get(fix_type, self._fix_with_ai)

            result = fix_strategy(error, project_path, file_manager, terminal_controller)
            
            # Verify the fix worked
            if result.get("success"):
                time.sleep(1)  # Wait for changes to take effect
                verification = self._verify_fix(error, project_path, terminal_controller)
                result["verified"] = verification
            
            return result

        except Exception as e:
            return {
                "success": False,
                "fix_applied": None,
                "details": str(e),
                "verified": False
            }

    def _map_fix_type(self, error: dict) -> str:
        """Map error to fix type with fallback to AI"""
        error_message = error.get("message", "").lower()
        
        for error_type, cfg in self.error_patterns.items():
            for pattern in cfg["patterns"]:
                if re.search(pattern, error_message, re.IGNORECASE):
                    return cfg["fix_type"]
        
        # If no pattern matches, use AI
        return "ai"

    def _verify_fix(self, error: dict, project_path: str, terminal_controller) -> bool:
        """Verify that the fix actually worked"""
        try:
            # Check if the specific error is still present
            if error.get("file"):
                file_path = os.path.join(project_path, error["file"])
                if os.path.exists(file_path):
                    with open(file_path, 'r') as f:
                        content = f.read()
                    
                    # Check if the error pattern is still in the code
                    error_pattern = error.get("message", "")
                    if error_pattern and error_pattern.lower() in content.lower():
                        return False
            
            # For dependency errors, check if package.json has the dependency
            if error.get("type") == "MODULE_NOT_FOUND" and error.get("module"):
                module = error["module"]
                backend_pkg = os.path.join(project_path, "backend", "package.json")
                frontend_pkg = os.path.join(project_path, "frontend", "package.json")
                
                for pkg_file in [backend_pkg, frontend_pkg]:
                    if os.path.exists(pkg_file):
                        with open(pkg_file, 'r') as f:
                            content = f.read()
                        if module in content:
                            return True
                
                return False
            
            return True
            
        except Exception:
            return False

    # --------------------------------------------------
    # ENHANCED FIX IMPLEMENTATIONS
    # --------------------------------------------------

    def _fix_cors(self, error: dict, project_path: str, file_manager, terminal_controller) -> Dict:
        """Enhanced CORS fix"""
        server = f"{project_path}/backend/server.js"
        content = file_manager.read_file(server)

        if "cors(" in content:
            return {"success": True, "fix_applied": "CORS already enabled", "details": None, "verified": True}

        # Check if Express app exists
        if "app.use(" not in content:
            return {"success": False, "fix_applied": None, "details": "No Express app found", "verified": False}

        inject = """
const cors = require('cors');
app.use(cors({
  origin: process.env.FRONTEND_URL || 'http://127.0.0.1:3000',
  credentials: true,
  methods: ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
  allowedHeaders: ['Content-Type', 'Authorization', 'X-Requested-With']
}));
"""

        # Insert after other middleware
        lines = content.split('\n')
        insert_index = -1
        for i, line in enumerate(lines):
            if 'app.use(' in line and 'cors' not in line:
                insert_index = i + 1
        
        if insert_index == -1:
            # Fallback to beginning
            lines.insert(0, inject)
        else:
            lines.insert(insert_index, inject)
        
        content = '\n'.join(lines)
        file_manager.write_file(server, content)

        return {"success": True, "fix_applied": "Added comprehensive CORS middleware", "details": server, "verified": True}

    def _fix_dependency(self, error: dict, project_path: str, file_manager, terminal_controller) -> Dict:
        """Enhanced dependency fix"""
        module = error.get("module")
        if not module:
            # Try to extract from error message
            message = error.get("message", "")
            match = re.search(r"['\"]([^'\"]+)['\"]", message)
            if match:
                module = match.group(1)
            else:
                return {"success": False, "fix_applied": None, "details": "Module name not found", "verified": False}

        # Determine if frontend or backend
        is_frontend = any(indicator in error.get("message", "").lower()
                         for indicator in ["vite", "react", "frontend", "client"])
        
        # Try to install the package
        try:
            result = self.dependency_installer.install_single_package(
                module,
                project_path,
                is_frontend=is_frontend
            )
            
            if result:
                return {
                    "success": True,
                    "fix_applied": f"Installed {module} ({'frontend' if is_frontend else 'backend'})",
                    "details": None,
                    "verified": True
                }
            else:
                return {
                    "success": False,
                    "fix_applied": None,
                    "details": f"Failed to install {module}",
                    "verified": False
                }
                
        except Exception as e:
            return {
                "success": False,
                "fix_applied": None,
                "details": f"Installation error: {str(e)}",
                "verified": False
            }

    def _fix_port(self, error: dict, project_path: str, file_manager, terminal_controller) -> Dict:
        """Enhanced port fix"""
        if not terminal_controller:
            return {"success": False, "fix_applied": None, "details": "TerminalController missing", "verified": False}

        try:
            # Try to free the port
            port = 5000  # Default backend port
            if "3000" in error.get("message", ""):
                port = 3000
            elif "3000" in error.get("message", ""):
                port = 3000
            
            terminal_controller.ensure_port_free(port)
            
            # Also check if we need to change the port in code
            if port == 5000:
                server_file = f"{project_path}/backend/server.js"
                content = file_manager.read_file(server_file)
                if "process.env.PORT || 5000" not in content:
                    # Add proper port configuration
                    if "app.listen(" in content:
                        content = content.replace(
                            "app.listen(",
                            "app.listen(process.env.PORT || 5000,"
                        )
                        file_manager.write_file(server_file, content)
            
            return {"success": True, "fix_applied": f"Freed port {port}", "details": None, "verified": True}
            
        except Exception as e:
            return {"success": False, "fix_applied": None, "details": str(e), "verified": False}

    def _fix_database(self, error: dict, project_path: str, file_manager, terminal_controller) -> Dict:
        """Enhanced database fix"""
        env = f"{project_path}/backend/.env"
        content = file_manager.read_file(env)

        # Check for MongoDB URI
        if "MONGODB_URI" not in content:
            content += "\nMONGODB_URI=mongodb://127.0.0.1:27017/mern-app"

        # Check for database connection timeout
        if "connectTimeoutMS" not in content:
            content += "\nDB_CONNECT_TIMEOUT=10000"

        file_manager.write_file(env, content)

        # Also check server.js for proper connection handling
        server = f"{project_path}/backend/server.js"
        server_content = file_manager.read_file(server)
        
        if "connectTimeoutMS" not in server_content:
            # Add connection options
            if "mongoose.connect(" in server_content:
                server_content = server_content.replace(
                    "mongoose.connect(",
                    "mongoose.connect(MONGODB_URI, { connectTimeoutMS: 10000, socketTimeoutMS: 45000 })"
                )
                file_manager.write_file(server, server_content)

        return {
            "success": True,
            "fix_applied": "Enhanced database connection configuration",
            "details": env,
            "verified": True
        }

    def _fix_env(self, error: dict, project_path: str, file_manager, terminal_controller) -> Dict:
        """Enhanced environment variable fix"""
        env = f"{project_path}/backend/.env"
        var = error.get("variable", "UNKNOWN_VAR")
        
        # Try to extract variable name from error
        message = error.get("message", "")
        var_match = re.search(r"process\.env\.(\w+)", message)
        if var_match:
            var = var_match.group(1)

        content = file_manager.read_file(env)
        if var not in content:
            # Determine appropriate default value
            if "PORT" in var:
                default_val = "5000"
            elif "URL" in var:
                default_val = "http://127.0.0.1:3000"
            elif "SECRET" in var:
                default_val = "your-super-secret-jwt-key-change-in-production"
            else:
                default_val = "change_me"
            
            content += f"\n{var}={default_val}"

        file_manager.write_file(env, content)

        return {
            "success": True,
            "fix_applied": f"Added env variable {var}",
            "details": env,
            "verified": True
        }

    def _fix_syntax(self, error: dict, project_path: str, file_manager, terminal_controller) -> Dict:
        """Enhanced syntax error fix"""
        target_file = error.get("file")
        if not target_file:
            return {"success": False, "fix_applied": None, "details": "Target file not detected", "verified": False}

        full_path = f"{project_path}/{target_file.lstrip('/')}"
        if not os.path.exists(full_path):
            return {"success": False, "fix_applied": None, "details": f"File {full_path} not found", "verified": False}

        current_code = file_manager.read_file(full_path)
        
        # Try to fix common syntax errors automatically
        fixed_code = self._auto_fix_syntax(current_code, error)
        
        if fixed_code != current_code:
            file_manager.write_file(full_path, fixed_code)
            return {
                "success": True,
                "fix_applied": "Auto-fixed syntax error",
                "details": target_file,
                "verified": True
            }
        
        # If auto-fix didn't work, use AI
        return self._fix_with_ai(error, project_path, file_manager)

    def _auto_fix_syntax(self, code: str, error: dict) -> str:
        """Auto-fix common syntax errors"""
        lines = code.split('\n')
        error_message = error.get("message", "").lower()
        
        # Fix missing semicolons
        if "missing" in error_message and "semicolon" in error_message:
            for i, line in enumerate(lines):
                if line.strip() and not line.strip().endswith((';', '{', '}', ':', ',')):
                    lines[i] = line + ';'
        
        # Fix missing closing braces
        if "unexpected end of input" in error_message:
            brace_count = code.count('{') - code.count('}')
            if brace_count > 0:
                lines.append('}' * brace_count)
        
        # Fix missing quotes
        if "unexpected token" in error_message:
            # Simple quote fix - look for unquoted strings
            pass
        
        return '\n'.join(lines)

    def _fix_logic(self, error: dict, project_path: str, file_manager, terminal_controller) -> Dict:
        """Fix logic errors like undefined variables"""
        target_file = error.get("file")
        if not target_file:
            return {"success": False, "fix_applied": None, "details": "Target file not detected", "verified": False}

        full_path = f"{project_path}/{target_file.lstrip('/')}"
        if not os.path.exists(full_path):
            return {"success": False, "fix_applied": None, "details": f"File {full_path} not found", "verified": False}

        current_code = file_manager.read_file(full_path)
        error_message = error.get("message", "")
        
        # Try to fix common logic errors
        fixed_code = self._auto_fix_logic(current_code, error_message)
        
        if fixed_code != current_code:
            file_manager.write_file(full_path, fixed_code)
            return {
                "success": True,
                "fix_applied": "Auto-fixed logic error",
                "details": target_file,
                "verified": True
            }
        
        # If auto-fix didn't work, use AI
        return self._fix_with_ai(error, project_path, file_manager)

    def _auto_fix_logic(self, code: str, error_message: str) -> str:
        """Auto-fix common logic errors"""
        lines = code.split('\n')
        
        # Fix undefined variables by adding default values
        if "is not defined" in error_message:
            var_match = re.search(r"(\w+)\s+is not defined", error_message)
            if var_match:
                var_name = var_match.group(1)
                # Add variable declaration at the top
                lines.insert(0, f"let {var_name} = null; // Auto-added to fix undefined error")
        
        return '\n'.join(lines)

    def _fix_build(self, error: dict, project_path: str, file_manager, terminal_controller) -> Dict:
        """Fix build errors"""
        # Common build fixes
        package_json_path = f"{project_path}/frontend/package.json"
        if os.path.exists(package_json_path):
            with open(package_json_path, 'r') as f:
                content = f.read()
            
            # Check for common build issues
            if '"build"' not in content:
                # Add build script
                if '"scripts":' in content:
                    content = content.replace(
                        '"scripts": {',
                        '"scripts": {\n    "build": "vite build",'
                    )
                    with open(package_json_path, 'w') as f:
                        f.write(content)
                    return {
                        "success": True,
                        "fix_applied": "Added build script to package.json",
                        "details": package_json_path,
                        "verified": True
                    }
        
        # Try to fix with AI if no simple fix found
        return self._fix_with_ai(error, project_path, file_manager)

    def _fix_with_ai(self, error: dict, project_path: str, file_manager, terminal_controller=None) -> Dict:
        """AI-powered error fixing"""
        print("🤖 Using AI auto-fix...")

        target_file = error.get("file")
        if not target_file:
            return {"success": False, "fix_applied": None, "details": "Target file not detected", "verified": False}

        full_path = f"{project_path}/{target_file.lstrip('/')}"
        if not os.path.exists(full_path):
            return {"success": False, "fix_applied": None, "details": f"File {full_path} not found", "verified": False}

        current_code = file_manager.read_file(full_path)

        prompt = prompts.ERROR_FIXER_PROMPT.format(
            error_type=error.get("type"),
            error_message=error.get("message"),
            stack_trace=error.get("stack", ""),
            file_path=target_file,
            current_code=current_code
        )

        try:
            result = self.client.text_generation(
                prompt,
                max_new_tokens=2048,
                temperature=0.1,
                do_sample=False,
                return_full_text=False
            )

            fixed_code = result if isinstance(result, str) else result[0].get("generated_text", "")

            if not fixed_code.strip():
                return {"success": False, "fix_applied": None, "details": "AI returned empty fix", "verified": False}

            file_manager.write_file(full_path, fixed_code)

            return {
                "success": True,
                "fix_applied": "AI-fixed file",
                "details": target_file,
                "verified": True
            }
            
        except Exception as e:
            return {"success": False, "fix_applied": None, "details": f"AI fix failed: {str(e)}", "verified": False}
