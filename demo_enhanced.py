#!/usr/bin/env python3
"""
Enhanced MERN AI Builder - Quick Demo
Shows the enhanced capabilities in action
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def demo_enhanced_system():
    """Demonstrate the enhanced system capabilities"""
    
    print("=" * 60)
    print("ENHANCED MERN AI BUILDER - DEMO")
    print("=" * 60)
    
    # Sample enhanced project analysis
    mock_analysis = {
        "project_name": "E-Commerce Store",
        "project_type": "ecommerce_platform",
        "description": "Build a complete e-commerce platform with shopping cart, checkout, user accounts, and payment processing",
        "pages": [
            {"name": "Home", "route": "/", "priority": "high", "description": "Landing page with featured products"},
            {"name": "Products", "route": "/products", "priority": "high", "description": "Product catalog with filters"},
            {"name": "Cart", "route": "/cart", "priority": "high", "description": "Shopping cart"},
            {"name": "Checkout", "route": "/checkout", "priority": "high", "description": "Checkout process"},
            {"name": "User Profile", "route": "/profile", "priority": "medium", "description": "User account management"}
        ],
        "technologies": ["React", "Node.js", "MongoDB", "Stripe"],
        "features": [
            "User authentication and registration",
            "Product catalog with search and filters",
            "Shopping cart with persistent storage",
            "Secure checkout with payment processing",
            "Order history and tracking",
            "Admin dashboard for product management"
        ]
    }
    
    print(f"PROJECT: {mock_analysis['project_name']}")
    print(f"TYPE: {mock_analysis['project_type']}")
    print(f"PAGES: {len(mock_analysis['pages'])} pages")
    print()
    
    # Demo 1: Content Generation
    print("1. CONTENT GENERATION")
    print("-" * 30)
    try:
        from ai_agents.content_generator_agent import ContentGenerator
        content_gen = ContentGenerator()
        content_mapping = content_gen.generate_comprehensive_content(mock_analysis)
        
        print("Generated rich content sections:")
        for section, content in content_mapping.items():
            if isinstance(content, dict) and 'heading' in content:
                print(f"  - {section}: '{content['heading']}'")
            else:
                print(f"  - {section}: Complex content structure")
        print()
    except Exception as e:
        print(f"Error: {e}")
    
    # Demo 2: Enhanced Components
    print("2. ENHANCED COMPONENTS")
    print("-" * 30)
    try:
        from ai_agents.enhanced_components_agent import EnhancedComponentsAgent
        components_agent = EnhancedComponentsAgent()
        component_mapping = components_agent.generate_enhanced_components(mock_analysis)
        
        print("Generated professional React components:")
        for component_path, component_content in list(component_mapping.items())[:3]:
            print(f"  - {component_path}")
        if len(component_mapping) > 3:
            print(f"  - ... and {len(component_mapping) - 3} more components")
        print()
    except Exception as e:
        print(f"Error: {e}")
    
    # Demo 3: Website Preview
    print("3. WEBSITE PREVIEW")
    print("-" * 30)
    try:
        from ai_agents.website_preview_agent import WebsitePreviewAgent
        preview_agent = WebsitePreviewAgent()
        
        # Create a temporary project structure for demo
        demo_path = "demo_ecommerce"
        os.makedirs(f"generated_projects/{demo_path}", exist_ok=True)
        
        explanation = preview_agent.generate_website_explanation(f"generated_projects/{demo_path}", "en")
        if explanation:
            print("Generated website explanation:")
            # Show first 200 characters without emojis
            preview = explanation.replace('🌟', '').replace('✨', '')[:200]
            print(f"  {preview}...")
        print()
    except Exception as e:
        print(f"Error: {e}")
    
    # Demo 4: File Map Generation
    print("4. PROJECT STRUCTURE")
    print("-" * 30)
    try:
        from ai_agents.code_generator_agent import CodeGenerator
        code_gen = CodeGenerator()
        file_map = code_gen.get_file_map(mock_analysis)
        
        print("Generated project file structure:")
        print(f"  Total files: {len(file_map)}")
        
        # Show some key files
        key_files = [f for f in file_map.keys() if any(key in f for key in ['package.json', 'App.jsx', 'server.js', 'models'])]
        for file_path in key_files[:5]:
            print(f"  - {file_path}")
        print()
    except Exception as e:
        print(f"Error: {e}")
    
    print("=" * 60)
    print("TRANSFORMATION COMPLETE!")
    print("=" * 60)
    print("BEFORE: Basic homepage animations")
    print("AFTER:  Complete professional websites with:")
    print("  * Rich, meaningful content for every page")
    print("  * Professional React components")
    print("  * Auto-dependency installation")
    print("  * Error detection and fixing")
    print("  * Website preview and explanation")
    print("  * Production-ready templates")
    print()
    print("Your AI builder now creates full-fledged websites!")

if __name__ == "__main__":
    demo_enhanced_system()