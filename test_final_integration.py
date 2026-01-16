#!/usr/bin/env python3
"""
Final integration test to verify the enhanced system works
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_final_integration():
    """Test the final integrated enhanced system"""
    
    print("Final Integration Test - Enhanced MERN AI Builder")
    print("=" * 55)
    
    # Mock analysis data
    mock_analysis = {
        "project_name": "Test E-commerce Platform",
        "project_type": "ecommerce_platform",
        "description": "Build a complete e-commerce platform",
        "pages": [
            {"name": "Home", "route": "/", "priority": "high", "description": "Landing page"},
            {"name": "Products", "route": "/products", "priority": "high", "description": "Product catalog"},
            {"name": "Cart", "route": "/cart", "priority": "high", "description": "Shopping cart"}
        ],
        "technologies": ["React", "Node.js", "MongoDB"],
        "features": ["Authentication", "Shopping cart", "Payment processing"]
    }
    
    success_count = 0
    total_tests = 4
    
    # Test 1: Content Generator
    try:
        print("\n1. Testing Content Generator...")
        from ai_agents.content_generator_agent import ContentGenerator
        content_gen = ContentGenerator()
        content_mapping = content_gen.generate_comprehensive_content(mock_analysis)
        
        if content_mapping and len(content_mapping) > 0:
            print(f"   ✅ SUCCESS: Content generator working ({len(content_mapping)} sections)")
            success_count += 1
        else:
            print("   ❌ FAILED: No content generated")
    except Exception as e:
        print(f"   ❌ FAILED: {e}")
    
    # Test 2: Enhanced Components
    try:
        print("\n2. Testing Enhanced Components...")
        from ai_agents.enhanced_components_agent import EnhancedComponentsAgent
        components_agent = EnhancedComponentsAgent()
        component_mapping = components_agent.generate_enhanced_components(mock_analysis)
        
        if component_mapping and len(component_mapping) > 0:
            print(f"   ✅ SUCCESS: Enhanced components working ({len(component_mapping)} components)")
            success_count += 1
        else:
            print("   ❌ FAILED: No components generated")
    except Exception as e:
        print(f"   ❌ FAILED: {e}")
    
    # Test 3: Code Generator File Map
    try:
        print("\n3. Testing Code Generator File Map...")
        from ai_agents.code_generator_agent import CodeGenerator
        code_gen = CodeGenerator()
        file_map = code_gen.get_file_map(mock_analysis)
        
        if file_map and len(file_map) > 0:
            print(f"   ✅ SUCCESS: Code generator file map working ({len(file_map)} files)")
            success_count += 1
        else:
            print("   ❌ FAILED: No file map generated")
    except Exception as e:
        print(f"   ❌ FAILED: {e}")
    
    # Test 4: Code Generator Generate File
    try:
        print("\n4. Testing Code Generator File Generation...")
        test_file_path = "frontend/src/pages/Home.jsx"
        content = code_gen.generate_file(test_file_path, mock_analysis)
        
        if content and len(content.strip()) > 50:
            print(f"   ✅ SUCCESS: Code generator file generation working ({len(content)} chars)")
            success_count += 1
        else:
            print("   ❌ FAILED: No or insufficient content generated")
    except Exception as e:
        print(f"   ❌ FAILED: {e}")
    
    # Summary
    print("\n" + "=" * 55)
    print("FINAL INTEGRATION TEST RESULTS")
    print("=" * 55)
    print(f"Tests Passed: {success_count}/{total_tests}")
    print(f"Success Rate: {(success_count/total_tests)*100:.1f}%")
    
    if success_count == total_tests:
        print("\n🎉 ALL TESTS PASSED!")
        print("\n✅ ENHANCED SYSTEM STATUS:")
        print("   • Content Generator: Working")
        print("   • Enhanced Components: Working")
        print("   • Code Generator: Working")
        print("   • File Generation: Working")
        
        print("\n🚀 READY FOR PRODUCTION!")
        print("\nThe enhanced MERN AI Builder should now work correctly.")
        print("The build process that failed before should now succeed.")
        return True
    else:
        print(f"\n❌ {total_tests - success_count} TESTS FAILED")
        print("Please check the errors above.")
        return False

if __name__ == "__main__":
    success = test_final_integration()
    exit(0 if success else 1)