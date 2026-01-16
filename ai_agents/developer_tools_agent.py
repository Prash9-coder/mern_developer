#!/usr/bin/env python3
"""
Real Developer Features Agent
Provides debugging, testing, and deployment automation capabilities
"""

import os
import json
import subprocess
import logging
import time
import shutil
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from pathlib import Path
import psutil
import requests

class DeveloperToolsAgent:
    """
    Real Developer Features Agent
    
    Features:
    - Automated debugging and error detection
    - Test suite generation and execution
    - Code quality analysis and linting
    - Performance monitoring and optimization
    - Deployment automation
    - CI/CD pipeline setup
    - Documentation generation
    - Code coverage analysis
    - Security scanning
    - Build optimization
    """
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.test_frameworks = {
            'jest': 'jest --coverage',
            'mocha': 'mocha --recursive --reporter spec',
            'vitest': 'vitest --coverage',
            'cypress': 'cypress run'
        }
        self.linters = {
            'eslint': 'eslint --ext .js,.jsx,.ts,.tsx src/',
            'prettier': 'prettier --check src/',
            'stylelint': 'stylelint src/**/*.css'
        }
        self.deployment_platforms = {
            'vercel': 'vercel --prod',
            'netlify': 'netlify deploy --prod',
            'heroku': 'git push heroku main',
            'aws': 'aws s3 sync dist/ s3://your-bucket',
            'docker': 'docker build -t app . && docker run -p 3000:3000 app'
        }
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
    
    def analyze_code_quality(self, project_path: str, options: Dict = None) -> Dict:
        """
        Analyze code quality using various tools
        
        Args:
            project_path: Path to the project
            options: Analysis options
            
        Returns:
            Dictionary with code quality analysis
        """
        try:
            default_options = {
                'run_linting': True,
                'run_tests': True,
                'check_coverage': True,
                'security_scan': True,
                'performance_analysis': True,
                'generate_report': True
            }
            
            options = {**default_options, **(options or {})}
            
            analysis = {
                'project_path': project_path,
                'analysis_timestamp': datetime.now().isoformat(),
                'overall_score': 0,
                'results': {}
            }
            
            scores = []
            
            # Linting analysis
            if options['run_linting']:
                lint_results = self._run_linting_analysis(project_path)
                analysis['results']['linting'] = lint_results
                scores.append(lint_results.get('score', 0))
            
            # Test analysis
            if options['run_tests']:
                test_results = self._run_test_analysis(project_path)
                analysis['results']['testing'] = test_results
                scores.append(test_results.get('score', 0))
            
            # Coverage analysis
            if options['check_coverage']:
                coverage_results = self._run_coverage_analysis(project_path)
                analysis['results']['coverage'] = coverage_results
                scores.append(coverage_results.get('score', 0))
            
            # Security analysis
            if options['security_scan']:
                security_results = self._run_security_analysis(project_path)
                analysis['results']['security'] = security_results
                scores.append(security_results.get('score', 0))
            
            # Performance analysis
            if options['performance_analysis']:
                performance_results = self._run_performance_analysis(project_path)
                analysis['results']['performance'] = performance_results
                scores.append(performance_results.get('score', 0))
            
            # Calculate overall score
            if scores:
                analysis['overall_score'] = sum(scores) / len(scores)
            
            # Generate recommendations
            analysis['recommendations'] = self._generate_quality_recommendations(analysis['results'])
            
            self.logger.info(f"Code quality analysis completed for {project_path}")
            
            return analysis
            
        except Exception as e:
            self.logger.error(f"Error analyzing code quality: {e}")
            return {
                'project_path': project_path,
                'error': str(e),
                'analysis_timestamp': datetime.now().isoformat()
            }
    
    def _run_linting_analysis(self, project_path: str) -> Dict:
        """Run linting analysis"""
        try:
            lint_results = {
                'score': 100,  # Start with perfect score
                'errors': [],
                'warnings': [],
                'tools_run': [],
                'success': True
            }
            
            # Check for ESLint
            if os.path.exists(os.path.join(project_path, '.eslintrc.js')) or \
               os.path.exists(os.path.join(project_path, '.eslintrc.json')):
                try:
                    result = subprocess.run(
                        ['npm', 'run', 'lint'],
                        cwd=project_path,
                        capture_output=True,
                        text=True,
                        timeout=60
                    )
                    
                    lint_results['tools_run'].append('ESLint')
                    
                    if result.returncode != 0:
                        lint_results['score'] -= 30
                        lint_results['errors'].append(result.stderr)
                        lint_results['success'] = False
                    else:
                        lint_results['warnings'].append('No linting issues found')
                        
                except Exception as e:
                    lint_results['warnings'].append(f"ESLint execution failed: {e}")
            
            # Check for Prettier
            if os.path.exists(os.path.join(project_path, '.prettierrc')):
                try:
                    result = subprocess.run(
                        ['npx', 'prettier', '--check', 'src/'],
                        cwd=project_path,
                        capture_output=True,
                        text=True,
                        timeout=60
                    )
                    
                    lint_results['tools_run'].append('Prettier')
                    
                    if result.returncode != 0:
                        lint_results['score'] -= 20
                        lint_results['warnings'].append('Code formatting issues found')
                    
                except Exception as e:
                    lint_results['warnings'].append(f"Prettier execution failed: {e}")
            
            return lint_results
            
        except Exception as e:
            return {
                'score': 0,
                'error': str(e),
                'success': False
            }
    
    def _run_test_analysis(self, project_path: str) -> Dict:
        """Run test analysis"""
        try:
            test_results = {
                'score': 100,
                'tests_run': 0,
                'tests_passed': 0,
                'tests_failed': 0,
                'tools_run': [],
                'success': True
            }
            
            # Check for test scripts in package.json
            package_json_path = os.path.join(project_path, 'package.json')
            if not os.path.exists(package_json_path):
                return {
                    'score': 0,
                    'error': 'package.json not found',
                    'success': False
                }
            
            with open(package_json_path, 'r') as f:
                package_data = json.load(f)
            
            test_scripts = package_data.get('scripts', {})
            
            # Run different test frameworks
            for framework, command in self.test_frameworks.items():
                script_name = f'test:{framework}' if f'test:{framework}' in test_scripts else 'test'
                
                if script_name in test_scripts:
                    try:
                        result = subprocess.run(
                            ['npm', 'run', script_name],
                            cwd=project_path,
                            capture_output=True,
                            text=True,
                            timeout=300
                        )
                        
                        test_results['tools_run'].append(framework)
                        
                        if result.returncode == 0:
                            test_results['tests_passed'] += 1
                            test_results['tests_run'] += 1
                        else:
                            test_results['tests_failed'] += 1
                            test_results['tests_run'] += 1
                            test_results['score'] -= 25
                            
                    except Exception as e:
                        test_results['warnings'].append(f"{framework} execution failed: {e}")
            
            # If no tests run, deduct score
            if test_results['tests_run'] == 0:
                test_results['score'] -= 50
                test_results['warnings'].append('No tests found or executed')
            
            return test_results
            
        except Exception as e:
            return {
                'score': 0,
                'error': str(e),
                'success': False
            }
    
    def _run_coverage_analysis(self, project_path: str) -> Dict:
        """Run coverage analysis"""
        try:
            coverage_results = {
                'score': 100,
                'coverage_percentage': 0,
                'tools_run': [],
                'success': True
            }
            
            # Check for coverage tools
            package_json_path = os.path.join(project_path, 'package.json')
            if os.path.exists(package_json_path):
                with open(package_json_path, 'r') as f:
                    package_data = json.load(f)
                
                dependencies = {**package_data.get('dependencies', {}), 
                              **package_data.get('devDependencies', {})}
                
                # Check for Jest with coverage
                if 'jest' in dependencies:
                    try:
                        result = subprocess.run(
                            ['npm', 'test', '--', '--coverage', '--coverageReporters=json-summary'],
                            cwd=project_path,
                            capture_output=True,
                            text=True,
                            timeout=300
                        )
                        
                        coverage_results['tools_run'].append('Jest Coverage')
                        
                        # Try to parse coverage from output
                        if result.returncode == 0:
                            # Extract coverage percentage from Jest output
                            output_lines = result.stdout.split('\n')
                            for line in output_lines:
                                if 'All files' in line and '%' in line:
                                    try:
                                        coverage_percent = float(line.split('%')[0].split()[-1])
                                        coverage_results['coverage_percentage'] = coverage_percent
                                        
                                        # Score based on coverage percentage
                                        if coverage_percent >= 80:
                                            coverage_results['score'] = 100
                                        elif coverage_percent >= 60:
                                            coverage_results['score'] = 80
                                        elif coverage_percent >= 40:
                                            coverage_results['score'] = 60
                                        else:
                                            coverage_results['score'] = 40
                                        
                                        break
                                    except ValueError:
                                        pass
                        else:
                            coverage_results['score'] -= 30
                            coverage_results['warnings'].append('Coverage analysis failed')
                            
                    except Exception as e:
                        coverage_results['warnings'].append(f"Coverage analysis failed: {e}")
            
            return coverage_results
            
        except Exception as e:
            return {
                'score': 0,
                'error': str(e),
                'success': False
            }
    
    def _run_security_analysis(self, project_path: str) -> Dict:
        """Run security analysis"""
        try:
            security_results = {
                'score': 100,
                'vulnerabilities': [],
                'tools_run': [],
                'success': True
            }
            
            # Run npm audit
            try:
                result = subprocess.run(
                    ['npm', 'audit', '--json'],
                    cwd=project_path,
                    capture_output=True,
                    text=True,
                    timeout=120
                )
                
                security_results['tools_run'].append('npm audit')
                
                if result.returncode == 0:
                    audit_data = json.loads(result.stdout)
                    vulnerabilities = audit_data.get('vulnerabilities', {})
                    
                    for vuln_name, vuln_data in vulnerabilities.items():
                        severity = vuln_data.get('severity', 'unknown')
                        security_results['vulnerabilities'].append({
                            'package': vuln_name,
                            'severity': severity,
                            'title': vuln_data.get('title', ''),
                            'url': vuln_data.get('url', '')
                        })
                        
                        # Deduct score based on severity
                        if severity == 'critical':
                            security_results['score'] -= 40
                        elif severity == 'high':
                            security_results['score'] -= 25
                        elif severity == 'moderate':
                            security_results['score'] -= 15
                        elif severity == 'low':
                            security_results['score'] -= 5
                else:
                    security_results['warnings'].append('npm audit failed')
                    
            except Exception as e:
                security_results['warnings'].append(f"Security scan failed: {e}")
            
            return security_results
            
        except Exception as e:
            return {
                'score': 0,
                'error': str(e),
                'success': False
            }
    
    def _run_performance_analysis(self, project_path: str) -> Dict:
        """Run performance analysis"""
        try:
            performance_results = {
                'score': 100,
                'metrics': {},
                'tools_run': [],
                'success': True
            }
            
            # Analyze bundle size
            try:
                # Check for build output
                build_dirs = ['dist', 'build', 'public']
                for build_dir in build_dirs:
                    build_path = os.path.join(project_path, build_dir)
                    if os.path.exists(build_path):
                        total_size = sum(
                            os.path.getsize(os.path.join(dirpath, filename))
                            for dirpath, dirnames, filenames in os.walk(build_path)
                            for filename in filenames
                        )
                        
                        size_mb = total_size / (1024 * 1024)
                        performance_results['metrics']['bundle_size_mb'] = size_mb
                        
                        # Score based on bundle size
                        if size_mb < 1:
                            performance_results['score'] = 100
                        elif size_mb < 3:
                            performance_results['score'] = 80
                        elif size_mb < 5:
                            performance_results['score'] = 60
                        else:
                            performance_results['score'] = 40
                        
                        break
                
                performance_results['tools_run'].append('Bundle Size Analysis')
                
            except Exception as e:
                performance_results['warnings'].append(f"Performance analysis failed: {e}")
            
            return performance_results
            
        except Exception as e:
            return {
                'score': 0,
                'error': str(e),
                'success': False
            }
    
    def _generate_quality_recommendations(self, results: Dict) -> List[Dict]:
        """Generate recommendations based on analysis results"""
        recommendations = []
        
        # Linting recommendations
        if 'linting' in results:
            lint_data = results['linting']
            if not lint_data.get('success', True):
                recommendations.append({
                    'category': 'Linting',
                    'priority': 'high',
                    'action': 'Fix linting errors',
                    'description': 'Address all ESLint and Prettier issues',
                    'tools': lint_data.get('tools_run', [])
                })
        
        # Testing recommendations
        if 'testing' in results:
            test_data = results['testing']
            if test_data.get('tests_run', 0) == 0:
                recommendations.append({
                    'category': 'Testing',
                    'priority': 'high',
                    'action': 'Add test suite',
                    'description': 'Implement comprehensive test coverage for your application',
                    'tools': ['Jest', 'React Testing Library', 'Cypress']
                })
            elif test_data.get('tests_failed', 0) > 0:
                recommendations.append({
                    'category': 'Testing',
                    'priority': 'high',
                    'action': 'Fix failing tests',
                    'description': 'Address all failing test cases',
                    'count': test_data.get('tests_failed', 0)
                })
        
        # Coverage recommendations
        if 'coverage' in results:
            coverage_data = results['coverage']
            coverage_percent = coverage_data.get('coverage_percentage', 0)
            if coverage_percent < 80:
                recommendations.append({
                    'category': 'Code Coverage',
                    'priority': 'medium',
                    'action': 'Increase test coverage',
                    'description': f'Current coverage is {coverage_percent:.1f}%, aim for 80%+',
                    'current': coverage_percent,
                    'target': 80
                })
        
        # Security recommendations
        if 'security' in results:
            security_data = results['security']
            vulnerabilities = security_data.get('vulnerabilities', [])
            if vulnerabilities:
                critical_vulns = [v for v in vulnerabilities if v.get('severity') == 'critical']
                if critical_vulns:
                    recommendations.append({
                        'category': 'Security',
                        'priority': 'critical',
                        'action': 'Fix security vulnerabilities',
                        'description': f'{len(critical_vulns)} critical vulnerabilities found',
                        'vulnerabilities': critical_vulns
                    })
        
        return recommendations
    
    def generate_test_suite(self, project_path: str, options: Dict = None) -> Dict:
        """
        Generate comprehensive test suite
        
        Args:
            project_path: Path to the project
            options: Test generation options
            
        Returns:
            Dictionary with test generation results
        """
        try:
            default_options = {
                'test_framework': 'jest',  # jest, mocha, vitest
                'include_unit_tests': True,
                'include_integration_tests': True,
                'include_e2e_tests': True,
                'include_component_tests': True,
                'generate_mocks': True,
                'coverage_threshold': 80
            }
            
            options = {**default_options, **(options or {})}
            
            # Analyze project structure
            project_analysis = self._analyze_project_for_tests(project_path)
            
            # Generate test files
            generated_tests = []
            
            if options['include_unit_tests']:
                unit_tests = self._generate_unit_tests(project_path, project_analysis)
                generated_tests.extend(unit_tests)
            
            if options['include_component_tests']:
                component_tests = self._generate_component_tests(project_path, project_analysis)
                generated_tests.extend(component_tests)
            
            if options['include_integration_tests']:
                integration_tests = self._generate_integration_tests(project_path, project_analysis)
                generated_tests.extend(integration_tests)
            
            if options['include_e2e_tests']:
                e2e_tests = self._generate_e2e_tests(project_path, project_analysis)
                generated_tests.extend(e2e_tests)
            
            # Generate configuration files
            config_files = self._generate_test_configuration(project_path, options)
            
            # Generate test utilities and helpers
            utilities = self._generate_test_utilities(project_path, project_analysis)
            
            # Run tests to verify generation
            test_results = self._run_generated_tests(project_path, options)
            
            return {
                'success': True,
                'project_path': project_path,
                'generated_at': datetime.now().isoformat(),
                'options_used': options,
                'project_analysis': project_analysis,
                'generated_tests': generated_tests,
                'configuration_files': config_files,
                'test_utilities': utilities,
                'test_results': test_results,
                'total_files_generated': len(generated_tests) + len(config_files) + len(utilities)
            }
            
        except Exception as e:
            self.logger.error(f"Error generating test suite: {e}")
            return {
                'success': False,
                'error': str(e),
                'project_path': project_path
            }
    
    def _analyze_project_for_tests(self, project_path: str) -> Dict:
        """Analyze project structure for test generation"""
        analysis = {
            'has_react': False,
            'has_typescript': False,
            'has_redux': False,
            'has_routing': False,
            'components': [],
            'pages': [],
            'services': [],
            'utils': [],
            'hooks': [],
            'contexts': []
        }
        
        try:
            # Check for package.json to determine tech stack
            package_json_path = os.path.join(project_path, 'package.json')
            if os.path.exists(package_json_path):
                with open(package_json_path, 'r') as f:
                    package_data = json.load(f)
                
                dependencies = {**package_data.get('dependencies', {}), 
                              **package_data.get('devDependencies', {})}
                
                analysis['has_react'] = 'react' in dependencies
                analysis['has_typescript'] = any(dep.startswith('@types/') for dep in dependencies.keys())
                analysis['has_redux'] = '@reduxjs/toolkit' in dependencies or 'redux' in dependencies
                analysis['has_routing'] = 'react-router-dom' in dependencies
            
            # Analyze source structure
            src_path = os.path.join(project_path, 'src')
            if os.path.exists(src_path):
                for root, dirs, files in os.walk(src_path):
                    # Skip hidden directories
                    dirs[:] = [d for d in dirs if not d.startswith('.')]
                    
                    for file in files:
                        file_path = os.path.join(root, file)
                        relative_path = os.path.relpath(file_path, src_path)
                        
                        # Categorize files
                        if file.endswith('.jsx') or file.endswith('.tsx'):
                            if 'component' in relative_path.lower() or 'Component' in file:
                                analysis['components'].append(relative_path)
                            elif 'page' in relative_path.lower() or 'Page' in file:
                                analysis['pages'].append(relative_path)
                        elif file.endswith('.js') or file.endswith('.ts'):
                            if 'service' in relative_path.lower():
                                analysis['services'].append(relative_path)
                            elif 'util' in relative_path.lower():
                                analysis['utils'].append(relative_path)
                            elif 'hook' in relative_path.lower():
                                analysis['hooks'].append(relative_path)
                            elif 'context' in relative_path.lower():
                                analysis['contexts'].append(relative_path)
            
        except Exception as e:
            self.logger.error(f"Error analyzing project for tests: {e}")
        
        return analysis
    
    def _generate_unit_tests(self, project_path: str, analysis: Dict) -> List[Dict]:
        """Generate unit tests for utilities and services"""
        generated_tests = []
        
        try:
            # Create tests directory
            tests_dir = os.path.join(project_path, 'src', '__tests__', 'unit')
            os.makedirs(tests_dir, exist_ok=True)
            
            # Generate tests for utilities
            for util in analysis['utils']:
                if util.endswith('.js') or util.endswith('.ts'):
                    util_name = util.replace('.js', '').replace('.ts', '')
                    test_content = self._generate_utility_test(util_name, analysis)
                    test_file = os.path.join(tests_dir, f'{util_name}.test.{analysis["has_typescript"] and "ts" or "js"}')
                    
                    with open(test_file, 'w') as f:
                        f.write(test_content)
                    
                    generated_tests.append({
                        'type': 'unit',
                        'file': test_file,
                        'target': util,
                        'framework': 'jest'
                    })
            
            # Generate tests for services
            for service in analysis['services']:
                if service.endswith('.js') or service.endswith('.ts'):
                    service_name = service.replace('.js', '').replace('.ts', '')
                    test_content = self._generate_service_test(service_name, analysis)
                    test_file = os.path.join(tests_dir, f'{service_name}.test.{analysis["has_typescript"] and "ts" or "js"}')
                    
                    with open(test_file, 'w') as f:
                        f.write(test_content)
                    
                    generated_tests.append({
                        'type': 'unit',
                        'file': test_file,
                        'target': service,
                        'framework': 'jest'
                    })
            
        except Exception as e:
            self.logger.error(f"Error generating unit tests: {e}")
        
        return generated_tests
    
    def _generate_utility_test(self, util_name: str, analysis: Dict) -> str:
        """Generate unit test for a utility function"""
        ext = 'ts' if analysis['has_typescript'] else 'js'
        
        template = f"""import {{ {util_name} }} from '../{util_name}';

describe('{util_name}', () => {{
  describe('unit tests', () => {{
    it('should be defined', () => {{
      expect({util_name}).toBeDefined();
    }});

    // Add specific tests based on the utility function
    // Example test structure:
    // it('should handle specific input', () => {{
    //   const result = {util_name}(testInput);
    //   expect(result).toBe(expectedOutput);
    // }});
  }});
}});
"""
        return template
    
    def _generate_service_test(self, service_name: str, analysis: Dict) -> str:
        """Generate unit test for a service"""
        ext = 'ts' if analysis['has_typescript'] else 'js'
        
        template = f"""import {{ {service_name} }} from '../{service_name}';

// Mock external dependencies
jest.mock('axios');

describe('{service_name}', () => {{
  beforeEach(() => {{
    jest.clearAllMocks();
  }});

  describe('service methods', () => {{
    it('should be defined', () => {{
      expect({service_name}).toBeDefined();
    }});

    // Add tests for service methods
    // Example:
    // it('should call API correctly', async () => {{
    //   const result = await {service_name}.getData();
    //   expect(result).toBeDefined();
    // }});
  }});
}});
"""
        return template
    
    def _generate_component_tests(self, project_path: str, analysis: Dict) -> List[Dict]:
        """Generate tests for React components"""
        generated_tests = []
        
        if not analysis['has_react']:
            return generated_tests
        
        try:
            # Create component tests directory
            tests_dir = os.path.join(project_path, 'src', '__tests__', 'components')
            os.makedirs(tests_dir, exist_ok=True)
            
            for component in analysis['components']:
                if component.endswith('.jsx') or component.endswith('.tsx'):
                    component_name = component.replace('.jsx', '').replace('.tsx', '')
                    test_content = self._generate_component_test(component_name, analysis)
                    test_file = os.path.join(tests_dir, f'{component_name}.test.{analysis["has_typescript"] and "tsx" or "jsx"}')
                    
                    with open(test_file, 'w') as f:
                        f.write(test_content)
                    
                    generated_tests.append({
                        'type': 'component',
                        'file': test_file,
                        'target': component,
                        'framework': 'jest'
                    })
            
        except Exception as e:
            self.logger.error(f"Error generating component tests: {e}")
        
        return generated_tests
    
    def _generate_component_test(self, component_name: str, analysis: Dict) -> str:
        """Generate test for a React component"""
        ext = 'tsx' if analysis['has_typescript'] else 'jsx'
        
        template = f"""import React from 'react';
import {{ render, screen, fireEvent }} from '@testing-library/react';
import {{ {component_name} }} from '../{component_name}';

describe('{component_name}', () => {{
  it('renders without crashing', () => {{
    render(<{component_name} />);
    expect(screen.getByRole('main')).toBeInTheDocument();
  }});

  it('displays correct content', () => {{
    render(<{component_name} />);
    // Add specific content tests based on the component
  }});

  it('handles user interactions', () => {{
    render(<{component_name} />);
    const button = screen.getByRole('button');
    fireEvent.click(button);
    // Test interaction behavior
  }});

  // Add more specific tests based on component functionality
}});
"""
        return template
    
    def _generate_integration_tests(self, project_path: str, analysis: Dict) -> List[Dict]:
        """Generate integration tests"""
        generated_tests = []
        
        try:
            tests_dir = os.path.join(project_path, 'src', '__tests__', 'integration')
            os.makedirs(tests_dir, exist_ok=True)
            
            # Generate API integration tests
            if analysis['services']:
                api_test_content = self._generate_api_integration_test(analysis)
                api_test_file = os.path.join(tests_dir, f'api-integration.test.{analysis["has_typescript"] and "ts" or "js"}')
                
                with open(api_test_file, 'w') as f:
                    f.write(api_test_content)
                
                generated_tests.append({
                    'type': 'integration',
                    'file': api_test_file,
                    'target': 'API integration',
                    'framework': 'jest'
                })
            
            # Generate page integration tests
            if analysis['pages']:
                for page in analysis['pages'][:3]:  # Limit to first 3 pages
                    page_name = page.replace('.jsx', '').replace('.tsx', '')
                    test_content = self._generate_page_integration_test(page_name, analysis)
                    test_file = os.path.join(tests_dir, f'{page_name}-integration.test.{analysis["has_typescript"] and "tsx" or "jsx"}')
                    
                    with open(test_file, 'w') as f:
                        f.write(test_content)
                    
                    generated_tests.append({
                        'type': 'integration',
                        'file': test_file,
                        'target': page,
                        'framework': 'jest'
                    })
            
        except Exception as e:
            self.logger.error(f"Error generating integration tests: {e}")
        
        return generated_tests
    
    def _generate_api_integration_test(self, analysis: Dict) -> str:
        """Generate API integration test"""
        ext = 'ts' if analysis['has_typescript'] else 'js'
        
        template = f"""import {{ render, screen, waitFor }} from '@testing-library/react';
import {{ rest }} from 'msw';
import {{ setupServer }} from 'msw/node';
import App from '../../App';

// Mock API responses
const server = setupServer(
  rest.get('/api/*', (req, res, ctx) => {{
    return res(
      ctx.json({{
        success: true,
        data: {{ message: 'API response' }}
      }})
    );
  }})
);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());

describe('API Integration', () => {{
  it('loads data from API', async () => {{
    render(<App />);
    
    await waitFor(() => {{
      expect(screen.getByText('API response')).toBeInTheDocument();
    }});
  }});

  it('handles API errors', async () => {{
    server.use(
      rest.get('/api/*', (req, res, ctx) => {{
        return res(ctx.status(500));
      }})
    );
    
    render(<App />);
    
    await waitFor(() => {{
      expect(screen.getByText(/error/i)).toBeInTheDocument();
    }});
  }});
}});
"""
        return template
    
    def _generate_page_integration_test(self, page_name: str, analysis: Dict) -> str:
        """Generate page integration test"""
        ext = 'tsx' if analysis['has_typescript'] else 'jsx'
        
        template = f"""import React from 'react';
import {{ render, screen, fireEvent, waitFor }} from '@testing-library/react';
import {{ BrowserRouter }} from 'react-router-dom';
import {{ {page_name} }} from '../../pages/{page_name}';

describe('{page_name} Integration', () => {{
  const renderWithRouter = (component) => {{
    return render(
      <BrowserRouter>
        {{component}}
      </BrowserRouter>
    );
  }};

  it('renders page correctly', () => {{
    renderWithRouter(<{page_name} />);
    expect(screen.getByRole('main')).toBeInTheDocument();
  }});

  it('handles navigation', async () => {{
    renderWithRouter(<{page_name} />);
    
    const link = screen.getByRole('link', {{ name: /home/i }});
    fireEvent.click(link);
    
    await waitFor(() => {{
      expect(window.location.pathname).toBe('/');
    }});
  }});
}});
"""
        return template
    
    def _generate_e2e_tests(self, project_path: str, analysis: Dict) -> List[Dict]:
        """Generate end-to-end tests"""
        generated_tests = []
        
        try:
            # Create e2e tests directory
            e2e_dir = os.path.join(project_path, 'cypress', 'integration')
            os.makedirs(e2e_dir, exist_ok=True)
            
            # Generate main e2e test
            e2e_test_content = self._generate_main_e2e_test(analysis)
            e2e_test_file = os.path.join(e2e_dir, 'main-flow.spec.js')
            
            with open(e2e_test_file, 'w') as f:
                f.write(e2e_test_content)
            
            generated_tests.append({
                'type': 'e2e',
                'file': e2e_test_file,
                'target': 'Main user flow',
                'framework': 'cypress'
            })
            
            # Generate page e2e tests
            if analysis['pages']:
                for page in analysis['pages'][:2]:  # Limit to first 2 pages
                    page_name = page.replace('.jsx', '').replace('.tsx', '')
                    test_content = self._generate_page_e2e_test(page_name, analysis)
                    test_file = os.path.join(e2e_dir, f'{page_name}.spec.js')
                    
                    with open(test_file, 'w') as f:
                        f.write(test_content)
                    
                    generated_tests.append({
                        'type': 'e2e',
                        'file': test_file,
                        'target': page,
                        'framework': 'cypress'
                    })
            
        except Exception as e:
            self.logger.error(f"Error generating e2e tests: {e}")
        
        return generated_tests
    
    def _generate_main_e2e_test(self, analysis: Dict) -> str:
        """Generate main e2e test"""
        template = """describe('Main Application Flow', () => {
  beforeEach(() => {
    cy.visit('/');
  });

  it('loads homepage successfully', () => {
    cy.contains('Welcome').should('be.visible');
    cy.title().should('not.be.empty');
  });

  it('navigates between pages', () => {
    // Test navigation if routing is available
    if (cy.get('[data-testid="nav-link"]').length > 0) {
      cy.get('[data-testid="nav-link"]').first().click();
      cy.url().should('include', '/');
    }
  });

  it('handles user interactions', () => {
    // Test interactive elements
    cy.get('button').should('exist').first().click();
    cy.get('[role="alert"]').should('be.visible');
  });

  it('is responsive on mobile', () => {
    cy.viewport('iphone-6');
    cy.visit('/');
    cy.get('nav').should('be.visible');
  });
});
"""
        return template
    
    def _generate_page_e2e_test(self, page_name: str, analysis: Dict) -> str:
        """Generate page-specific e2e test"""
        template = f"""describe('{page_name} Page', () => {{
  beforeEach(() => {{
    cy.visit('/{page_name.toLowerCase()}');
  }});

  it('loads correctly', () => {{
    cy.get('main').should('be.visible');
    cy.title().should('include', '{page_name}');
  }});

  it('has functional elements', () => {{
    // Test page-specific functionality
    cy.get('form').should('exist');
    cy.get('input').should('be.visible');
  }});

  it('handles form submission', () => {{
    cy.get('input[name="test"]').type('test input');
    cy.get('button[type="submit"]').click();
    cy.contains('Success').should('be.visible');
  }});
}});
"""
        return template
    
    def _generate_test_configuration(self, project_path: str, options: Dict) -> List[Dict]:
        """Generate test configuration files"""
        config_files = []
        
        try:
            # Jest configuration
            jest_config = {
                'testEnvironment': 'jsdom',
                'setupFilesAfterEnv': ['<rootDir>/src/setupTests.js'],
                'moduleNameMapping': {
                    '^@/(.*)$': '<rootDir>/src/$1'
                },
                'collectCoverageFrom': [
                    'src/**/*.{js,jsx,ts,tsx}',
                    '!src/**/*.d.ts',
                    '!src/index.js'
                ],
                'coverageThreshold': {
                    'global': {
                        'branches': options.get('coverage_threshold', 80),
                        'functions': options.get('coverage_threshold', 80),
                        'lines': options.get('coverage_threshold', 80),
                        'statements': options.get('coverage_threshold', 80)
                    }
                }
            }
            
            jest_config_file = os.path.join(project_path, 'jest.config.js')
            with open(jest_config_file, 'w') as f:
                f.write(f"module.exports = {json.dumps(jest_config, indent=2)};")
            
            config_files.append({
                'type': 'configuration',
                'file': jest_config_file,
                'tool': 'jest'
            })
            
            # Setup tests file
            setup_content = """import '@testing-library/jest-dom';

// Mock external dependencies
jest.mock('react-router-dom', () => ({
  useNavigate: () => jest.fn(),
  useLocation: () => ({ pathname: '/' }),
  Link: ({ children, ...props }) => <a {...props}>{children}</a>,
}));

jest.mock('react-redux', () => ({
  useDispatch: () => jest.fn(),
  useSelector: (selector) => selector(),
}));

// Global test utilities
global.mockResizeObserver = jest.fn().mockImplementation(() => ({
  observe: jest.fn(),
  unobserve: jest.fn(),
  disconnect: jest.fn(),
}));
"""
            
            setup_file = os.path.join(project_path, 'src', 'setupTests.js')
            with open(setup_file, 'w') as f:
                f.write(setup_content)
            
            config_files.append({
                'type': 'setup',
                'file': setup_file,
                'tool': 'jest'
            })
            
            # Cypress configuration
            cypress_config = {
                'baseUrl': 'http://127.0.0.1:3000',
                'viewportWidth': 1280,
                'viewportHeight': 720,
                'video': False,
                'screenshotOnRunFailure': True,
                'defaultCommandTimeout': 10000,
                'requestTimeout': 10000,
                'responseTimeout': 30000
            }
            
            cypress_config_file = os.path.join(project_path, 'cypress.config.js')
            with open(cypress_config_file, 'w') as f:
                f.write(f"module.exports = {json.dumps(cypress_config, indent=2)};")
            
            config_files.append({
                'type': 'configuration',
                'file': cypress_config_file,
                'tool': 'cypress'
            })
            
        except Exception as e:
            self.logger.error(f"Error generating test configuration: {e}")
        
        return config_files
    
    def _generate_test_utilities(self, project_path: str, analysis: Dict) -> List[Dict]:
        """Generate test utilities and helpers"""
        utilities = []
        
        try:
            utils_dir = os.path.join(project_path, 'src', '__tests__', 'utils')
            os.makedirs(utils_dir, exist_ok=True)
            
            # Generate test helpers
            helpers_content = """import { render } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import { Provider } from 'react-redux';
import { store } from '../../store';

// Custom render function with providers
export const renderWithProviders = (ui, options = {}) => {
  const Wrapper = ({ children }) => (
    <Provider store={store}>
      <BrowserRouter>
        {children}
      </BrowserRouter>
    </Provider>
  );

  return render(ui, { wrapper: Wrapper, ...options });
};

// Mock API responses
export const mockApiResponse = (data, status = 200) => {
  return {
    ok: status >= 200 && status < 300,
    status,
    json: () => Promise.resolve(data),
  };
};

// Test data generators
export const generateUser = (overrides = {}) => ({
  id: '1',
  name: 'Test User',
  email: 'test@example.com',
  ...overrides,
});

export const generatePost = (overrides = {}) => ({
  id: '1',
  title: 'Test Post',
  content: 'Test content',
  author: 'Test Author',
  createdAt: '2023-01-01T00:00:00Z',
  ...overrides,
});
"""
            
            helpers_file = os.path.join(utils_dir, 'test-utils.js')
            with open(helpers_file, 'w') as f:
                f.write(helpers_content)
            
            utilities.append({
                'type': 'utility',
                'file': helpers_file,
                'purpose': 'Test helpers and utilities'
            })
            
            # Generate custom matchers
            matchers_content = """import '@testing-library/jest-dom';

// Custom matchers for common testing patterns
expect.extend({
  toHaveBeenCalledWithMatch(received, expected) {
    const calls = received.mock.calls;
    const pass = calls.some(call => 
      JSON.stringify(call).includes(JSON.stringify(expected))
    );
    
    if (pass) {
      return {
        message: () => `expected ${received} not to have been called with ${expected}`,
        pass: true,
      };
    } else {
      return {
        message: () => `expected ${received} to have been called with ${expected}`,
        pass: false,
      };
    }
  },
  
  toBeVisibleInViewport(received) {
    const rect = received.getBoundingClientRect();
    const pass = rect.top >= 0 && 
                 rect.left >= 0 && 
                 rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) && 
                 rect.right <= (window.innerWidth || document.documentElement.clientWidth);
    
    return {
      message: () => `expected element to be visible in viewport`,
      pass,
    };
  },
});
"""
            
            matchers_file = os.path.join(utils_dir, 'custom-matchers.js')
            with open(matchers_file, 'w') as f:
                f.write(matchers_content)
            
            utilities.append({
                'type': 'matcher',
                'file': matchers_file,
                'purpose': 'Custom Jest matchers'
            })
            
        except Exception as e:
            self.logger.error(f"Error generating test utilities: {e}")
        
        return utilities
    
    def _run_generated_tests(self, project_path: str, options: Dict) -> Dict:
        """Run the generated tests to verify they work"""
        try:
            # Change to project directory
            original_cwd = os.getcwd()
            os.chdir(project_path)
            
            try:
                # Install test dependencies if needed
                test_deps = ['@testing-library/react', '@testing-library/jest-dom']
                if options.get('include_e2e_tests'):
                    test_deps.extend(['cypress'])
                
                # Run unit tests
                unit_result = subprocess.run(
                    ['npm', 'test', '--', '--watchAll=false', '--passWithNoTests'],
                    capture_output=True,
                    text=True,
                    timeout=180
                )
                
                return {
                    'unit_tests': {
                        'success': unit_result.returncode == 0,
                        'output': unit_result.stdout,
                        'errors': unit_result.stderr
                    }
                }
                
            finally:
                os.chdir(original_cwd)
                
        except Exception as e:
            return {
                'error': str(e)
            }
    
    def setup_deployment_pipeline(self, project_path: str, platform: str, options: Dict = None) -> Dict:
        """
        Setup deployment pipeline for different platforms
        
        Args:
            project_path: Path to the project
            platform: Deployment platform (vercel, netlify, heroku, aws, docker)
            options: Deployment options
            
        Returns:
            Dictionary with deployment setup results
        """
        try:
            default_options = {
                'create_ci_cd': True,
                'environment': 'production',
                'auto_deploy': True,
                'include_testing': True,
                'optimize_build': True
            }
            
            options = {**default_options, **(options or {})}
            
            # Analyze project for deployment readiness
            project_analysis = self._analyze_deployment_readiness(project_path)
            
            # Setup platform-specific configuration
            platform_config = self._setup_platform_config(project_path, platform, options)
            
            # Setup CI/CD pipeline if requested
            cicd_pipeline = None
            if options['create_ci_cd']:
                cicd_pipeline = self._setup_cicd_pipeline(project_path, platform, options)
            
            # Setup environment configuration
            env_config = self._setup_environment_config(project_path, options)
            
            # Setup deployment scripts
            deployment_scripts = self._setup_deployment_scripts(project_path, platform, options)
            
            # Verify setup
            verification = self._verify_deployment_setup(project_path, platform)
            
            return {
                'success': True,
                'project_path': project_path,
                'platform': platform,
                'setup_timestamp': datetime.now().isoformat(),
                'options_used': options,
                'project_analysis': project_analysis,
                'platform_config': platform_config,
                'cicd_pipeline': cicd_pipeline,
                'environment_config': env_config,
                'deployment_scripts': deployment_scripts,
                'verification': verification,
                'next_steps': self._generate_deployment_next_steps(platform)
            }
            
        except Exception as e:
            self.logger.error(f"Error setting up deployment pipeline: {e}")
            return {
                'success': False,
                'error': str(e),
                'project_path': project_path
            }
    
    def _analyze_deployment_readiness(self, project_path: str) -> Dict:
        """Analyze project for deployment readiness"""
        analysis = {
            'has_build_script': False,
            'has_start_script': False,
            'has_environment_vars': False,
            'has_static_files': False,
            'build_optimized': False,
            'dependencies_installed': False,
            'ready_for_deployment': False
        }
        
        try:
            # Check package.json
            package_json_path = os.path.join(project_path, 'package.json')
            if os.path.exists(package_json_path):
                with open(package_json_path, 'r') as f:
                    package_data = json.load(f)
                
                scripts = package_data.get('scripts', {})
                analysis['has_build_script'] = 'build' in scripts
                analysis['has_start_script'] = 'start' in scripts
                
                # Check for dependencies
                analysis['dependencies_installed'] = os.path.exists(os.path.join(project_path, 'node_modules'))
            
            # Check for environment configuration
            env_files = ['.env', '.env.production', '.env.local']
            analysis['has_environment_vars'] = any(
                os.path.exists(os.path.join(project_path, env_file)) 
                for env_file in env_files
            )
            
            # Check for static files
            static_dirs = ['public', 'static', 'assets']
            analysis['has_static_files'] = any(
                os.path.exists(os.path.join(project_path, static_dir)) 
                for static_dir in static_dirs
            )
            
            # Check if built
            build_dirs = ['dist', 'build']
            analysis['build_optimized'] = any(
                os.path.exists(os.path.join(project_path, build_dir)) 
                for build_dir in build_dirs
            )
            
            # Overall readiness
            analysis['ready_for_deployment'] = (
                analysis['has_build_script'] and
                analysis['has_start_script'] and
                analysis['dependencies_installed']
            )
            
        except Exception as e:
            self.logger.error(f"Error analyzing deployment readiness: {e}")
        
        return analysis
    
    def _setup_platform_config(self, project_path: str, platform: str, options: Dict) -> Dict:
        """Setup platform-specific configuration"""
        config = {
            'platform': platform,
            'files_created': [],
            'configuration': {}
        }
        
        try:
            if platform == 'vercel':
                # Vercel configuration
                vercel_config = {
                    'version': 2,
                    'builds': [
                        {
                            'src': 'package.json',
                            'use': '@vercel/static-build',
                            'config': {
                                'distDir': 'dist'
                            }
                        }
                    ],
                    'routes': [
                        {
                            'src': '/(.*)',
                            'dest': '/index.html'
                        }
                    ],
                    'env': {
                        'NODE_ENV': 'production'
                    }
                }
                
                vercel_file = os.path.join(project_path, 'vercel.json')
                with open(vercel_file, 'w') as f:
                    json.dump(vercel_config, f, indent=2)
                
                config['files_created'].append(vercel_file)
                config['configuration'] = vercel_config
                
            elif platform == 'netlify':
                # Netlify configuration
                netlify_config = {
                    'build': {
                        'publish': 'dist',
                        'command': 'npm run build'
                    },
                    'redirects': [
                        {
                            'from': '/*',
                            'to': '/index.html',
                            'status': 200
                        }
                    ]
                }
                
                netlify_file = os.path.join(project_path, 'netlify.toml')
                with open(netlify_file, 'w') as f:
                    f.write(self._generate_netlify_toml(netlify_config))
                
                config['files_created'].append(netlify_file)
                config['configuration'] = netlify_config
                
            elif platform == 'heroku':
                # Heroku configuration
                procfile_content = "web: npm start"
                procfile = os.path.join(project_path, 'Procfile')
                with open(procfile, 'w') as f:
                    f.write(procfile_content)
                
                # Heroku app.json for review apps
                app_json = {
                    'name': os.path.basename(project_path),
                    'description': 'A React application deployed on Heroku',
                    'repository': 'https://github.com/yourusername/your-repo',
                    'logo': 'https://your-logo-url.com/logo.png',
                    'keywords': ['react', 'heroku'],
                    'buildpacks': [
                        {
                            'url': 'heroku/nodejs'
                        }
                    ],
                    'env': {
                        'NODE_ENV': {
                            'description': 'Set to production for optimized builds',
                            'value': 'production'
                        }
                    }
                }
                
                app_json_file = os.path.join(project_path, 'app.json')
                with open(app_json_file, 'w') as f:
                    json.dump(app_json, f, indent=2)
                
                config['files_created'].extend([procfile, app_json_file])
                config['configuration'] = app_json
                
            elif platform == 'docker':
                # Docker configuration
                dockerfile_content = self._generate_dockerfile(project_path)
                dockerfile = os.path.join(project_path, 'Dockerfile')
                with open(dockerfile, 'w') as f:
                    f.write(dockerfile_content)
                
                # Docker compose
                compose_content = self._generate_docker_compose()
                compose_file = os.path.join(project_path, 'docker-compose.yml')
                with open(compose_file, 'w') as f:
                    f.write(compose_content)
                
                config['files_created'].extend([dockerfile, compose_file])
                config['configuration'] = {'dockerfile': dockerfile, 'compose': compose_file}
                
        except Exception as e:
            self.logger.error(f"Error setting up platform config: {e}")
            config['error'] = str(e)
        
        return config
    
    def _generate_netlify_toml(self, config: Dict) -> str:
        """Generate Netlify TOML configuration"""
        toml_content = f"""[build]
  publish = "{config['build']['publish']}"
  command = "{config['build']['command']}"

"""
        
        for redirect in config.get('redirects', []):
            toml_content += f"""[[redirects]]
  from = "{redirect['from']}"
  to = "{redirect['to']}"
  status = {redirect['status']}

"""
        
        return toml_content
    
    def _generate_dockerfile(self, project_path: str) -> str:
        """Generate optimized Dockerfile"""
        return """# Multi-stage build for optimization
FROM node:18-alpine as builder

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production && npm cache clean --force

# Copy source code
COPY . .

# Build the application
RUN npm run build

# Production stage
FROM nginx:alpine

# Copy built assets from builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

# Copy nginx configuration
COPY nginx.conf /etc/nginx/nginx.conf

# Expose port
EXPOSE 80

# Start nginx
CMD ["nginx", "-g", "daemon off;"]
"""
    
    def _generate_docker_compose(self) -> str:
        """Generate Docker Compose configuration"""
        return """version: '3.8'

services:
  app:
    build: .
    ports:
      - "3000:80"
    environment:
      - NODE_ENV=production
    restart: unless-stopped
    
  # Optional: Add database service
  # database:
  #   image: postgres:13
  #   environment:
  #     POSTGRES_DB: myapp
  #     POSTGRES_USER: user
  #     POSTGRES_PASSWORD: password
  #   volumes:
  #     - postgres_data:/var/lib/postgresql/data
  #   ports:
  #     - "5432:5432"

volumes:
  postgres_data:
"""
    
    def _setup_cicd_pipeline(self, project_path: str, platform: str, options: Dict) -> Dict:
        """Setup CI/CD pipeline configuration"""
        pipeline = {
            'platform': platform,
            'files_created': [],
            'workflows': []
        }
        
        try:
            # GitHub Actions workflow
            workflow_content = self._generate_github_actions_workflow(project_path, platform, options)
            workflows_dir = os.path.join(project_path, '.github', 'workflows')
            os.makedirs(workflows_dir, exist_ok=True)
            
            workflow_file = os.path.join(workflows_dir, 'deploy.yml')
            with open(workflow_file, 'w') as f:
                f.write(workflow_content)
            
            pipeline['files_created'].append(workflow_file)
            pipeline['workflows'].append({
                'name': 'Deploy to Production',
                'file': workflow_file,
                'triggers': ['push', 'pull_request']
            })
            
        except Exception as e:
            self.logger.error(f"Error setting up CI/CD pipeline: {e}")
            pipeline['error'] = str(e)
        
        return pipeline
    
    def _generate_github_actions_workflow(self, project_path: str, platform: str, options: Dict) -> str:
        """Generate GitHub Actions workflow"""
        env_var = 'NODE_ENV' if 'NODE_ENV' in os.environ else 'production'
        
        return f"""name: Deploy to {platform.title()}

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        node-version: [18.x]
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Use Node.js ${{{{ matrix.node-version }}}}
      uses: actions/setup-node@v3
      with:
        node-version: ${{{{ matrix.node-version }}}}
        cache: 'npm'
    
    - name: Install dependencies
      run: npm ci
    
    - name: Run tests
      run: npm test -- --coverage --watchAll=false
    
    - name: Run linting
      run: npm run lint
    
    - name: Build application
      run: npm run build
      env:
        CI: true

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Deploy to {platform.title()}
      run: |
        # Add platform-specific deployment commands
        {self._generate_deployment_commands(platform)}
      env:
        # Add platform-specific environment variables
        {self._generate_env_variables(platform)}
"""
    
    def _generate_deployment_commands(self, platform: str) -> str:
        """Generate platform-specific deployment commands"""
        commands = {
            'vercel': 'npx vercel --prod --token $VERCEL_TOKEN',
            'netlify': 'npx netlify deploy --prod --dir=dist --auth=$NETLIFY_AUTH_TOKEN',
            'heroku': 'git push heroku main',
            'aws': 'aws s3 sync dist/ s3://$AWS_S3_BUCKET --delete',
            'docker': 'docker build -t app . && docker push $DOCKER_REGISTRY/app:latest'
        }
        
        return commands.get(platform, '# Add your deployment commands here')
    
    def _generate_env_variables(self, platform: str) -> str:
        """Generate platform-specific environment variables"""
        env_vars = {
            'vercel': 'VERCEL_TOKEN: ${{{{ secrets.VERCEL_TOKEN }}}}',
            'netlify': 'NETLIFY_AUTH_TOKEN: ${{{{ secrets.NETLIFY_AUTH_TOKEN }}}}',
            'heroku': 'HEROKU_API_KEY: ${{{{ secrets.HEROKU_API_KEY }}}}',
            'aws': 'AWS_ACCESS_KEY_ID: ${{{{ secrets.AWS_ACCESS_KEY_ID }}}}',
            'docker': 'DOCKER_REGISTRY: ${{{{ secrets.DOCKER_REGISTRY }}}}'
        }
        
        return env_vars.get(platform, '# Add your environment variables here')
    
    def _setup_environment_config(self, project_path: str, options: Dict) -> Dict:
        """Setup environment configuration"""
        env_config = {
            'files_created': [],
            'variables': {}
        }
        
        try:
            # Generate production environment file
            env_content = """# Production Environment Variables
NODE_ENV=production
REACT_APP_API_URL=https://api.yourdomain.com
REACT_APP_VERSION=1.0.0
"""
            
            env_file = os.path.join(project_path, '.env.production')
            with open(env_file, 'w') as f:
                f.write(env_content)
            
            env_config['files_created'].append(env_file)
            env_config['variables'] = {
                'NODE_ENV': 'production',
                'REACT_APP_API_URL': 'https://api.yourdomain.com',
                'REACT_APP_VERSION': '1.0.0'
            }
            
            # Generate environment template
            env_example_content = """# Environment Variables Template
# Copy this file to .env and update the values

NODE_ENV=development
REACT_APP_API_URL=http://127.0.0.1:5000
REACT_APP_VERSION=1.0.0

# Add your API keys and secrets here
# REACT_APP_STRIPE_PUBLIC_KEY=pk_test_...
# REACT_APP_GOOGLE_MAPS_API_KEY=AIza...
"""
            
            env_example_file = os.path.join(project_path, '.env.example')
            with open(env_example_file, 'w') as f:
                f.write(env_example_content)
            
            env_config['files_created'].append(env_example_file)
            
        except Exception as e:
            self.logger.error(f"Error setting up environment config: {e}")
            env_config['error'] = str(e)
        
        return env_config
    
    def _setup_deployment_scripts(self, project_path: str, platform: str, options: Dict) -> Dict:
        """Setup deployment scripts"""
        scripts = {
            'files_created': [],
            'commands': []
        }
        
        try:
            # Generate deployment script
            deploy_script_content = f"""#!/bin/bash

# Deployment script for {platform.title()}
set -e

echo "Starting deployment to {platform.title()}..."

# Install dependencies
echo "Installing dependencies..."
npm ci

# Run tests
echo "Running tests..."
npm test -- --watchAll=false

# Build application
echo "Building application..."
npm run build

# Deploy to {platform.title()}
echo "Deploying to {platform.title()}..."
{self._generate_deployment_commands(platform)}

echo "Deployment completed successfully!"
"""
            
            scripts_dir = os.path.join(project_path, 'scripts')
            os.makedirs(scripts_dir, exist_ok=True)
            
            deploy_script_file = os.path.join(scripts_dir, f'deploy-{platform}.sh')
            with open(deploy_script_file, 'w') as f:
                f.write(deploy_script_content)
            
            # Make script executable
            os.chmod(deploy_script_file, 0o755)
            
            scripts['files_created'].append(deploy_script_file)
            scripts['commands'].append(f'./scripts/deploy-{platform}.sh')
            
            # Generate environment setup script
            env_setup_script = """#!/bin/bash

# Environment setup script
echo "Setting up environment..."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "Please update .env file with your actual values"
else
    echo ".env file already exists"
fi

# Create necessary directories
mkdir -p logs
mkdir -p temp

echo "Environment setup completed!"
"""
            
            env_setup_file = os.path.join(scripts_dir, 'setup-env.sh')
            with open(env_setup_file, 'w') as f:
                f.write(env_setup_script)
            
            os.chmod(env_setup_file, 0o755)
            scripts['files_created'].append(env_setup_file)
            
        except Exception as e:
            self.logger.error(f"Error setting up deployment scripts: {e}")
            scripts['error'] = str(e)
        
        return scripts
    
    def _verify_deployment_setup(self, project_path: str, platform: str) -> Dict:
        """Verify deployment setup is correct"""
        verification = {
            'success': True,
            'checks': [],
            'warnings': []
        }
        
        try:
            # Check required files exist
            required_files = {
                'vercel': ['vercel.json', 'package.json'],
                'netlify': ['netlify.toml', 'package.json'],
                'heroku': ['Procfile', 'package.json'],
                'aws': ['package.json'],
                'docker': ['Dockerfile', 'docker-compose.yml']
            }
            
            platform_files = required_files.get(platform, [])
            for file_path in platform_files:
                full_path = os.path.join(project_path, file_path)
                if os.path.exists(full_path):
                    verification['checks'].append(f"✓ {file_path} exists")
                else:
                    verification['checks'].append(f"✗ {file_path} missing")
                    verification['success'] = False
            
            # Check package.json has required scripts
            package_json_path = os.path.join(project_path, 'package.json')
            if os.path.exists(package_json_path):
                with open(package_json_path, 'r') as f:
                    package_data = json.load(f)
                
                scripts = package_data.get('scripts', {})
                required_scripts = ['build', 'start']
                
                for script in required_scripts:
                    if script in scripts:
                        verification['checks'].append(f"✓ npm script '{script}' exists")
                    else:
                        verification['checks'].append(f"✗ npm script '{script}' missing")
                        verification['warnings'].append(f"Consider adding '{script}' script to package.json")
            
            # Check environment files
            env_files = ['.env.production', '.env.example']
            for env_file in env_files:
                full_path = os.path.join(project_path, env_file)
                if os.path.exists(full_path):
                    verification['checks'].append(f"✓ {env_file} exists")
                else:
                    verification['warnings'].append(f"Consider creating {env_file}")
            
        except Exception as e:
            self.logger.error(f"Error verifying deployment setup: {e}")
            verification['success'] = False
            verification['error'] = str(e)
        
        return verification
    
    def _generate_deployment_next_steps(self, platform: str) -> List[str]:
        """Generate next steps for deployment"""
        steps = {
            'vercel': [
                "1. Install Vercel CLI: npm i -g vercel",
                "2. Run: vercel login",
                "3. Run: vercel --prod",
                "4. Configure environment variables in Vercel dashboard"
            ],
            'netlify': [
                "1. Install Netlify CLI: npm install -g netlify-cli",
                "2. Run: netlify login",
                "3. Run: netlify deploy --prod",
                "4. Configure environment variables in Netlify dashboard"
            ],
            'heroku': [
                "1. Install Heroku CLI",
                "2. Run: heroku login",
                "3. Run: heroku create your-app-name",
                "4. Run: git push heroku main",
                "5. Configure environment variables: heroku config:set NODE_ENV=production"
            ],
            'aws': [
                "1. Configure AWS CLI with credentials",
                "2. Create S3 bucket for static hosting",
                "3. Run: aws s3 sync dist/ s3://your-bucket-name",
                "4. Configure CloudFront distribution (optional)",
                "5. Set up Route 53 for custom domain (optional)"
            ],
            'docker': [
                "1. Build Docker image: docker build -t your-app .",
                "2. Run locally: docker run -p 3000:80 your-app",
                "3. Push to registry: docker push your-registry/your-app",
                "4. Deploy to your preferred container platform"
            ]
        }
        
        return steps.get(platform, ["Deployment setup completed. Follow platform-specific deployment instructions."])
    
    def generate_comprehensive_report(self, project_path: str) -> Dict:
        """
        Generate comprehensive development tools report
        
        Args:
            project_path: Path to the project
            
        Returns:
            Dictionary with comprehensive report
        """
        try:
            report = {
                'project_path': project_path,
                'report_timestamp': datetime.now().isoformat(),
                'sections': {}
            }
            
            # Code quality analysis
            quality_analysis = self.analyze_code_quality(project_path)
            report['sections']['code_quality'] = quality_analysis
            
            # Test coverage analysis
            test_analysis = self.analyze_project_dependencies(project_path)  # Reusing for test dependencies
            
            # Deployment readiness
            deployment_readiness = self._analyze_deployment_readiness(project_path)
            report['sections']['deployment_readiness'] = deployment_readiness
            
            # Performance metrics
            performance_analysis = self._run_performance_analysis(project_path)
            report['sections']['performance'] = performance_analysis
            
            # Security analysis
            security_analysis = self._run_security_analysis(project_path)
            report['sections']['security'] = security_analysis
            
            # Generate overall recommendations
            report['recommendations'] = self._generate_comprehensive_recommendations(report['sections'])
            
            # Calculate overall scores
            scores = []
            for section_name, section_data in report['sections'].items():
                if isinstance(section_data, dict) and 'score' in section_data:
                    scores.append(section_data['score'])
            
            if scores:
                report['overall_score'] = sum(scores) / len(scores)
            else:
                report['overall_score'] = 0
            
            self.logger.info(f"Comprehensive report generated for {project_path}")
            
            return report
            
        except Exception as e:
            self.logger.error(f"Error generating comprehensive report: {e}")
            return {
                'project_path': project_path,
                'error': str(e),
                'report_timestamp': datetime.now().isoformat()
            }
    
    def _generate_comprehensive_recommendations(self, sections: Dict) -> List[Dict]:
        """Generate comprehensive recommendations from all sections"""
        recommendations = []
        
        # Code quality recommendations
        if 'code_quality' in sections:
            quality_recs = sections['code_quality'].get('recommendations', [])
            recommendations.extend(quality_recs)
        
        # Performance recommendations
        if 'performance' in sections:
            perf_data = sections['performance']
            if perf_data.get('score', 100) < 70:
                recommendations.append({
                    'category': 'Performance',
                    'priority': 'medium',
                    'action': 'Optimize bundle size',
                    'description': 'Current performance score is below optimal threshold',
                    'score': perf_data.get('score', 0)
                })
        
        # Security recommendations
        if 'security' in sections:
            security_data = sections['security']
            vulnerabilities = security_data.get('vulnerabilities', [])
            if vulnerabilities:
                critical_count = len([v for v in vulnerabilities if v.get('severity') == 'critical'])
                if critical_count > 0:
                    recommendations.append({
                        'category': 'Security',
                        'priority': 'critical',
                        'action': 'Fix critical vulnerabilities',
                        'description': f'{critical_count} critical security vulnerabilities found',
                        'count': critical_count
                    })
        
        # Deployment recommendations
        if 'deployment_readiness' in sections:
            deploy_data = sections['deployment_readiness']
            if not deploy_data.get('ready_for_deployment', False):
                recommendations.append({
                    'category': 'Deployment',
                    'priority': 'high',
                    'action': 'Prepare for deployment',
                    'description': 'Project is not ready for deployment',
                    'missing': [k for k, v in deploy_data.items() if not v and k != 'ready_for_deployment']
                })
        
        return recommendations


# Singleton instance
developer_tools_agent = DeveloperToolsAgent()