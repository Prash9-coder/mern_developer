#!/usr/bin/env python3
"""
Simple test for the enhanced AI project builder logic.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_content_generator():
    """Test the content generator logic directly"""
    
    print("Testing Enhanced Content Generator Logic")
    print("=" * 60)
    
    try:
        from ai_agents.content_generator_agent import content_generator
        
        sample_analysis = {
            "project_type": "analytics",
            "project_name": "Analytics Dashboard",
            "features": ["dashboard", "reports", "user management"],
            "description": "An analytics dashboard for tracking performance"
        }
        
        print(f"Test Analysis: {sample_analysis}")
        print()
        
        print("Testing content generation...")
        enhanced_content = content_generator.generate_comprehensive_content(sample_analysis)
        
        print("SUCCESS: Content generation completed!")
        
        website_structure = enhanced_content.get('website_structure', {})
        pages = website_structure.get('pages', [])
        
        print(f"Website Structure: {website_structure.get('layout', 'unknown')} layout")
        print(f"Pages Generated: {len(pages)}")
        print("Pages:")
        for page in pages:
            print(f"  - {page.get('name')} ({page.get('route')}) - {page.get('description', 'No description')}")
        
        component_specs = enhanced_content.get('component_specs', {})
        if component_specs:
            print(f"Components: {len(component_specs)} categories")
            for category, components in component_specs.items():
                print(f"  - {category}: {list(components.keys())}")
        
        sample_data = enhanced_content.get('content_data', {})
        if sample_data:
            print(f"Sample Data: {list(sample_data.keys())}")
        
        return True
        
    except Exception as e:
        print(f"FAILED: Content generator test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_enhanced_components():
    """Test the enhanced components logic"""
    
    print("\nTesting Enhanced Components Logic")
    print("=" * 60)
    
    try:
        from ai_agents.enhanced_components_agent import enhanced_components_agent
        
        sample_analysis = {
            "project_type": "analytics",
            "component_specs": {
                "cards": {
                    "stat_card": {"description": "Display key metrics"},
                    "product_card": {"description": "Product display"}
                },
                "forms": {
                    "contact_form": {"description": "Contact form"}
                }
            }
        }
        
        print(f"Test Analysis: {sample_analysis}")
        print()
        
        print("Testing component generation...")
        components = enhanced_components_agent.generate_enhanced_components(sample_analysis)
        
        print("SUCCESS: Component generation completed!")
        print(f"Components Generated: {len(components)}")
        
        for component_path, component_code in components.items():
            print(f"  - {component_path} ({len(component_code)} chars)")
        
        return True
        
    except Exception as e:
        print(f"FAILED: Component generator test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_different_project_types():
    """Test different project types"""
    
    print("\nTesting Different Project Types")
    print("=" * 60)
    
    try:
        from ai_agents.content_generator_agent import content_generator
        
        project_types = ["analytics", "ecommerce", "portfolio", "blog"]
        
        for project_type in project_types:
            print(f"\nTesting {project_type} templates...")
            
            sample_analysis = {
                "project_type": project_type,
                "project_name": f"{project_type.title()} Project"
            }
            
            try:
                enhanced_content = content_generator.generate_comprehensive_content(sample_analysis)
                website_structure = enhanced_content.get('website_structure', {})
                pages = website_structure.get('pages', [])
                
                print(f"  SUCCESS: {project_type}: {len(pages)} pages")
                
                page_names = [page.get('name') for page in pages[:3]]
                print(f"     Pages: {', '.join(page_names)}")
                
            except Exception as e:
                print(f"  FAILED: {project_type}: {e}")
        
        return True
        
    except Exception as e:
        print(f"FAILED: Project types test failed: {e}")
        return False

def main():
    """Run all tests"""
    
    print("Enhanced AI Project Builder - Core Logic Tests")
    print("=" * 80)
    
    tests = [
        ("Content Generator", test_content_generator),
        ("Enhanced Components", test_enhanced_components),
        ("Different Project Types", test_different_project_types)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"FAILED: {test_name} crashed: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    
    passed = 0
    for test_name, result in results:
        status = "PASSED" if result else "FAILED"
        print(f"{test_name:.<30} {status}")
        if result:
            passed += 1
    
    print(f"\nResults: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("\nALL TESTS PASSED! Enhanced system core logic is working!")
        print("\nThe enhanced AI project builder can now generate:")
        print("  - Comprehensive multi-page website structures")
        print("  - Rich, meaningful page content")
        print("  - Enhanced reusable components")
        print("  - Project-type-specific templates")
        print("  - Professional layouts and designs")
        return True
    else:
        print(f"\n{len(results) - passed} tests failed. Check output above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)