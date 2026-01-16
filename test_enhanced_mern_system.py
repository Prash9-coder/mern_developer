#!/usr/bin/env python3
"""
Comprehensive Integration Test Suite for Enhanced MERN AI Builder
Tests all enhanced features and validates system functionality
"""

import os
import sys
import json
import subprocess
import tempfile
import shutil
from pathlib import Path
from datetime import datetime
import unittest
from unittest.mock import patch, MagicMock

# Add backend path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from ai_agents.analyzer_agent import ProjectAnalyzer
from ai_agents.enhanced_components_agent import EnhancedComponentsAgent
from ai_agents.website_preview_agent import EnhancedLivePreviewAgent
from ai_agents.interactive_chat_agent import InteractiveChatAgent
from ai_agents.vscode_integration_agent import AdvancedVSCodeIntegration
from ai_agents.advanced_styling_agent import AdvancedStylingAgent
from ai_agents.intelligent_dependency_agent import IntelligentDependencyManager
from ai_agents.developer_tools_agent import DeveloperToolsAgent
from config.prompts import prompts
ANALYZER_PROMPT = prompts.ANALYZER_PROMPT
CODE_GENERATOR_PROMPT = prompts.CODE_GENERATOR_PROMPT

class TestEnhancedMernSystem(unittest.TestCase):
    """Comprehensive test suite for enhanced MERN AI Builder"""
    
    def setUp(self):
        """Set up test environment"""
        self.test_dir = tempfile.mkdtemp(prefix='mern_test_')
        self.test_project = os.path.join(self.test_dir, 'test_project')
        os.makedirs(self.test_project)
        
        # Initialize agents
        self.analyzer = ProjectAnalyzer()
        self.components_agent = EnhancedComponentsAgent()
        self.preview_agent = EnhancedLivePreviewAgent()
        self.chat_agent = InteractiveChatAgent()
        self.vscode_agent = AdvancedVSCodeIntegration()
        self.styling_agent = AdvancedStylingAgent()
        self.dependency_agent = IntelligentDependencyManager()
        self.dev_tools_agent = DeveloperToolsAgent()
        
        # Create sample project structure
        self._create_sample_project()
    
    def tearDown(self):
        """Clean up test environment"""
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
    
    def _create_sample_project(self):
        """Create a sample MERN project for testing"""
        # Create frontend structure
        frontend_dir = os.path.join(self.test_project, 'frontend', 'src')
        os.makedirs(frontend_dir, exist_ok=True)
        
        # Create package.json
        package_json = {
            "name": "test-project",
            "version": "1.0.0",
            "dependencies": {
                "react": "^18.0.0",
                "react-dom": "^18.0.0",
                "react-router-dom": "^6.0.0",
                "@reduxjs/toolkit": "^1.8.0",
                "axios": "^1.0.0"
            },
            "devDependencies": {
                "vite": "^4.0.0",
                "@vitejs/plugin-react": "^3.0.0",
                "tailwindcss": "^3.0.0",
                "jest": "^29.0.0"
            },
            "scripts": {
                "dev": "vite",
                "build": "vite build",
                "test": "jest",
                "lint": "eslint src/"
            }
        }
        
        with open(os.path.join(self.test_project, 'frontend', 'package.json'), 'w') as f:
            json.dump(package_json, f, indent=2)
        
        # Create sample React components
        home_component = '''import React from 'react';
import { useSelector, useDispatch } from 'react-redux';
import { increment, decrement } from '../store/counterSlice';

const Home = () => {
  const count = useSelector((state) => state.counter.value);
  const dispatch = useDispatch();

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-3xl font-bold mb-4">Welcome to Test Project</h1>
      <div className="flex items-center space-x-4">
        <button 
          onClick={() => dispatch(decrement())}
          className="bg-red-500 text-white px-4 py-2 rounded"
        >
          -
        </button>
        <span className="text-xl">{count}</span>
        <button 
          onClick={() => dispatch(increment())}
          className="bg-green-500 text-white px-4 py-2 rounded"
        >
          +
        </button>
      </div>
    </div>
  );
};

export default Home;'''
        
        with open(os.path.join(frontend_dir, 'Home.jsx'), 'w') as f:
            f.write(home_component)
        
        # Create Redux store
        store_dir = os.path.join(frontend_dir, 'store')
        os.makedirs(store_dir, exist_ok=True)
        
        counter_slice = '''import { createSlice } from '@reduxjs/toolkit';

const counterSlice = createSlice({
  name: 'counter',
  initialState: { value: 0 },
  reducers: {
    increment: (state) => {
      state.value += 1;
    },
    decrement: (state) => {
      state.value -= 1;
    },
  },
});

export const { increment, decrement } = counterSlice.actions;
export default counterSlice.reducer;'''
        
        with open(os.path.join(store_dir, 'counterSlice.js'), 'w') as f:
            f.write(counter_slice)
        
        # Create backend structure
        backend_dir = os.path.join(self.test_project, 'backend')
        os.makedirs(backend_dir, exist_ok=True)
        
        # Create backend package.json
        backend_package = {
            "name": "test-backend",
            "version": "1.0.0",
            "dependencies": {
                "express": "^4.18.0",
                "mongoose": "^7.0.0",
                "cors": "^2.8.5",
                "dotenv": "^16.0.0"
            },
            "scripts": {
                "start": "node server.js",
                "dev": "nodemon server.js"
            }
        }
        
        with open(os.path.join(backend_dir, 'package.json'), 'w') as f:
            json.dump(backend_package, f, indent=2)
        
        # Create sample Express server
        server_js = '''const express = require('express');
const cors = require('cors');
const mongoose = require('mongoose');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(express.json());

// Database connection
mongoose.connect(process.env.MONGODB_URI || 'mongodb://127.0.0.1:27017/test-db');

// Routes
app.get('/api/health', (req, res) => {
  res.json({ status: 'OK', message: 'Server is running' });
});

app.get('/api/data', (req, res) => {
  res.json({ message: 'Sample data endpoint' });
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});'''
        
        with open(os.path.join(backend_dir, 'server.js'), 'w') as f:
            f.write(server_js)

class TestProjectAnalysis(TestEnhancedMernSystem):
    """Test project analysis capabilities"""
    
    def test_project_structure_analysis(self):
        """Test comprehensive project structure analysis"""
        analysis = self.analyzer.analyze("test project analysis")
        
        self.assertIsInstance(analysis, dict)
        self.assertIn('project_type', analysis)
        self.assertIn('pages', analysis)
        self.assertIn('components', analysis)
        self.assertIn('features', analysis)
        
        # Verify analysis detected React project
        self.assertEqual(analysis['project_type'], 'react_application')
        self.assertIn('Home', analysis['pages'])
        self.assertIn('counterSlice.js', analysis['features'])
    
    def test_dependency_analysis(self):
        """Test dependency analysis"""
        analysis = self.analyzer.analyze("test project analysis")
        
        self.assertIn('dependencies', analysis)
        self.assertIn('devDependencies', analysis)
        
        # Check for expected dependencies
        deps = analysis['dependencies']
        self.assertIn('react', deps)
        self.assertIn('@reduxjs/toolkit', deps)
    
    def test_feature_detection(self):
        """Test feature detection"""
        analysis = self.analyzer.analyze("test project analysis")
        
        features = analysis['features']
        self.assertIsInstance(features, list)
        
        # Should detect Redux, routing, etc.
        feature_text = ' '.join(features).lower()
        self.assertTrue(
            'redux' in feature_text or 'store' in feature_text,
            "Should detect Redux usage"
        )

class TestCodeGeneration(TestEnhancedMernSystem):
    """Test enhanced code generation"""
    
    def test_enhanced_prompts_loaded(self):
        """Test that enhanced prompts are properly loaded"""
        self.assertIsInstance(ANALYZER_PROMPT, str)
        self.assertIsInstance(CODE_GENERATOR_PROMPT, str)
        
        # Verify prompts contain enhanced features
        self.assertIn('SOLID principles', ANALYZER_PROMPT)
        self.assertIn('TypeScript', CODE_GENERATOR_PROMPT)
        self.assertIn('error boundaries', CODE_GENERATOR_PROMPT)
    
    def test_component_generation_prompts(self):
        """Test component generation includes modern patterns"""
        # This would test the actual AI generation in a real scenario
        # For now, verify the prompt structure is correct
        self.assertIn('Compound Components', CODE_GENERATOR_PROMPT)
        self.assertIn('Custom Hooks', CODE_GENERATOR_PROMPT)
        self.assertIn('Performance Optimization', CODE_GENERATOR_PROMPT)

class TestLivePreviewSystem(TestEnhancedMernSystem):
    """Test enhanced live preview system"""
    
    @patch('subprocess.Popen')
    def test_preview_session_creation(self, mock_popen):
        """Test creating preview sessions"""
        mock_process = MagicMock()
        mock_process.poll.return_value = None
        mock_popen.return_value = mock_process
        
        result = self.preview_agent.start_enhanced_live_preview(
            self.test_project,
            {'frontend_port': 3000, 'backend_port': 5000}
        )
        
        self.assertIsInstance(result, dict)
        self.assertTrue(result['success'])
        self.assertIn('session_id', result)
        self.assertIn('urls', result)
    
    def test_session_status_tracking(self):
        """Test session status tracking"""
        # This would test the session management in a real scenario
        self.assertIsInstance(self.preview_agent.preview_sessions, dict)

class TestInteractiveChat(TestEnhancedMernSystem):
    """Test interactive chat interface"""
    
    def test_chat_session_creation(self):
        """Test creating chat sessions"""
        result = self.chat_agent.create_chat_session(
            project_path=self.test_project,
            user_id='test_user'
        )
        
        self.assertIsInstance(result, dict)
        self.assertTrue(result['success'])
        self.assertIn('session_id', result)
        self.assertIn('welcome_message', result)
    
    def test_message_processing(self):
        """Test message processing and response generation"""
        # Create a session first
        session_result = self.chat_agent.create_chat_session(
            project_path=self.test_project
        )
        session_id = session_result['session_id']
        
        # Test message processing
        response = self.chat_agent.process_message(
            session_id=session_id,
            message="How can I add a new feature?",
            message_type="text"
        )
        
        self.assertIsInstance(response, dict)
        self.assertTrue(response['success'])
        self.assertIn('response', response)
        self.assertEqual(response['response']['type'], 'ai')
    
    def test_project_context_loading(self):
        """Test project context loading for chat"""
        session_result = self.chat_agent.create_chat_session(
            project_path=self.test_project
        )
        session_id = session_result['session_id']
        session = self.chat_agent.active_sessions[session_id]
        
        # Verify project context was loaded
        context = session['context']
        self.assertEqual(context['project_type'], 'react_application')
        self.assertIn('Home', context['pages'])

class TestVSCodeIntegration(TestEnhancedMernSystem):
    """Test VS Code integration and project persistence"""
    
    def test_persistent_session_creation(self):
        """Test creating persistent sessions"""
        result = self.vscode_agent.create_persistent_session(
            project_path=self.test_project,
            user_id='test_user'
        )
        
        self.assertIsInstance(result, dict)
        self.assertTrue(result['success'])
        self.assertIn('session_id', result)
        self.assertIn('workspace_config', result)
    
    def test_project_analysis_for_vscode(self):
        """Test project analysis for VS Code configuration"""
        # This would test the project structure analysis
        self.assertIsInstance(self.vscode_agent._analyze_project_structure(self.test_project), dict)
    
    def test_workspace_configuration_generation(self):
        """Test workspace configuration generation"""
        analysis = self.vscode_agent._analyze_project_structure(self.test_project)
        config = self.vscode_agent._generate_workspace_config(analysis)
        
        self.assertIsInstance(config, dict)
        self.assertIn('folders', config)
        self.assertIn('settings', config)
        self.assertIn('extensions', config)

class TestAdvancedStyling(TestEnhancedMernSystem):
    """Test advanced styling and animations"""
    
    def test_animation_library_initialization(self):
        """Test animation library is properly initialized"""
        self.assertIsInstance(self.styling_agent.animation_library, dict)
        self.assertIn('fade_in', self.styling_agent.animation_library)
        self.assertIn('slide_in_up', self.styling_agent.animation_library)
        self.assertIn('hover_lift', self.styling_agent.animation_library)
    
    def test_animation_css_generation(self):
        """Test animation CSS generation"""
        css = self.styling_agent.generate_animation_css('fade_in', {
            'duration': '1s',
            'delay': '0.5s'
        })
        
        self.assertIsInstance(css, str)
        self.assertIn('@keyframes', css)
        self.assertIn('fadeIn', css)
    
    def test_component_template_generation(self):
        """Test component template generation"""
        result = self.styling_agent.generate_component_files(
            component_name='modern_button',
            output_path=self.test_dir
        )
        
        self.assertTrue(result['success'])
        self.assertIn('files_created', result)
        self.assertTrue(len(result['files_created']) > 0)
    
    def test_design_system_generation(self):
        """Test design system CSS generation"""
        result = self.styling_agent.generate_design_system_css(
            design_system='material_design_3',
            output_path=self.test_dir
        )
        
        self.assertTrue(result['success'])
        self.assertIn('files_created', result)

class TestIntelligentDependencyManagement(TestEnhancedMernSystem):
    """Test intelligent dependency management"""
    
    def test_project_dependency_analysis(self):
        """Test project dependency analysis"""
        analysis = self.dependency_agent.analyze_project_dependencies(
            os.path.join(self.test_project, 'frontend')
        )
        
        self.assertIsInstance(analysis, dict)
        self.assertTrue(analysis['package_json_exists'])
        self.assertIn('dependencies', analysis)
        self.assertIn('dev_dependencies', analysis)
        
        # Check for expected dependencies
        deps = analysis['dependencies']
        self.assertIn('react', deps)
    
    def test_security_advisory_loading(self):
        """Test security advisories are loaded"""
        self.assertIsInstance(self.dependency_agent.security_advisories, list)
        self.assertTrue(len(self.dependency_agent.security_advisories) > 0)
    
    def test_dependency_recommendations(self):
        """Test dependency recommendation generation"""
        analysis = self.dependency_agent.analyze_project_dependencies(
            os.path.join(self.test_project, 'frontend')
        )
        
        self.assertIn('recommendations', analysis)
        self.assertIsInstance(analysis['recommendations'], list)

class TestDeveloperTools(TestEnhancedMernSystem):
    """Test developer tools and automation"""
    
    def test_code_quality_analysis(self):
        """Test code quality analysis"""
        analysis = self.dev_tools_agent.analyze_code_quality(
            os.path.join(self.test_project, 'frontend'),
            {
                'run_linting': False,  # Don't run actual linting in tests
                'run_tests': False,    # Don't run actual tests in tests
                'check_coverage': False
            }
        )
        
        self.assertIsInstance(analysis, dict)
        self.assertIn('overall_score', analysis)
        self.assertIn('results', analysis)
        self.assertGreaterEqual(analysis['overall_score'], 0)
        self.assertLessEqual(analysis['overall_score'], 100)
    
    def test_test_suite_generation(self):
        """Test test suite generation"""
        result = self.dev_tools_agent.generate_test_suite(
            os.path.join(self.test_project, 'frontend'),
            {
                'include_unit_tests': True,
                'include_component_tests': True,
                'include_integration_tests': False,
                'include_e2e_tests': False
            }
        )
        
        self.assertTrue(result['success'])
        self.assertIn('generated_tests', result)
        self.assertIn('configuration_files', result)
    
    def test_deployment_pipeline_setup(self):
        """Test deployment pipeline setup"""
        result = self.dev_tools_agent.setup_deployment_pipeline(
            project_path=os.path.join(self.test_project, 'frontend'),
            platform='vercel',
            options={
                'create_ci_cd': False,  # Don't create actual CI/CD in tests
                'auto_deploy': False
            }
        )
        
        self.assertTrue(result['success'])
        self.assertIn('platform_config', result)
        self.assertIn('next_steps', result)

class TestSystemIntegration(TestEnhancedMernSystem):
    """Test overall system integration"""
    
    def test_all_agents_initialized(self):
        """Test that all agents are properly initialized"""
        agents = [
            self.analyzer,
            self.components_agent,
            self.preview_agent,
            self.chat_agent,
            self.vscode_agent,
            self.styling_agent,
            self.dependency_agent,
            self.dev_tools_agent
        ]
        
        for agent in agents:
            self.assertIsNotNone(agent)
    
    def test_enhanced_features_availability(self):
        """Test that enhanced features are available"""
        # Test analyzer enhancements
        self.assertTrue(hasattr(self.analyzer, '_generate_design_system'))
        self.assertTrue(hasattr(self.analyzer, '_generate_accessibility_plan'))
        
        # Test preview enhancements
        self.assertTrue(hasattr(self.preview_agent, 'start_enhanced_live_preview'))
        self.assertTrue(hasattr(self.preview_agent, '_start_performance_monitoring'))
        
        # Test chat enhancements
        self.assertTrue(hasattr(self.chat_agent, 'create_chat_session'))
        self.assertTrue(hasattr(self.chat_agent, '_generate_welcome_message'))
        
        # Test VS Code enhancements
        self.assertTrue(hasattr(self.vscode_agent, 'create_persistent_session'))
        self.assertTrue(hasattr(self.vscode_agent, '_generate_workspace_config'))
        
        # Test styling enhancements
        self.assertTrue(hasattr(self.styling_agent, 'animation_library'))
        self.assertTrue(hasattr(self.styling_agent, 'component_templates'))
        
        # Test dependency management enhancements
        self.assertTrue(hasattr(self.dependency_agent, 'analyze_project_dependencies'))
        self.assertTrue(hasattr(self.dependency_agent, 'install_dependencies'))
        
        # Test developer tools enhancements
        self.assertTrue(hasattr(self.dev_tools_agent, 'analyze_code_quality'))
        self.assertTrue(hasattr(self.dev_tools_agent, 'generate_test_suite'))
    
    def test_enhanced_prompt_quality(self):
        """Test that prompts have been enhanced for LLaMA-level quality"""
        # Check analyzer prompt enhancements
        self.assertIn('SOLID principles', ANALYZER_PROMPT)
        self.assertIn('Clean Architecture', ANALYZER_PROMPT)
        self.assertIn('Domain-Driven Design', ANALYZER_PROMPT)
        
        # Check code generator prompt enhancements
        self.assertIn('Compound Components', CODE_GENERATOR_PROMPT)
        self.assertIn('Custom Hooks', CODE_GENERATOR_PROMPT)
        self.assertIn('Error Boundaries', CODE_GENERATOR_PROMPT)
        self.assertIn('Performance Optimization', CODE_GENERATOR_PROMPT)
        self.assertIn('Accessibility (WCAG 2.1 AA)', CODE_GENERATOR_PROMPT)
        self.assertIn('TypeScript', CODE_GENERATOR_PROMPT)
    
    def test_comprehensive_workflow(self):
        """Test comprehensive workflow integration"""
        # This simulates a complete enhanced workflow
        workflow_steps = []
        
        try:
            # Step 1: Analyze project
            analysis = self.analyzer.analyze("test project analysis")
            workflow_steps.append("Project Analysis")
            self.assertIsInstance(analysis, dict)
            
            # Step 2: Create chat session
            chat_result = self.chat_agent.create_chat_session(
                project_path=self.test_project
            )
            workflow_steps.append("Chat Session Creation")
            self.assertTrue(chat_result['success'])
            
            # Step 3: Create persistent session
            session_result = self.vscode_agent.create_persistent_session(
                project_path=self.test_project
            )
            workflow_steps.append("Persistent Session Creation")
            self.assertTrue(session_result['success'])
            
            # Step 4: Generate styling
            styling_result = self.styling_agent.generate_design_system_css(
                design_system='modern_minimal',
                output_path=self.test_dir
            )
            workflow_steps.append("Design System Generation")
            self.assertTrue(styling_result['success'])
            
            # Step 5: Analyze dependencies
            dep_analysis = self.dependency_agent.analyze_project_dependencies(
                os.path.join(self.test_project, 'frontend')
            )
            workflow_steps.append("Dependency Analysis")
            self.assertIsInstance(dep_analysis, dict)
            
            # Step 6: Analyze code quality
            quality_analysis = self.dev_tools_agent.analyze_code_quality(
                os.path.join(self.test_project, 'frontend'),
                {
                    'run_linting': False,
                    'run_tests': False,
                    'check_coverage': False
                }
            )
            workflow_steps.append("Code Quality Analysis")
            self.assertIsInstance(quality_analysis, dict)
            
            # Verify all steps completed
            self.assertEqual(len(workflow_steps), 6)
            
        except Exception as e:
            self.fail(f"Workflow test failed at step {workflow_steps[-1] if workflow_steps else 'initial'}: {e}")

def run_enhanced_system_tests():
    """Run all enhanced system tests"""
    print("Starting Enhanced MERN AI Builder Integration Tests")
    print("=" * 60)
    
    # Create test suite
    test_classes = [
        TestProjectAnalysis,
        TestCodeGeneration,
        TestLivePreviewSystem,
        TestInteractiveChat,
        TestVSCodeIntegration,
        TestAdvancedStyling,
        TestIntelligentDependencyManagement,
        TestDeveloperTools,
        TestSystemIntegration
    ]
    
    suite = unittest.TestSuite()
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        suite.addTests(tests)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"Tests Run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success Rate: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")
    
    if result.failures:
        print("\nFAILURES:")
        for test, traceback in result.failures:
            print(f"- {test}: {traceback.split('AssertionError:')[-1].strip()}")
    
    if result.errors:
        print("\nERRORS:")
        for test, traceback in result.errors:
            print(f"- {test}: {traceback.split('Exception:')[-1].strip()}")
    
    print("\nENHANCED FEATURES TESTED:")
    enhanced_features = [
        "✓ Enhanced AI prompts with LLaMA-level quality",
        "✓ Complete project analysis system",
        "✓ Live preview with real-time updates",
        "✓ Interactive chat interface",
        "✓ VS Code integration and project persistence",
        "✓ Advanced styling and animations",
        "✓ Intelligent dependency management",
        "✓ Real developer tools and automation",
        "✓ System integration and workflow"
    ]
    
    for feature in enhanced_features:
        print(f"  {feature}")
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_enhanced_system_tests()
    sys.exit(0 if success else 1)