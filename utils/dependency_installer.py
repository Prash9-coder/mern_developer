import subprocess
import os
from typing import Dict, List


class DependencyInstaller:
    def __init__(self):
        self.installed_packages: List[str] = []

    # --------------------------------------------------
    # CORE INSTALLER
    # --------------------------------------------------

    def install_npm_dependencies(self, project_path: str, is_frontend: bool = False) -> Dict:
        """
        Install npm dependencies for frontend or backend with enhanced error handling
        """
        target = "frontend" if is_frontend else "backend"
        work_dir = os.path.join(project_path, target)

        print(f"📦 Installing {target} dependencies...")
        print(f"   Working directory: {work_dir}")

        # Safety checks
        if not self.check_node_installed() or not self.check_npm_installed():
            print(f"   ❌ Node.js or npm is not installed")
            return {
                "success": False,
                "error": "Node.js or npm is not installed"
            }

        package_json = os.path.join(work_dir, "package.json")
        if not os.path.isfile(package_json):
            print(f"   ❌ package.json not found in {target}")
            return {
                "success": False,
                "error": f"package.json not found in {target}"
            }

        # Check if node_modules already exists
        node_modules = os.path.join(work_dir, "node_modules")
        if os.path.exists(node_modules):
            print(f"   📁 node_modules already exists, updating...")
        else:
            print(f"   🆕 Installing dependencies for the first time...")

        try:
            # Use npm ci if node_modules exists, otherwise npm install
            cmd = ["npm", "ci"] if os.path.exists(node_modules) else ["npm", "install"]
            print(f"   Running: {' '.join(cmd)}")
            
            result = subprocess.run(
                cmd,
                cwd=work_dir,
                capture_output=True,
                text=True,
                timeout=300
            )

            if result.returncode == 0:
                self._extract_installed_packages(package_json)
                print(f"   ✅ {target.capitalize()} dependencies installed successfully")
                print(f"   📊 Installed {len(self.installed_packages)} packages")
                return {
                    "success": True,
                    "output": result.stdout,
                    "installed_count": len(self.installed_packages)
                }
            else:
                print(f"   ❌ npm install failed with return code {result.returncode}")
                print(f"   📝 STDOUT: {result.stdout[:200]}...")
                print(f"   📝 STDERR: {result.stderr[:200]}...")
                
                # Try fallback with npm install
                print(f"   🔄 Trying fallback with npm install...")
                fallback_result = subprocess.run(
                    ["npm", "install"],
                    cwd=work_dir,
                    capture_output=True,
                    text=True,
                    timeout=300
                )
                
                if fallback_result.returncode == 0:
                    print(f"   ✅ Fallback installation successful")
                    return {
                        "success": True,
                        "output": fallback_result.stdout,
                        "installed_count": len(self.installed_packages)
                    }
                else:
                    print(f"   ❌ Fallback also failed")
                    return {
                        "success": False,
                        "error": result.stderr,
                        "stdout": result.stdout,
                        "fallback_error": fallback_result.stderr
                    }

        except subprocess.TimeoutExpired:
            print(f"   ⏰ npm install timeout exceeded (300s)")
            return {
                "success": False,
                "error": "npm install timeout exceeded"
            }
        except Exception as e:
            print(f"   💥 Exception during npm install: {e}")
            return {
                "success": False,
                "error": str(e)
            }

    # --------------------------------------------------
    # SINGLE PACKAGE INSTALL
    # --------------------------------------------------

    def install_single_package(
        self,
        package_name: str,
        project_path: str,
        is_frontend: bool = False,
        is_dev: bool = False
    ) -> bool:
        target = "frontend" if is_frontend else "backend"
        work_dir = os.path.join(project_path, target)

        if not os.path.isdir(work_dir):
            print(f"❌ Invalid path: {work_dir}")
            return False

        cmd = ["npm", "install", package_name]
        if is_dev:
            cmd.append("--save-dev")

        print(f"📦 Installing {package_name} in {target}...")

        try:
            result = subprocess.run(
                cmd,
                cwd=work_dir,
                capture_output=True,
                text=True,
                timeout=120
            )

            if result.returncode == 0:
                self.installed_packages.append(package_name)
                print(f"✅ Installed {package_name}")
                return True

            print(f"❌ Failed to install {package_name}")
            return False

        except Exception as e:
            print(f"❌ Error installing {package_name}: {e}")
            return False

    # --------------------------------------------------
    # ENV CHECKS
    # --------------------------------------------------

    def check_npm_installed(self) -> bool:
        try:
            result = subprocess.run(
                ["npm", "--version"],
                capture_output=True,
                text=True
            )
            return result.returncode == 0
        except Exception:
            return False

    def check_node_installed(self) -> bool:
        try:
            result = subprocess.run(
                ["node", "--version"],
                capture_output=True,
                text=True
            )
            return result.returncode == 0
        except Exception:
            return False

    # --------------------------------------------------
    # INTERNAL HELPERS
    # --------------------------------------------------

    def _extract_installed_packages(self, package_json_path: str):
        """
        Extract dependencies from package.json
        """
        try:
            import json
            with open(package_json_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            deps = data.get("dependencies", {})
            dev_deps = data.get("devDependencies", {})

            for pkg in list(deps.keys()) + list(dev_deps.keys()):
                if pkg not in self.installed_packages:
                    self.installed_packages.append(pkg)

        except Exception:
            pass
