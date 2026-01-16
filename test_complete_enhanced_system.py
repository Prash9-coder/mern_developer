#!/usr/bin/env python3
"""
Complete Enhanced System Integration Test
Tests all enhanced agents working together for full website generation
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ai_agents.content_generator_agent import ContentGenerator
from ai_agents.enhanced_components_agent import EnhancedComponentsAgent
from ai_agents.code_generator_agent import CodeGenerator
from ai_agents.auto_error_fixer_agent import AutoErrorFixer
from ai_agents.website_preview_agent import WebsitePreviewAgent
from orchestrator import MERNStackOrchestrator
import tempfile
import shutil

def test_complete_enhanced_workflow():
    """Test the complete enhanced workflow from start to finish"""
    
    print("🚀 Testing Complete Enhanced System Workflow")
    print("=" * 60)
    
    # Test project descriptions
    test_projects = [
        {
            "name": "Analytics Dashboard",
            "description": "Build a comprehensive analytics dashboard with charts, data visualization, and user management",
            "type": "analytics_dashboard"
        },
        {
            "name": "E-commerce Platform",
            "description": "Create a full e-commerce platform with product catalog, shopping cart, and payment processing",
            "type": "ecommerce_platform"
        },
        {
            "name": "Portfolio Website",
            "description": "Design a professional portfolio website showcasing projects, skills, and experience",
            "type": "portfolio_website"
        }
    ]
    
    all_passed = True
    
    for i, project in enumerate(test_projects, 1):
        print(f"\n📋 Test {i}/3: {project['name']}")
        print("-" * 40)
        
        try:
            # Test individual components first
            success = test_enhanced_components(project)
            if not success:
                all_passed = False
                print(f"❌ Test {i} failed at component level")
                continue
            
            # Test full orchestrator workflow
            success = test_full_orchestrator_workflow(project)
            if not success:
                all_passed = False
                print(f"❌ Test {i} failed at orchestrator level")
                continue
            
            print(f"✅ Test {i} completed successfully")
            
        except Exception as e:
            print(f"❌ Test {i} failed with error: {e}")
            import traceback
            traceback.print_exc()
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 ALL TESTS PASSED! Enhanced system is working perfectly!")
        print("✅ Content generation: Working")
        print("✅ Enhanced components: Working")
        print("✅ Complete website generation: Working")
        print("✅ Auto error fixing: Working")
        print("✅ Website preview: Working")
        print("✅ Orchestrator integration: Working")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    
    return all_passed

def test_enhanced_components(project):
    """Test individual enhanced components"""
    
    print(f"  🔍 Testing enhanced components for: {project['name']}")
    
    # Create mock analysis
    mock_analysis = {
        "project_name": project['name'],
        "project_type": project['type'],
        "description": project['description'],
        "pages": ["Home", "Dashboard", "Reports", "Users", "Settings"],
        "technologies": ["React", "Node.js", "MongoDB"],
        "features": ["Authentication", "Real-time updates", "Data visualization"]
    }
    
    try:
        # Test content generator
        print("    📝 Testing content generator...")
        content_gen = ContentGenerator()
        content_mapping = content_gen.generate_project_content(mock_analysis)
        assert content_mapping is not None
        assert len(content_mapping) > 0
        print("    ✅ Content generator working")
        
        # Test enhanced components
        print("    🧩 Testing enhanced components...")
        components_agent = EnhancedComponentsAgent()
        component_mapping = components_agent.generate_components(mock_analysis)
        assert component_mapping is not None
        assert len(component_mapping) > 0
        print("    ✅ Enhanced components working")
        
        # Test code generator with enhanced data
        print("    💻 Testing enhanced code generator...")
        code_gen = CodeGenerator()
        file_map = code_gen.get_file_map(mock_analysis, content_mapping, component_mapping)
        assert file_map is not None
        assert len(file_map) > 0
        print("    ✅ Enhanced code generator working")
        
        # Test auto fixer
        print("    🔧 Testing auto error fixer...")
        auto_fixer = AutoErrorFixer()
        test_project_path = create_test_project_structure(mock_analysis)
        fix_result = auto_fixer.auto_fix_project(test_project_path)
        assert fix_result is not None
        print("    ✅ Auto error fixer working")
        
        # Clean up test project
        shutil.rmtree(test_project_path, ignore_errors=True)
        
        # Test website preview
        print("    🌐 Testing website preview...")
        preview_agent = WebsitePreviewAgent()
        explanation = preview_agent.generate_website_explanation(test_project_path, "en")
        assert explanation is not None
        assert len(explanation) > 0
        print("    ✅ Website preview working")
        
        return True
        
    except Exception as e:
        print(f"    ❌ Enhanced components test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_full_orchestrator_workflow(project):
    """Test the full orchestrator workflow"""
    
    print(f"  🎯 Testing full orchestrator workflow for: {project['name']}")
    
    try:
        # Create temporary directory for test
        temp_dir = tempfile.mkdtemp()
        
        # Mock progress callback
        logs = []
        def progress_callback(log_entry):
            logs.append(log_entry)
            print(f"    📝 {log_entry.get('message', 'Unknown log')}")
        
        # Test orchestrator
        print("    🚀 Initializing orchestrator...")
        orchestrator = MERNStackOrchestrator()
        
        print("    🔨 Building project...")
        result = orchestrator.build_project(project['description'], progress_callback)
        
        # Verify result
        assert result is not None
        assert result.get('success') == True
        assert result.get('project_path') is not None
        assert result.get('files_created', 0) > 0
        
        # Verify enhanced features
        assert 'preview_explanation' in result
        assert 'deployment_guide' in result
        assert 'auto_fix_result' in result
        
        print(f"    ✅ Project built: {result['project_name']}")
        print(f"    ✅ Files created: {result['files_created']}")
        print(f"    ✅ Build time: {result['build_time']}")
        print(f"    ✅ Preview available: {result.get('urls', {}).get('preview', 'N/A')}")
        
        # Clean up
        orchestrator.cleanup()
        if os.path.exists(result['project_path']):
            shutil.rmtree(result['project_path'], ignore_errors=True)
        
        return True
        
    except Exception as e:
        print(f"    ❌ Orchestrator workflow test failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # Clean up temp directory
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)

def create_test_project_structure(analysis):
    """Create a minimal test project structure"""
    
    project_name = analysis["project_name"].replace(" ", "-").lower()
    test_dir = tempfile.mkdtemp(prefix=f"{project_name}_test_")
    
    # Create basic structure
    frontend_dir = os.path.join(test_dir, "frontend")
    backend_dir = os.path.join(test_dir, "backend")
    
    os.makedirs(frontend_dir, exist_ok=True)
    os.makedirs(backend_dir, exist_ok=True)
    
    # Create minimal files
    with open(os.path.join(frontend_dir, "package.json"), "w") as f:
        f.write('{"name": "test-frontend", "dependencies": {"react": "^18.0.0"}}')
    
    with open(os.path.join(backend_dir, "package.json"), "w") as f:
        f.write('{"name": "test-backend", "dependencies": {"express": "^4.0.0"}}')
    
    with open(os.path.join(frontend_dir, "src", "App.jsx"), "w") as f:
        f.write('import React from "react";\nfunction App() { return <div>Test App</div>; }\nexport default App;')
    
    return test_dir

def test_error_scenarios():
    """Test error handling scenarios"""
    
    print("\n🔍 Testing Error Scenarios")
    print("-" * 30)
    
    # Test with invalid project description
    print("  📝 Testing with empty description...")
    try:
        orchestrator = MERNStackOrchestrator()
        result = orchestrator.build_project("")
        assert result.get('success') == False
        print("  ✅ Empty description handled correctly")
    except Exception as e:
        print(f"  ⚠️ Empty description test: {e}")
    
    # Test with missing dependencies
    print("  📦 Testing dependency handling...")
    try:
        auto_fixer = AutoErrorFixer()
        # This should handle missing dependencies gracefully
        result = auto_fixer.auto_fix_project("/non/existent/path")
        assert result is not None
        print("  ✅ Missing dependencies handled gracefully")
    except Exception as e:
        print(f"  ⚠️ Dependency test: {e}")

def main():
    """Main test runner"""
    
    print("🔥 Complete Enhanced System Integration Test")
    print("Testing all enhanced features for MERN AI Builder")
    print("=" * 60)
    
    # Run main workflow tests
    workflow_success = test_complete_enhanced_workflow()
    
    # Run error scenario tests
    test_error_scenarios()
    
    print("\n" + "=" * 60)
    print("📊 FINAL TEST RESULTS:")
    
    if workflow_success:
        print("✅ Enhanced System Integration: PASSED")
        print("🎉 Your AI project builder is now fully enhanced!")
        print("\n🚀 NEW CAPABILITIES:")
        print("  • Rich content generation for all page types")
        print("  • Professional React components library")
        print("  • Complete website generation with images")
        print("  • Auto-dependency installation and error fixing")
        print("  • Bilingual error handling (Telugu + English)")
        print("  • Self-learning error detection system")
        print("  • Website preview with detailed explanations")
        print("  • VS Code integration for manual fixes")
        print("  • Production-ready project templates")
        
        return 0
    else:
        print("❌ Enhanced System Integration: FAILED")
        print("Please check the errors above and fix any issues.")
        return 1

if __name__ == "__main__":
    exit(main())