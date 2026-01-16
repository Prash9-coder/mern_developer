#!/usr/bin/env python3
"""
Auto Error Fixer Agent - Detects and fixes common errors automatically
Supports bilingual error messages (Telugu + English)
"""

import os
import re
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import logging

class AutoErrorFixer:
    """
    Automatically detects and fixes common errors in generated projects
    Includes self-learning capabilities and bilingual support
    """
    
    def __init__(self):
        self.error_patterns = self._load_error_patterns()
        self.fix_history = []
        self.learning_data = {}
        
        # Setup logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def _load_error_patterns(self) -> Dict:
        """Load error patterns and their fixes"""
        return {
            # Import Errors
            "import_error": {
                "patterns": [
                    r"Cannot resolve module ['\"]([^'\"]+)['\"]",
                    r"Module not found: Error: Cannot find module ['\"]([^'\"]+)['\"]",
                    r"import.*from ['\"]([^'\"]+)['\"]",
                    r"require\(['\"]([^'\"]+)['\"]"
                ],
                "fixes": {
                    "react": "npm install react react-dom",
                    "react-router-dom": "npm install react-router-dom",
                    "@reduxjs/toolkit": "npm install @reduxjs/toolkit react-redux",
                    "axios": "npm install axios",
                    "tailwindcss": "npm install -D tailwindcss postcss autoprefixer",
                    "vite": "npm install -D vite @vitejs/plugin-react",
                    "express": "npm install express",
                    "mongoose": "npm install mongoose",
                    "cors": "npm install cors",
                    "dotenv": "npm install dotenv",
                    "jsonwebtoken": "npm install jsonwebtoken",
                    "bcryptjs": "npm install bcryptjs",
                    "helmet": "npm install helmet",
                    "express-rate-limit": "npm install express-rate-limit"
                }
            },
            
            # Syntax Errors
            "syntax_error": {
                "patterns": [
                    r"Unexpected token",
                    r"Unexpected identifier",
                    r"Unexpected end of input",
                    r"Missing closing",
                    r"Unclosed"
                ],
                "fixes": {
                    "missing_closing_bracket": "Add missing closing bracket",
                    "unclosed_string": "Close unclosed string literal",
                    "missing_semicolon": "Add missing semicolon",
                    "invalid_syntax": "Fix syntax error"
                }
            },
            
            # Dependency Errors
            "dependency_error": {
                "patterns": [
                    r"npm ERR!",
                    r"package\.json.*not found",
                    r"dependencies.*not installed",
                    r"Peer dependency",
                    r"Version mismatch"
                ],
                "fixes": {
                    "missing_package_json": "Create package.json with required dependencies",
                    "version_conflict": "Update package versions to compatible ones",
                    "peer_dependency": "Install required peer dependencies"
                }
            },
            
            # Build Errors
            "build_error": {
                "patterns": [
                    r"Build failed",
                    r"Compilation failed",
                    r"Vite build error",
                    r"Type error",
                    r"ESLint error"
                ],
                "fixes": {
                    "type_error": "Fix TypeScript type errors",
                    "lint_error": "Fix ESLint issues",
                    "build_config": "Fix build configuration"
                }
            }
        }
    
    def auto_fix_project(self, project_path: str, progress_callback=None) -> Dict:
        """
        Auto-fix an entire project
        
        Args:
            project_path: Path to the project directory
            progress_callback: Optional callback for progress updates
            
        Returns:
            Dictionary with auto-fix results
        """
        self.logger.info(f"Starting auto-fix for project: {project_path}")
        
        if progress_callback:
            progress_callback({"message": "Starting auto-error fixing...", "timestamp": "2025-01-01T00:00:00Z"})
        
        # Run the main error detection and fixing
        results = self.detect_and_fix_errors(project_path)
        
        if progress_callback:
            progress_callback({"message": f"Auto-fixing completed: {results['success']}", "timestamp": "2025-01-01T00:00:00Z"})
        
        # Add learning statistics
        results["learning_stats"] = self.get_fix_statistics()
        
        # Generate report in English (can be made configurable)
        results["report"] = self.generate_error_report(results, "en")
        
        return results

    def detect_and_fix_errors(self, project_path: str, max_attempts: int = 3) -> Dict:
        """
        Detect and automatically fix errors in the project
        
        Args:
            project_path: Path to the project directory
            max_attempts: Maximum number of fix attempts
            
        Returns:
            Dictionary with fix results
        """
        self.logger.info(f"Starting error detection and fixing for: {project_path}")
        
        results = {
            "errors_detected": [],
            "errors_fixed": [],
            "errors_unfixed": [],
            "fix_attempts": 0,
            "success": False
        }
        
        for attempt in range(max_attempts):
            results["fix_attempts"] = attempt + 1
            
            # Detect errors
            errors = self._detect_errors(project_path)
            results["errors_detected"].extend(errors)
            
            if not errors:
                results["success"] = True
                break
            
            # Try to fix each error
            for error in errors:
                fix_result = self._fix_error(error, project_path)
                
                if fix_result["fixed"]:
                    results["errors_fixed"].append(fix_result)
                    self._learn_from_fix(error, fix_result)
                else:
                    results["errors_unfixed"].append(error)
            
            # If no errors fixed in this attempt, break
            fixed_count = len(results["errors_fixed"])
            if fixed_count == 0:
                break
        
        return results
    
    def _detect_errors(self, project_path: str) -> List[Dict]:
        """Detect errors in the project"""
        errors = []
        
        # Check for common file issues
        errors.extend(self._check_import_errors(project_path))
        errors.extend(self._check_syntax_errors(project_path))
        errors.extend(self._check_dependency_errors(project_path))
        errors.extend(self._check_build_errors(project_path))
        
        return errors
    
    def _check_import_errors(self, project_path: str) -> List[Dict]:
        """Check for import/module resolution errors"""
        errors = []
        
        # Check frontend source files
        src_path = os.path.join(project_path, "frontend", "src")
        if os.path.exists(src_path):
            for root, dirs, files in os.walk(src_path):
                for file in files:
                    if file.endswith(('.js', '.jsx', '.ts', '.tsx')):
                        file_path = os.path.join(root, file)
                        file_errors = self._check_file_imports(file_path)
                        errors.extend(file_errors)
        
        return errors
    
    def _check_file_imports(self, file_path: str) -> List[Dict]:
        """Check imports in a specific file"""
        errors = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check for import statements
            import_patterns = [
                r"import.*from\s+['\"]([^'\"]+)['\"]",
                r"require\(['\"]([^'\"]+)['\"]"
            ]
            
            for pattern in import_patterns:
                matches = re.findall(pattern, content)
                for module in matches:
                    if self._is_missing_module(module, file_path):
                        errors.append({
                            "type": "import_error",
                            "file": file_path,
                            "module": module,
                            "error": f"Cannot resolve module: {module}",
                            "fix_needed": True
                        })
        
        except Exception as e:
            self.logger.error(f"Error checking file {file_path}: {e}")
        
        return errors
    
    def _is_missing_module(self, module: str, file_path: str) -> bool:
        """Check if a module is missing"""
        # Skip relative imports
        if module.startswith('./') or module.startswith('../'):
            return False
        
        # Skip built-in modules
        built_in_modules = ['react', 'react-dom', 'fs', 'path', 'os']
        if module in built_in_modules:
            return False
        
        # Check if module exists in node_modules
        project_root = Path(file_path).parent
        while project_root.parent != project_root:
            node_modules = project_root / "node_modules" / module
            if node_modules.exists():
                return False
            project_root = project_root.parent
        
        return True
    
    def _check_syntax_errors(self, project_path: str) -> List[Dict]:
        """Check for syntax errors in files"""
        errors = []
        
        # Check JavaScript/TypeScript files
        for root, dirs, files in os.walk(project_path):
            for file in files:
                if file.endswith(('.js', '.jsx', '.ts', '.tsx')):
                    file_path = os.path.join(root, file)
                    file_errors = self._check_file_syntax(file_path)
                    errors.extend(file_errors)
        
        return errors
    
    def _check_file_syntax(self, file_path: str) -> List[Dict]:
        """Check syntax errors in a specific file"""
        errors = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check for common syntax issues
            syntax_checks = [
                (r'["\'][^"\']*$', "Unclosed string literal"),
                (r'[{(\[][^})\]]*$', "Unclosed bracket"),
                (r'[^;{}\[\]]\s*$', "Missing semicolon"),
            ]
            
            for pattern, error_msg in syntax_checks:
                if re.search(pattern, content.strip()):
                    errors.append({
                        "type": "syntax_error",
                        "file": file_path,
                        "error": error_msg,
                        "line": self._find_error_line(content, pattern),
                        "fix_needed": True
                    })
        
        except Exception as e:
            self.logger.error(f"Error checking syntax in {file_path}: {e}")
            return errors
        
        return errors
    
    def _find_error_line(self, content: str, pattern: str) -> int:
        """Find the line number of an error"""
        lines = content.split('\n')
        for i, line in enumerate(lines, 1):
            if re.search(pattern, line):
                return i
        return 1
    
    def _check_dependency_errors(self, project_path: str) -> List[Dict]:
        """Check for dependency-related errors"""
        errors = []
        
        # Check if package.json exists
        frontend_package = os.path.join(project_path, "frontend", "package.json")
        backend_package = os.path.join(project_path, "backend", "package.json")
        
        if not os.path.exists(frontend_package):
            errors.append({
                "type": "dependency_error",
                "file": frontend_package,
                "error": "package.json not found",
                "fix_needed": True
            })
        
        if not os.path.exists(backend_package):
            errors.append({
                "type": "dependency_error", 
                "file": backend_package,
                "error": "package.json not found",
                "fix_needed": True
            })
        
        # Check if node_modules exists
        frontend_node_modules = os.path.join(project_path, "frontend", "node_modules")
        if not os.path.exists(frontend_node_modules):
            errors.append({
                "type": "dependency_error",
                "file": "frontend",
                "error": "node_modules not found - dependencies not installed",
                "fix_needed": True
            })
        
        return errors
    
    def _check_build_errors(self, project_path: str) -> List[Dict]:
        """Check for build configuration errors"""
        errors = []
        
        # Check Vite config
        vite_config = os.path.join(project_path, "frontend", "vite.config.js")
        if not os.path.exists(vite_config):
            errors.append({
                "type": "build_error",
                "file": vite_config,
                "error": "vite.config.js not found",
                "fix_needed": True
            })
        
        # Check Tailwind config
        tailwind_config = os.path.join(project_path, "frontend", "tailwind.config.js")
        if not os.path.exists(tailwind_config):
            errors.append({
                "type": "build_error",
                "file": tailwind_config,
                "error": "tailwind.config.js not found",
                "fix_needed": True
            })
        
        return errors
    
    def _fix_error(self, error: Dict, project_path: str) -> Dict:
        """Attempt to fix a specific error"""
        fix_result = {
            "error": error,
            "fixed": False,
            "action_taken": "",
            "details": ""
        }
        
        try:
            if error["type"] == "import_error":
                fix_result = self._fix_import_error(error, project_path)
            elif error["type"] == "syntax_error":
                fix_result = self._fix_syntax_error(error, project_path)
            elif error["type"] == "dependency_error":
                fix_result = self._fix_dependency_error(error, project_path)
            elif error["type"] == "build_error":
                fix_result = self._fix_build_error(error, project_path)
        
        except Exception as e:
            self.logger.error(f"Error fixing {error}: {e}")
            fix_result["details"] = str(e)
        
        return fix_result
    
    def _fix_import_error(self, error: Dict, project_path: str) -> Dict:
        """Fix import/module resolution errors"""
        module = error["module"]
        file_path = error["file"]
        
        # Try to install missing dependency
        frontend_path = os.path.join(project_path, "frontend")
        
        if os.path.exists(frontend_path):
            # Determine the package manager
            if os.path.exists(os.path.join(frontend_path, "yarn.lock")):
                cmd = f"cd {frontend_path} && yarn add {module}"
            else:
                cmd = f"cd {frontend_path} && npm install {module}"
            
            try:
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                if result.returncode == 0:
                    return {
                        "error": error,
                        "fixed": True,
                        "action_taken": f"Installed missing dependency: {module}",
                        "details": result.stdout
                    }
            except Exception as e:
                pass
        
        return {
            "error": error,
            "fixed": False,
            "action_taken": "Could not fix import error",
            "details": f"Module {module} could not be installed"
        }
    
    def _fix_syntax_error(self, error: Dict, project_path: str) -> Dict:
        """Fix syntax errors"""
        file_path = error["file"]
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Simple syntax fixes
            fixed_content = content
            
            # Fix unclosed strings
            if "Unclosed string literal" in error["error"]:
                # Add closing quote if missing
                lines = fixed_content.split('\n')
                line_num = error.get("line", len(lines)) - 1
                if line_num < len(lines):
                    lines[line_num] = lines[line_num].rstrip() + '";'
                    fixed_content = '\n'.join(lines)
            
            # Fix unclosed brackets
            if "Unclosed bracket" in error["error"]:
                # Add missing closing bracket
                fixed_content += '\n}'
            
            # Write fixed content back
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(fixed_content)
            
            return {
                "error": error,
                "fixed": True,
                "action_taken": "Fixed syntax error",
                "details": f"Fixed syntax in {file_path}"
            }
        
        except Exception as e:
            return {
                "error": error,
                "fixed": False,
                "action_taken": "Could not fix syntax error",
                "details": str(e)
            }
    
    def _fix_dependency_error(self, error: Dict, project_path: str) -> Dict:
        """Fix dependency-related errors"""
        if "package.json not found" in error["error"]:
            return self._create_package_json(error, project_path)
        elif "node_modules not found" in error["error"]:
            return self._install_dependencies(error, project_path)
        
        return {
            "error": error,
            "fixed": False,
            "action_taken": "Could not fix dependency error",
            "details": "Unknown dependency error type"
        }
    
    def _create_package_json(self, error: Dict, project_path: str) -> Dict:
        """Create missing package.json files"""
        file_path = error["file"]
        
        try:
            if "frontend" in file_path:
                package_content = {
                    "name": "frontend",
                    "private": True,
                    "version": "0.0.0",
                    "type": "module",
                    "scripts": {
                        "dev": "vite",
                        "build": "vite build",
                        "lint": "eslint . --ext js,jsx --report-unused-disable-directives --max-warnings 0",
                        "preview": "vite preview"
                    },
                    "dependencies": {
                        "react": "^18.2.0",
                        "react-dom": "^18.2.0",
                        "react-router-dom": "^6.8.0",
                        "@reduxjs/toolkit": "^1.9.0",
                        "react-redux": "^8.0.0",
                        "axios": "^1.3.0"
                    },
                    "devDependencies": {
                        "@types/react": "^18.0.26",
                        "@types/react-dom": "^18.0.9",
                        "@vitejs/plugin-react": "^3.1.0",
                        "vite": "^4.0.0",
                        "eslint": "^8.32.0",
                        "eslint-plugin-react": "^7.32.0",
                        "eslint-plugin-react-hooks": "^4.6.0",
                        "eslint-plugin-react-refresh": "^0.3.4",
                        "tailwindcss": "^3.2.0",
                        "autoprefixer": "^10.4.13",
                        "postcss": "^8.4.21"
                    }
                }
            else:
                package_content = {
                    "name": "backend",
                    "version": "1.0.0",
                    "description": "Backend API",
                    "main": "server.js",
                    "scripts": {
                        "start": "node server.js",
                        "dev": "nodemon server.js"
                    },
                    "dependencies": {
                        "express": "^4.18.2",
                        "mongoose": "^7.0.0",
                        "cors": "^2.8.5",
                        "dotenv": "^16.0.3",
                        "jsonwebtoken": "^9.0.0",
                        "bcryptjs": "^2.4.3",
                        "helmet": "^6.0.1",
                        "express-rate-limit": "^6.7.0",
                        "joi": "^17.7.0",
                        "winston": "^3.8.2"
                    },
                    "devDependencies": {
                        "nodemon": "^2.0.20"
                    }
                }
            
            with open(file_path, 'w') as f:
                json.dump(package_content, f, indent=2)
            
            return {
                "error": error,
                "fixed": True,
                "action_taken": f"Created package.json at {file_path}",
                "details": "Package.json created with all required dependencies"
            }
        
        except Exception as e:
            return {
                "error": error,
                "fixed": False,
                "action_taken": "Could not create package.json",
                "details": str(e)
            }
    
    def _install_dependencies(self, error: Dict, project_path: str) -> Dict:
        """Install project dependencies"""
        frontend_path = os.path.join(project_path, "frontend")
        
        try:
            if os.path.exists(frontend_path):
                # Install frontend dependencies
                os.chdir(frontend_path)
                
                # Try npm first, then yarn
                for package_manager in ['npm', 'yarn']:
                    try:
                        cmd = f"{package_manager} install"
                        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                        if result.returncode == 0:
                            return {
                                "error": error,
                                "fixed": True,
                                "action_taken": f"Installed dependencies using {package_manager}",
                                "details": result.stdout
                            }
                    except:
                        continue
                
                return {
                    "error": error,
                    "fixed": False,
                    "action_taken": "Could not install dependencies",
                    "details": "Both npm and yarn failed"
                }
        
        except Exception as e:
            return {
                "error": error,
                "fixed": False,
                "action_taken": "Could not install dependencies",
                "details": str(e)
            }
    
    def _fix_build_error(self, error: Dict, project_path: str) -> Dict:
        """Fix build configuration errors"""
        file_path = error["file"]
        
        try:
            if "vite.config.js" in file_path:
                return self._create_vite_config(file_path)
            elif "tailwind.config.js" in file_path:
                return self._create_tailwind_config(file_path)
            
            return {
                "error": error,
                "fixed": False,
                "action_taken": "Could not fix build error",
                "details": "Unknown build error type"
            }
        
        except Exception as e:
            return {
                "error": error,
                "fixed": False,
                "action_taken": "Could not fix build error",
                "details": str(e)
            }
    
    def _create_vite_config(self, file_path: str) -> Dict:
        """Create Vite configuration file"""
        config_content = '''import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    proxy: {
      '/api': 'http://127.0.0.1:5000'
    }
  }
})'''
        
        try:
            with open(file_path, 'w') as f:
                f.write(config_content)
            
            return {
                "fixed": True,
                "action_taken": "Created vite.config.js",
                "details": "Vite configuration created"
            }
        except Exception as e:
            return {
                "fixed": False,
                "action_taken": "Could not create vite.config.js",
                "details": str(e)
            }
    
    def _create_tailwind_config(self, file_path: str) -> Dict:
        """Create Tailwind configuration file"""
        config_content = '''export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}'''
        
        try:
            with open(file_path, 'w') as f:
                f.write(config_content)
            
            return {
                "fixed": True,
                "action_taken": "Created tailwind.config.js",
                "details": "Tailwind configuration created"
            }
        except Exception as e:
            return {
                "fixed": False,
                "action_taken": "Could not create tailwind.config.js",
                "details": str(e)
            }
    
    def _learn_from_fix(self, error: Dict, fix_result: Dict):
        """Learn from successful fixes to improve future fixes"""
        error_type = error.get("type", "unknown")
        
        if error_type not in self.learning_data:
            self.learning_data[error_type] = {
                "fixes_attempted": 0,
                "fixes_successful": 0,
                "common_patterns": []
            }
        
        self.learning_data[error_type]["fixes_attempted"] += 1
        
        if fix_result["fixed"]:
            self.learning_data[error_type]["fixes_successful"] += 1
            
            # Store successful fix pattern
            pattern = {
                "error_pattern": error.get("error", ""),
                "successful_fix": fix_result.get("action_taken", ""),
                "timestamp": str(Path().cwd())
            }
            self.learning_data[error_type]["common_patterns"].append(pattern)
    
    def get_fix_statistics(self) -> Dict:
        """Get statistics about fix attempts and success rates"""
        stats = {}
        
        for error_type, data in self.learning_data.items():
            stats[error_type] = {
                "total_attempts": data["fixes_attempted"],
                "successful_fixes": data["fixes_successful"],
                "success_rate": data["fixes_successful"] / max(data["fixes_attempted"], 1),
                "common_patterns": data["common_patterns"][-5:]  # Last 5 patterns
            }
        
        return stats
    
    def generate_error_report(self, fix_results: Dict, language: str = "en") -> str:
        """Generate a bilingual error report"""
        
        if language == "te":  # Telugu
            return self._generate_telugu_report(fix_results)
        else:  # English
            return self._generate_english_report(fix_results)
    
    def _generate_english_report(self, fix_results: Dict) -> str:
        """Generate English error report"""
        report = "🔧 Auto Error Fix Report\n"
        report += "=" * 50 + "\n\n"
        
        report += f"Total Errors Detected: {len(fix_results['errors_detected'])}\n"
        report += f"Errors Fixed: {len(fix_results['errors_fixed'])}\n"
        report += f"Errors Unfixed: {len(fix_results['errors_unfixed'])}\n"
        report += f"Fix Attempts: {fix_results['fix_attempts']}\n\n"
        
        if fix_results['errors_fixed']:
            report += "✅ Fixed Errors:\n"
            for fix in fix_results['errors_fixed']:
                report += f"  • {fix['error']['error']} -> {fix['action_taken']}\n"
            report += "\n"
        
        if fix_results['errors_unfixed']:
            report += "❌ Unfixed Errors:\n"
            for error in fix_results['errors_unfixed']:
                report += f"  • {error['error']}\n"
            report += "\n"
        
        report += f"Overall Success: {'✅ YES' if fix_results['success'] else '❌ NO'}\n"
        
        return report
    
    def _generate_telugu_report(self, fix_results: Dict) -> str:
        """Generate Telugu error report"""
        report = "🔧 ఆటో ఎర్రర్ ఫిక్స్ రిపోర్ట్\n"
        report += "=" * 50 + "\n\n"
        
        report += f"మొత్తం ఎర్రర్లు కనుగొనబడ్డాయి: {len(fix_results['errors_detected'])}\n"
        report += f"ఫిక్స్ చేసిన ఎర్రర్లు: {len(fix_results['errors_fixed'])}\n"
        report += f"ఫిక్స్ చేయని ఎర్రర్లు: {len(fix_results['errors_unfixed'])}\n"
        report += f"ఫిక్స్ ప్రయత్నాలు: {fix_results['fix_attempts']}\n\n"
        
        if fix_results['errors_fixed']:
            report += "✅ ఫిక్స్ చేసిన ఎర్రర్లు:\n"
            for fix in fix_results['errors_fixed']:
                report += f"  • {fix['error']['error']} -> {fix['action_taken']}\n"
            report += "\n"
        
        if fix_results['errors_unfixed']:
            report += "❌ ఫిక్స్ చేయని ఎర్రర్లు:\n"
            for error in fix_results['errors_unfixed']:
                report += f"  • {error['error']}\n"
            report += "\n"
        
        report += f"మొత్తం విజయం: {'✅ అవును' if fix_results['success'] else '❌ కాదు'}\n"
        
        return report


# Singleton instance
auto_error_fixer = AutoErrorFixer()