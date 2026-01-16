#!/usr/bin/env python3
"""
Basic Test
Tests core functionality without Unicode characters
"""

import os
import sys
import time

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from orchestrator import MERNStackOrchestrator


def test_basic_functionality():
    """Test basic orchestrator functionality"""
    print("Starting Basic Functionality Test")
    print("=" * 40)
    
    try:
        # Initialize orchestrator
        orchestrator = MERNStackOrchestrator()
        print("✅ Orchestrator initialized successfully")
        
        # Test project prompt
        test_prompt = "Build a simple todo list application"
        print(f"Test prompt: {test_prompt}")
        
        # Test analysis only (without full build)
        print("\nTesting analysis phase...")
        analysis = orchestrator.analyzer.analyze(test_prompt)
        
        if analysis and "project_name" in analysis:
            print(f"✅ Analysis successful: {analysis['project_name']}")
            print(f"Project type: {analysis.get('project_type', 'Unknown')}")
            print(f"Features: {len(analysis.get('features', []))} features detected")
            return True
        else:
            print("❌ Analysis failed")
            return False
            
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_basic_functionality()
    
    print("\n" + "=" * 40)
    if success:
        print("BASIC TEST PASSED!")
        print("Core functionality is working.")
    else:
        print("BASIC TEST FAILED!")
        print("There are issues with core functionality.")
    
    sys.exit(0 if success else 1)