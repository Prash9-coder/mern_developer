#!/usr/bin/env python3
"""
Test the core enhanced agents integration (without full orchestrator)
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_core_integration():
    """Test that the enhanced agents work with each other"""
    
    print("Testing Core Enhanced Agents Integration")
    print("=" * 50)
    
    mock_analysis = {
        "project_name": "Test E-commerce Store",
        "project_type": "ecommerce_platform", 
        "description": "Build a complete e-commerce platform with shopping cart and checkout",
        "pages": [
            {"name": "Home", "route": "/", "priority": "high", "description": "Landing page with featured products"},
            {"name": "Products", "route": "/products", "priority": "high", "description": "Product catalog"},
            {"name": "Cart", "route": "/cart", "priority": "high", "description": "Shopping cart"}
        ],
        "technologies": ["React", "Node.js", "MongoDB"],
        "features": [
            "User authentication and registration",
            "Product catalog with search and filters", 
            "Shopping cart with persistent storage",
            "Secure checkout with payment processing"
        ]
    }
    
    success_count = 0
    total_tests = 3
    
    # Test 1: Content Generator
    try:
        print("\n1. Testing Content Generator...")
        from ai_agents.content_generator_agent import ContentGenerator
        content_gen = ContentGenerator()
        
        # This is the method that was causing the error
        content_mapping = content_gen.generate_comprehensive_content(mock_analysis)
        
        if content_mapping and len(content_mapping) > 0:
            print(f"   SUCCESS: Content generator working")
            print(f"   Generated {len(content_mapping)} content sections")
            success_count += 1
        else:
            print("   FAILED: No content generated")
    except Exception as e:
        print(f"   FAILED: {e}")
    
    # Test 2: Enhanced Components  
    try:
        print("\n2. Testing Enhanced Components Agent...")
        from ai_agents.enhanced_components_agent import EnhancedComponentsAgent
        components_agent = EnhancedComponentsAgent()
        
        # This is the method that was causing the error
        component_mapping = components_agent.generate_enhanced_components(mock_analysis)
        
        if component_mapping and len(component_mapping) > 0:
            print(f"   SUCCESS: Enhanced components working")
            print(f"   Generated {len(component_mapping)} components")
            success_count += 1
        else:
            print("   FAILED: No components generated")
    except Exception as e:
        print(f"   FAILED: {e}")
    
    # Test 3: Code Generator
    try:
        print("\n3. Testing Code Generator...")
        from ai_agents.code_generator_agent import CodeGenerator
        code_gen = CodeGenerator()
        
        file_map = code_gen.get_file_map(mock_analysis)
        
        if file_map and len(file_map) > 0:
            print(f"   SUCCESS: Code generator working")
            print(f"   Generated {len(file_map)} files in map")
            success_count += 1
        else:
            print("   FAILED: No file map generated")
    except Exception as e:
        print(f"   FAILED: {e}")
    
    # Summary
    print("\n" + "=" * 50)
    print("CORE INTEGRATION TEST RESULTS")
    print("=" * 50)
    print(f"Tests Passed: {success_count}/{total_tests}")
    print(f"Success Rate: {(success_count/total_tests)*100:.1f}%")
    
    if success_count == total_tests:
        print("\n*** CORE INTEGRATION SUCCESSFUL! ***")
        print("\nThe method name mismatch issues have been resolved:")
        print("✓ ContentGenerator.generate_comprehensive_content() - WORKING")
        print("✓ EnhancedComponentsAgent.generate_enhanced_components() - WORKING") 
        print("✓ CodeGenerator.get_file_map() - WORKING")
        print("\nThe enhanced system should now work with the main orchestrator!")
        return True
    else:
        print(f"\n*** {total_tests - success_count} TESTS FAILED ***")
        print("Please check the errors above.")
        return False

if __name__ == "__main__":
    success = test_core_integration()
    exit(0 if success else 1)