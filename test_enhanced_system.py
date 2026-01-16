#!/usr/bin/env python3
"""
Test script for the enhanced AI project builder system.
Tests the new comprehensive content generation and component creation.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ai_agents.analyzer_agent import ProjectAnalyzer
from ai_agents.code_generator_agent import CodeGenerator
from ai_agents.content_generator_agent import content_generator
from ai_agents.enhanced_components_agent import enhanced_components_agent

def test_enhanced_system():
    """Test the enhanced project building system"""
    
    print("🚀 Testing Enhanced AI Project Builder System")
    print("=" * 60)
    
    # Test user prompt for analytics project
    test_prompt = "Build an analytics dashboard for tracking website performance metrics like user engagement, revenue, and conversion rates"
    
    print(f"📝 Test Prompt: {test_prompt}")
    print()
    
    try:
        # Step 1: Analyze project
        print("Step 1: Analyzing project requirements...")
        analyzer = ProjectAnalyzer()
        analysis = analyzer.analyze(test_prompt)
        
        print(f"✅ Analysis completed!")
        print(f"   Project Type: {analysis.get('project_type')}")
        print(f"   Project Name: {analysis.get('project_name')}")
        print(f"   Pages Generated: {len(analysis.get('pages', []))}")
        print()
        
        # Step 2: Test content generation
        print("Step 2: Testing content generation...")
        enhanced_content = analysis.get('enhanced_content', {})
        
        if enhanced_content:
            website_structure = enhanced_content.get('website_structure', {})
            pages = website_structure.get('pages', [])
            print(f"✅ Content generated!")
            print(f"   Website Structure: {website_structure.get('layout', 'unknown')} layout")
            print(f"   Pages in Structure: {len(pages)}")
            for page in pages[:3]:  # Show first 3 pages
                print(f"     - {page.get('name')} ({page.get('route')})")
            if len(pages) > 3:
                print(f"     ... and {len(pages) - 3} more pages")
        else:
            print("❌ No enhanced content generated")
        print()
        
        # Step 3: Test component generation
        print("Step 3: Testing enhanced component generation...")
        components = enhanced_components_agent.generate_enhanced_components(analysis)
        print(f"✅ Components generated: {len(components)}")
        for component_path in list(components.keys())[:5]:  # Show first 5 components
            print(f"     - {component_path}")
        if len(components) > 5:
            print(f"     ... and {len(components) - 5} more components")
        print()
        
        # Step 4: Test file map generation
        print("Step 4: Testing file map generation...")
        generator = CodeGenerator()
        file_map = generator.get_file_map(analysis)
        print(f"✅ File map generated: {len(file_map)} files")
        
        # Count different types of files
        pages_count = sum(1 for path in file_map.keys() if '/pages/' in path and path.endswith('.jsx'))
        components_count = sum(1 for path in file_map.keys() if '/components/' in path and path.endswith('.jsx'))
        
        print(f"   Pages: {pages_count}")
        print(f"   Components: {components_count}")
        print()
        
        # Step 5: Test specific page generation
        print("Step 5: Testing page generation...")
        if analysis.get('enhanced_content', {}).get('page_content'):
            page_content = analysis['enhanced_content']['page_content']
            if 'Dashboard' in page_content:
                print("✅ Dashboard page content available")
                content_preview = page_content['Dashboard'][:100] + "..."
                print(f"   Content preview: {content_preview}")
            else:
                print("ℹ️  No Dashboard content found")
        
        print()
        
        # Summary
        print("🎉 Enhanced System Test Complete!")
        print("=" * 60)
        print("Summary:")
        print(f"✅ Project Analysis: {'PASSED' if analysis else 'FAILED'}")
        print(f"✅ Content Generation: {'PASSED' if enhanced_content else 'FAILED'}")
        print(f"✅ Component Generation: {'PASSED' if components else 'FAILED'}")
        print(f"✅ File Map Generation: {'PASSED' if file_map else 'FAILED'}")
        print()
        
        if analysis and enhanced_content and components and file_map:
            print("🎊 ALL TESTS PASSED! Enhanced system is working correctly.")
            return True
        else:
            print("⚠️  Some tests failed. Check the output above.")
            return False
            
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_different_project_types():
    """Test the system with different project types"""
    
    print("\n🔬 Testing Different Project Types")
    print("=" * 60)
    
    test_cases = [
        {
            "prompt": "Create an e-commerce website for selling electronics",
            "type": "E-commerce"
        },
        {
            "prompt": "Build a personal portfolio website for a web developer",
            "type": "Portfolio"
        },
        {
            "prompt": "Develop a blog platform for tech articles",
            "type": "Blog"
        }
    ]
    
    analyzer = ProjectAnalyzer()
    
    for test_case in test_cases:
        print(f"\n📝 Testing {test_case['type']} Project:")
        print(f"   Prompt: {test_case['prompt']}")
        
        try:
            analysis = analyzer.analyze(test_case['prompt'])
            pages = analysis.get('pages', [])
            enhanced_content = analysis.get('enhanced_content', {})
            
            print(f"   ✅ Analysis: {len(pages)} pages generated")
            print(f"   ✅ Content: {len(enhanced_content)} content sections")
            
        except Exception as e:
            print(f"   ❌ Failed: {e}")
    
    print("\n🎯 Multi-project type testing completed!")

if __name__ == "__main__":
    success = test_enhanced_system()
    test_different_project_types()
    
    if success:
        print("\n🏆 Enhanced AI Project Builder System is ready for production!")
    else:
        print("\n⚠️  System needs debugging before production use.")
    
    sys.exit(0 if success else 1)