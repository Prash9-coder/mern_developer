#!/usr/bin/env python3
"""
Simple Test
Tests basic functionality
"""

import os
import sys

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from orchestrator import MERNStackOrchestrator
    print("SUCCESS: Orchestrator imported successfully")
    
    # Test initialization
    orchestrator = MERNStackOrchestrator()
    print("SUCCESS: Orchestrator initialized successfully")
    
    # Test analysis
    test_prompt = "Build a todo list application"
    analysis = orchestrator.analyzer.analyze(test_prompt)
    
    if analysis and "project_name" in analysis:
        print(f"SUCCESS: Analysis completed for {analysis['project_name']}")
        print(f"Project type: {analysis.get('project_type', 'Unknown')}")
        print(f"Features detected: {len(analysis.get('features', []))}")
    else:
        print("ERROR: Analysis failed")
        
except Exception as e:
    print(f"ERROR: {str(e)}")
    import traceback
    traceback.print_exc()