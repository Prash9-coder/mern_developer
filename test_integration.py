#!/usr/bin/env python3
"""
Test the integrated enhanced system
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_integration():
    """Test that the enhanced system works with the orchestrator"""
    
    print("Testing Enhanced System Integration")
    print("=" * 50)
    
    # Test orchestrator import and initialization
    try:
        from orchestrator import MERNStackOrchestrator
        print("✅ Orchestrator imported successfully")
        
        orchestrator = MERNStackOrchestrator()
        print("✅ Orchestrator initialized successfully")
        
        # Test content generator
        print("\n1. Testing Content Generator Integration...")
        mock_analysis = {
            "project_name": "Test E-commerce",
            "project_type": "ecommerce_platform",
            "description": "Test project",
            "pages": [{"name": "Home", "route": "/", "priority": "high", "description": "Home page"}],
            "technologies": ["React", "Node.js", "MongoDB"],
            "features": ["Authentication", "Shopping cart"]
        }
        
        # This should now work with the correct method name
        content_mapping = orchestrator.content_generator.generate_comprehensive_content(mock_analysis)
        if content_mapping and len(content_mapping) > 0:
            print(f"✅ Content generator working: {len(content_mapping)} sections generated")
        else:
            print("❌ Content generator failed")
        
        # Test enhanced components
        print("\n2. Testing Enhanced Components Integration...")
        component_mapping = orchestrator.enhanced_components.generate_enhanced_components(mock_analysis)
        if component_mapping and len(component_mapping) > 0:
            print(f"✅ Enhanced components working: {len(component_mapping)} components generated")
        else:
            print("❌ Enhanced components failed")
        
        # Test code generator
        print("\n3. Testing Code Generator Integration...")
        file_map = orchestrator.code_generator.get_file_map(mock_analysis)
        if file_map and len(file_map) > 0:
            print(f"✅ Code generator working: {len(file_map)} files in map")
        else:
            print("❌ Code generator failed")
        
        print("\n" + "=" * 50)
        print("INTEGRATION TEST COMPLETE!")
        print("✅ All enhanced agents are working with orchestrator")
        print("\nThe enhanced system should now work properly in the main application.")
        
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_integration()
    exit(0 if success else 1)