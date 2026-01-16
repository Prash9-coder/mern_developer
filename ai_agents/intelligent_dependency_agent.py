#!/usr/bin/env python3
"""
Intelligent Dependency Management Agent
Provides automatic npm dependency installation, management, and conflict resolution
"""

import os
import json
import subprocess
import logging
import re
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from pathlib import Path
import requests
from packaging import version
import hashlib

class IntelligentDependencyManager:
    """
    Intelligent Dependency Management Agent
    
    Features:
    - Automatic dependency detection and installation
    - Version conflict resolution
    - Security vulnerability scanning
    - Dependency updates and optimization
    - Peer dependency management
    - Environment-specific dependency handling
    - Dependency tree analysis
    - Package recommendations
    - Automated dependency cleanup
    """
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.package_registries = {
            'npm': 'https://registry.npmjs.org',
            'yarn': 'https://registry.yarnpkg.com'
        }
        self.dependency_cache = {}
        self.security_advisories = []
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
        
        # Load security advisories
        self._load_security_advisories()
    
    def _load_security_advisories(self):
        """Load known security advisories"""
        try:
            # This would typically fetch from npm audit API
            # For now, we'll use a simplified set
            self.security_advisories = [
                {
                    'package': 'lodash',
                    'vulnerable_versions': ['<4.17.21'],
                    'severity': 'high',
                    'description': 'Prototype pollution vulnerability'
                },
                {
                    'package': 'serialize-javascript',
                    'vulnerable_versions': ['<6.0.0'],
                    'severity': 'critical',
                    'description': 'Code execution vulnerability'
                },
                {
                    'package': 'minimist',
                    'vulnerable_versions': ['<1.2.5'],
                    'severity': 'medium',
                    'description': 'Prototype pollution vulnerability'
                }
            ]
            self.logger.info(f"Loaded {len(self.security_advisories)} security advisories")
        except Exception as e:
            self.logger.error(f"Error loading security advisories: {e}")
    
    def analyze_project_dependencies(self, project_path: str) -> Dict:
        """
        Analyze project dependencies and identify issues
        
        Args:
            project_path: Path to the project
            
        Returns:
            Dictionary with dependency analysis
        """
        try:
            analysis = {
                'project_path': project_path,
                'package_json_exists': False,
                'dependencies': {},
                'dev_dependencies': {},
                'peer_dependencies': {},
                'optional_dependencies': {},
                'conflicts': [],
                'vulnerabilities': [],
                'outdated': [],
                'missing': [],
                'recommendations': [],
                'analysis_timestamp': datetime.now().isoformat()
            }
            
            # Check for package.json
            package_json_path = os.path.join(project_path, 'package.json')
            if not os.path.exists(package_json_path):
                analysis['error'] = 'package.json not found'
                return analysis
            
            analysis['package_json_exists'] = True
            
            # Parse package.json
            with open(package_json_path, 'r') as f:
                package_data = json.load(f)
            
            # Extract dependencies
            analysis['dependencies'] = package_data.get('dependencies', {})
            analysis['dev_dependencies'] = package_data.get('devDependencies', {})
            analysis['peer_dependencies'] = package_data.get('peerDependencies', {})
            analysis['optional_dependencies'] = package_data.get('optionalDependencies', {})
            
            # Analyze each dependency
            all_deps = {**analysis['dependencies'], **analysis['dev_dependencies']}
            
            for dep_name, dep_version in all_deps.items():
                dep_analysis = self._analyze_dependency(dep_name, dep_version, project_path)
                
                # Check for vulnerabilities
                if dep_analysis.get('vulnerable'):
                    analysis['vulnerabilities'].append({
                        'package': dep_name,
                        'version': dep_version,
                        'severity': dep_analysis['vulnerability_severity'],
                        'description': dep_analysis['vulnerability_description']
                    })
                
                # Check if outdated
                if dep_analysis.get('outdated'):
                    analysis['outdated'].append({
                        'package': dep_name,
                        'current': dep_version,
                        'latest': dep_analysis['latest_version'],
                        'major_change': dep_analysis['major_change']
                    })
                
                # Check for conflicts
                if dep_analysis.get('conflicts'):
                    analysis['conflicts'].extend(dep_analysis['conflicts'])
            
            # Identify missing dependencies
            analysis['missing'] = self._identify_missing_dependencies(project_path, package_data)
            
            # Generate recommendations
            analysis['recommendations'] = self._generate_dependency_recommendations(analysis)
            
            self.logger.info(f"Dependency analysis completed for {project_path}")
            
            return analysis
            
        except Exception as e:
            self.logger.error(f"Error analyzing dependencies: {e}")
            return {
                'project_path': project_path,
                'error': str(e),
                'analysis_timestamp': datetime.now().isoformat()
            }
    
    def _analyze_dependency(self, dep_name: str, dep_version: str, project_path: str) -> Dict:
        """Analyze individual dependency"""
        analysis = {
            'name': dep_name,
            'version': dep_version,
            'vulnerable': False,
            'vulnerability_severity': None,
            'vulnerability_description': None,
            'outdated': False,
            'latest_version': None,
            'major_change': False,
            'conflicts': []
        }
        
        try:
            # Check for known vulnerabilities
            for advisory in self.security_advisories:
                if advisory['package'] == dep_name:
                    if self._is_version_vulnerable(dep_version, advisory['vulnerable_versions']):
                        analysis['vulnerable'] = True
                        analysis['vulnerability_severity'] = advisory['severity']
                        analysis['vulnerability_description'] = advisory['description']
                        break
            
            # Check for latest version
            latest_info = self._get_latest_package_info(dep_name)
            if latest_info:
                analysis['latest_version'] = latest_info['version']
                
                # Check if outdated
                try:
                    current_ver = version.parse(dep_version.replace('^', '').replace('~', ''))
                    latest_ver = version.parse(analysis['latest_version'])
                    
                    if latest_ver > current_ver:
                        analysis['outdated'] = True
                        analysis['major_change'] = latest_ver.major > current_ver.major
                except Exception as e:
                    self.logger.warning(f"Version comparison error for {dep_name}: {e}")
            
            # Check for peer dependency conflicts
            conflicts = self._check_peer_dependency_conflicts(dep_name, dep_version, project_path)
            analysis['conflicts'] = conflicts
            
        except Exception as e:
            self.logger.error(f"Error analyzing dependency {dep_name}: {e}")
        
        return analysis
    
    def _is_version_vulnerable(self, current_version: str, vulnerable_versions: List[str]) -> bool:
        """Check if current version is vulnerable"""
        try:
            # Clean version string
            current_ver = version.parse(current_version.replace('^', '').replace('~', ''))
            
            for vuln_pattern in vulnerable_versions:
                if vuln_pattern.startswith('<'):
                    # Handle patterns like '<4.17.21'
                    threshold = version.parse(vuln_pattern[1:])
                    if current_ver < threshold:
                        return True
                elif vuln_pattern.startswith('<='):
                    # Handle patterns like '<=4.17.21'
                    threshold = version.parse(vuln_pattern[2:])
                    if current_ver <= threshold:
                        return True
                # Add more patterns as needed
                
        except Exception as e:
            self.logger.warning(f"Error checking vulnerability for version {current_version}: {e}")
        
        return False
    
    def _get_latest_package_info(self, package_name: str) -> Optional[Dict]:
        """Get latest package information from npm registry"""
        try:
            # Check cache first
            cache_key = f"npm:{package_name}"
            if cache_key in self.dependency_cache:
                cached_data = self.dependency_cache[cache_key]
                # Check if cache is still valid (1 hour)
                if (datetime.now() - cached_data['timestamp']).seconds < 3600:
                    return cached_data['data']
            
            # Fetch from npm registry
            response = requests.get(f"{self.package_registries['npm']}/{package_name}", timeout=10)
            response.raise_for_status()
            
            package_data = response.json()
            latest_info = {
                'version': package_data.get('dist-tags', {}).get('latest', 'unknown'),
                'description': package_data.get('description', ''),
                'homepage': package_data.get('homepage', ''),
                'repository': package_data.get('repository', {}),
                'license': package_data.get('license', 'unknown')
            }
            
            # Cache the result
            self.dependency_cache[cache_key] = {
                'data': latest_info,
                'timestamp': datetime.now()
            }
            
            return latest_info
            
        except Exception as e:
            self.logger.warning(f"Error fetching package info for {package_name}: {e}")
            return None
    
    def _check_peer_dependency_conflicts(self, dep_name: str, dep_version: str, project_path: str) -> List[Dict]:
        """Check for peer dependency conflicts"""
        conflicts = []
        
        try:
            # Get peer dependency requirements
            package_info = self._get_latest_package_info(dep_name)
            if not package_info:
                return conflicts
            
            # This would typically parse the package.json from the registry
            # and check against installed dependencies
            # For now, return empty conflicts list
            pass
            
        except Exception as e:
            self.logger.warning(f"Error checking peer dependencies for {dep_name}: {e}")
        
        return conflicts
    
    def _identify_missing_dependencies(self, project_path: str, package_data: Dict) -> List[str]:
        """Identify missing dependencies by analyzing code"""
        missing = []
        
        try:
            # Check for common import patterns in source files
            source_files = self._find_source_files(project_path)
            imports = self._extract_imports_from_files(source_files)
            
            # Check which imports are not in dependencies
            all_deps = set()
            all_deps.update(package_data.get('dependencies', {}).keys())
            all_deps.update(package_data.get('devDependencies', {}).keys())
            all_deps.update(package_data.get('peerDependencies', {}).keys())
            
            for imp in imports:
                if imp not in all_deps and not self._is_builtin_module(imp):
                    missing.append(imp)
            
        except Exception as e:
            self.logger.error(f"Error identifying missing dependencies: {e}")
        
        return list(set(missing))  # Remove duplicates
    
    def _find_source_files(self, project_path: str) -> List[str]:
        """Find source files in the project"""
        source_files = []
        
        try:
            # Common source directory patterns
            patterns = [
                'src/**/*.js',
                'src/**/*.jsx',
                'src/**/*.ts',
                'src/**/*.tsx',
                '**/*.js',
                '**/*.jsx',
                '**/*.ts',
                '**/*.tsx'
            ]
            
            for pattern in patterns:
                if os.name == 'nt':  # Windows
                    pattern = pattern.replace('/', '\\')
            
            # Walk through directories and find JS/TS files
            for root, dirs, files in os.walk(project_path):
                # Skip node_modules and other irrelevant directories
                dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['node_modules', 'build', 'dist', '__pycache__']]
                
                for file in files:
                    if file.endswith(('.js', '.jsx', '.ts', '.tsx')):
                        source_files.append(os.path.join(root, file))
                        
        except Exception as e:
            self.logger.error(f"Error finding source files: {e}")
        
        return source_files
    
    def _extract_imports_from_files(self, file_paths: List[str]) -> List[str]:
        """Extract import statements from source files"""
        imports = []
        
        import_patterns = [
            r"import\s+.*?from\s+['\"]([^'\"]+)['\"]",
            r"require\(['\"]([^'\"]+)['\"]\)",
            r"import\(['\"]([^'\"]+)['\"]\)"
        ]
        
        for file_path in file_paths:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                for pattern in import_patterns:
                    matches = re.findall(pattern, content)
                    for match in matches:
                        # Clean up the import path
                        import_path = match.split('/')[0]  # Get the package name
                        if import_path.startswith('@'):
                            # Handle scoped packages
                            import_path = '/'.join(match.split('/')[:2])
                        
                        if import_path and not import_path.startswith('.'):
                            imports.append(import_path)
                            
            except Exception as e:
                self.logger.warning(f"Error reading file {file_path}: {e}")
        
        return imports
    
    def _is_builtin_module(self, module_name: str) -> bool:
        """Check if module is a built-in Node.js module"""
        builtin_modules = {
            'fs', 'path', 'os', 'http', 'https', 'crypto', 'util', 'events',
            'stream', 'url', 'querystring', 'buffer', 'child_process', 'cluster',
            'dgram', 'dns', 'domain', 'module', 'net', 'readline', 'repl',
            'string_decoder', 'timers', 'tls', 'tty', 'v8', 'vm', 'zlib'
        }
        return module_name in builtin_modules
    
    def _generate_dependency_recommendations(self, analysis: Dict) -> List[Dict]:
        """Generate dependency recommendations"""
        recommendations = []
        
        # Vulnerability recommendations
        for vuln in analysis['vulnerabilities']:
            recommendations.append({
                'type': 'security',
                'priority': 'high',
                'package': vuln['package'],
                'action': 'update',
                'description': f"Update {vuln['package']} to fix security vulnerability",
                'severity': vuln['severity']
            })
        
        # Outdated dependency recommendations
        for outdated in analysis['outdated']:
            if outdated['major_change']:
                recommendations.append({
                    'type': 'update',
                    'priority': 'medium',
                    'package': outdated['package'],
                    'action': 'update-major',
                    'description': f"Major version update available for {outdated['package']}",
                    'current': outdated['current'],
                    'latest': outdated['latest']
                })
            else:
                recommendations.append({
                    'type': 'update',
                    'priority': 'low',
                    'package': outdated['package'],
                    'action': 'update-minor',
                    'description': f"Minor version update available for {outdated['package']}",
                    'current': outdated['current'],
                    'latest': outdated['latest']
                })
        
        # Missing dependency recommendations
        for missing in analysis['missing']:
            recommendations.append({
                'type': 'missing',
                'priority': 'high',
                'package': missing,
                'action': 'install',
                'description': f"Add missing dependency: {missing}"
            })
        
        # Cleanup recommendations
        if len(analysis['outdated']) > 5:
            recommendations.append({
                'type': 'cleanup',
                'priority': 'low',
                'action': 'update-all',
                'description': "Consider updating multiple outdated dependencies"
            })
        
        return recommendations
    
    def install_dependencies(self, project_path: str, options: Dict = None) -> Dict:
        """
        Install project dependencies with conflict resolution
        
        Args:
            project_path: Path to the project
            options: Installation options
            
        Returns:
            Dictionary with installation results
        """
        try:
            # Set default options
            default_options = {
                'package_manager': 'npm',  # or 'yarn'
                'install_production': False,
                'install_dev': True,
                'resolve_conflicts': True,
                'audit_security': True,
                'optimize_tree': True
            }
            
            options = {**default_options, **(options or {})}
            
            # Change to project directory
            original_cwd = os.getcwd()
            os.chdir(project_path)
            
            try:
                # Analyze current dependencies first
                analysis = self.analyze_project_dependencies(project_path)
                
                # Handle conflicts if requested
                if options['resolve_conflicts'] and analysis['conflicts']:
                    conflict_resolution = self._resolve_dependency_conflicts(analysis)
                    if not conflict_resolution['success']:
                        return conflict_resolution
                
                # Run security audit if requested
                if options['audit_security']:
                    audit_result = self._run_security_audit(project_path)
                    analysis['security_audit'] = audit_result
                
                # Install dependencies
                install_result = self._execute_dependency_installation(project_path, options)
                
                # Optimize dependency tree if requested
                if options['optimize_tree']:
                    optimize_result = self._optimize_dependency_tree(project_path)
                    install_result['optimization'] = optimize_result
                
                # Verify installation
                verification = self._verify_installation(project_path)
                install_result['verification'] = verification
                
                # Generate installation report
                report = {
                    'project_path': project_path,
                    'installation_timestamp': datetime.now().isoformat(),
                    'options_used': options,
                    'analysis': analysis,
                    'installation_result': install_result,
                    'status': 'success' if install_result.get('success') else 'failed'
                }
                
                self.logger.info(f"Dependency installation completed for {project_path}")
                
                return report
                
            finally:
                os.chdir(original_cwd)
                
        except Exception as e:
            self.logger.error(f"Error installing dependencies: {e}")
            return {
                'success': False,
                'error': str(e),
                'project_path': project_path
            }
    
    def _resolve_dependency_conflicts(self, analysis: Dict) -> Dict:
        """Resolve dependency conflicts"""
        try:
            resolutions = []
            
            for conflict in analysis['conflicts']:
                resolution = self._resolve_single_conflict(conflict)
                if resolution:
                    resolutions.append(resolution)
            
            # Apply resolutions
            for resolution in resolutions:
                if resolution['action'] == 'update':
                    self._update_dependency(resolution['package'], resolution['version'])
                elif resolution['action'] == 'remove':
                    self._remove_dependency(resolution['package'])
            
            return {
                'success': True,
                'conflicts_resolved': len(resolutions),
                'resolutions': resolutions
            }
            
        except Exception as e:
            self.logger.error(f"Error resolving conflicts: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _resolve_single_conflict(self, conflict: Dict) -> Optional[Dict]:
        """Resolve a single dependency conflict"""
        try:
            # This would implement conflict resolution logic
            # For now, return a simple resolution
            
            if conflict['type'] == 'version_conflict':
                return {
                    'package': conflict['package'],
                    'action': 'update',
                    'version': conflict['recommended_version']
                }
            elif conflict['type'] == 'peer_dependency_conflict':
                return {
                    'package': conflict['package'],
                    'action': 'remove',
                    'reason': 'peer_dependency_conflict'
                }
            
            return None
            
        except Exception as e:
            self.logger.error(f"Error resolving single conflict: {e}")
            return None
    
    def _run_security_audit(self, project_path: str) -> Dict:
        """Run npm/yarn security audit"""
        try:
            # Run npm audit
            result = subprocess.run(
                ['npm', 'audit', '--json'],
                cwd=project_path,
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.returncode == 0:
                audit_data = json.loads(result.stdout)
                return {
                    'success': True,
                    'vulnerabilities_found': len(audit_data.get('vulnerabilities', {})),
                    'audit_data': audit_data
                }
            else:
                return {
                    'success': False,
                    'error': result.stderr,
                    'returncode': result.returncode
                }
                
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'error': 'Security audit timed out'
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def _execute_dependency_installation(self, project_path: str, options: Dict) -> Dict:
        """Execute the actual dependency installation"""
        try:
            package_manager = options['package_manager']
            
            # Build installation command
            if package_manager == 'npm':
                cmd = ['npm', 'install']
                if options['install_production']:
                    cmd.append('--production')
            elif package_manager == 'yarn':
                cmd = ['yarn', 'install']
                if options['install_production']:
                    cmd.append('--prod')
            else:
                raise ValueError(f"Unsupported package manager: {package_manager}")
            
            # Run installation
            result = subprocess.run(
                cmd,
                cwd=project_path,
                capture_output=True,
                text=True,
                timeout=300  # 5 minutes timeout
            )
            
            return {
                'success': result.returncode == 0,
                'command': ' '.join(cmd),
                'stdout': result.stdout,
                'stderr': result.stderr,
                'returncode': result.returncode
            }
            
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'error': 'Installation timed out'
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def _optimize_dependency_tree(self, project_path: str) -> Dict:
        """Optimize the dependency tree"""
        try:
            # Run npm audit fix to resolve minor issues
            result = subprocess.run(
                ['npm', 'audit', 'fix', '--force'],
                cwd=project_path,
                capture_output=True,
                text=True,
                timeout=120
            )
            
            # Run npm dedupe to remove duplicates
            dedupe_result = subprocess.run(
                ['npm', 'dedupe'],
                cwd=project_path,
                capture_output=True,
                text=True,
                timeout=120
            )
            
            return {
                'audit_fix_success': result.returncode == 0,
                'dedupe_success': dedupe_result.returncode == 0,
                'audit_output': result.stdout,
                'dedupe_output': dedupe_result.stdout
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def _verify_installation(self, project_path: str) -> Dict:
        """Verify that dependencies were installed correctly"""
        try:
            # Check if node_modules exists
            node_modules_path = os.path.join(project_path, 'node_modules')
            if not os.path.exists(node_modules_path):
                return {
                    'success': False,
                    'error': 'node_modules directory not found'
                }
            
            # Check if package-lock.json or yarn.lock exists
            lock_file_found = os.path.exists(os.path.join(project_path, 'package-lock.json')) or \
                             os.path.exists(os.path.join(project_path, 'yarn.lock'))
            
            # List installed packages
            result = subprocess.run(
                ['npm', 'list', '--depth=0', '--json'],
                cwd=project_path,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            package_count = 0
            if result.returncode == 0:
                try:
                    list_data = json.loads(result.stdout)
                    package_count = len(list_data.get('dependencies', {}))
                except json.JSONDecodeError:
                    pass
            
            return {
                'success': True,
                'node_modules_exists': True,
                'lock_file_found': lock_file_found,
                'packages_installed': package_count
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def update_dependencies(self, project_path: str, options: Dict = None) -> Dict:
        """
        Update project dependencies
        
        Args:
            project_path: Path to the project
            options: Update options
            
        Returns:
            Dictionary with update results
        """
        try:
            default_options = {
                'package_manager': 'npm',
                'update_type': 'patch',  # patch, minor, major, or 'all'
                'dry_run': False,
                'backup': True
            }
            
            options = {**default_options, **(options or {})}
            
            # Analyze current dependencies
            analysis = self.analyze_project_dependencies(project_path)
            
            # Create backup if requested
            if options['backup']:
                backup_result = self._create_dependency_backup(project_path)
                if not backup_result['success']:
                    return backup_result
            
            # Perform updates
            update_results = []
            
            for outdated in analysis['outdated']:
                if self._should_update_package(outdated, options):
                    update_result = self._update_single_package(
                        project_path, 
                        outdated['package'], 
                        options['update_type']
                    )
                    update_results.append(update_result)
            
            # Verify updates
            verification = self._verify_installation(project_path)
            
            return {
                'success': True,
                'packages_updated': len(update_results),
                'update_results': update_results,
                'verification': verification,
                'analysis': analysis,
                'update_timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            self.logger.error(f"Error updating dependencies: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _should_update_package(self, outdated: Dict, options: Dict) -> bool:
        """Determine if a package should be updated"""
        update_type = options['update_type']
        
        if update_type == 'all':
            return True
        elif update_type == 'patch' and not outdated['major_change']:
            return True
        elif update_type == 'minor' and not outdated['major_change']:
            return True
        elif update_type == 'major' and outdated['major_change']:
            return True
        
        return False
    
    def _update_single_package(self, project_path: str, package_name: str, update_type: str) -> Dict:
        """Update a single package"""
        try:
            # Determine update command based on type
            if update_type == 'major':
                cmd = ['npm', 'install', f'{package_name}@latest']
            elif update_type == 'minor':
                cmd = ['npm', 'install', f'{package_name}@^']
            else:  # patch or default
                cmd = ['npm', 'install', f'{package_name}@~']
            
            result = subprocess.run(
                cmd,
                cwd=project_path,
                capture_output=True,
                text=True,
                timeout=120
            )
            
            return {
                'package': package_name,
                'command': ' '.join(cmd),
                'success': result.returncode == 0,
                'stdout': result.stdout,
                'stderr': result.stderr
            }
            
        except Exception as e:
            return {
                'package': package_name,
                'success': False,
                'error': str(e)
            }
    
    def _create_dependency_backup(self, project_path: str) -> Dict:
        """Create a backup of current dependencies"""
        try:
            import shutil
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"dependencies_backup_{timestamp}"
            backup_path = os.path.join(project_path, '.backups', backup_name)
            
            os.makedirs(os.path.dirname(backup_path), exist_ok=True)
            
            # Copy package.json and lock files
            files_to_backup = ['package.json', 'package-lock.json', 'yarn.lock']
            
            for file_name in files_to_backup:
                src = os.path.join(project_path, file_name)
                if os.path.exists(src):
                    dst = os.path.join(backup_path, file_name)
                    shutil.copy2(src, dst)
            
            # Copy node_modules if it exists
            node_modules_src = os.path.join(project_path, 'node_modules')
            if os.path.exists(node_modules_src):
                node_modules_dst = os.path.join(backup_path, 'node_modules')
                shutil.copytree(node_modules_src, node_modules_dst, ignore=shutil.ignore_patterns('.cache', '.staging'))
            
            return {
                'success': True,
                'backup_path': backup_path,
                'timestamp': timestamp
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def generate_dependency_report(self, project_path: str) -> Dict:
        """
        Generate comprehensive dependency report
        
        Args:
            project_path: Path to the project
            
        Returns:
            Dictionary with dependency report
        """
        try:
            analysis = self.analyze_project_dependencies(project_path)
            
            # Calculate metrics
            total_deps = len(analysis['dependencies']) + len(analysis['dev_dependencies'])
            vuln_count = len(analysis['vulnerabilities'])
            outdated_count = len(analysis['outdated'])
            
            # Generate recommendations
            security_score = max(0, 100 - (vuln_count * 20))  # Simple scoring
            maintenance_score = max(0, 100 - (outdated_count * 5))
            overall_score = (security_score + maintenance_score) / 2
            
            # Generate report
            report = {
                'project_path': project_path,
                'report_timestamp': datetime.now().isoformat(),
                'summary': {
                    'total_dependencies': total_deps,
                    'production_dependencies': len(analysis['dependencies']),
                    'dev_dependencies': len(analysis['dev_dependencies']),
                    'vulnerabilities': vuln_count,
                    'outdated_packages': outdated_count,
                    'missing_dependencies': len(analysis['missing']),
                    'security_score': security_score,
                    'maintenance_score': maintenance_score,
                    'overall_score': overall_score
                },
                'details': analysis,
                'recommendations': {
                    'immediate_actions': [r for r in analysis['recommendations'] if r['priority'] == 'high'],
                    'planned_actions': [r for r in analysis['recommendations'] if r['priority'] in ['medium', 'low']],
                    'all_recommendations': analysis['recommendations']
                }
            }
            
            return report
            
        except Exception as e:
            self.logger.error(f"Error generating dependency report: {e}")
            return {
                'success': False,
                'error': str(e),
                'project_path': project_path
            }
    
    # Additional helper methods for dependency management
    
    def _update_dependency(self, package_name: str, version: str):
        """Update a specific dependency"""
        try:
            cmd = ['npm', 'install', f'{package_name}@{version}']
            subprocess.run(cmd, check=True, capture_output=True)
        except Exception as e:
            self.logger.error(f"Error updating dependency {package_name}: {e}")
    
    def _remove_dependency(self, package_name: str):
        """Remove a specific dependency"""
        try:
            cmd = ['npm', 'uninstall', package_name]
            subprocess.run(cmd, check=True, capture_output=True)
        except Exception as e:
            self.logger.error(f"Error removing dependency {package_name}: {e}")


# Singleton instance
intelligent_dependency_manager = IntelligentDependencyManager()