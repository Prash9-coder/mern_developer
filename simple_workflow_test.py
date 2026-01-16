#!/usr/bin/env python3
"""
Simple Workflow Test
Tests core functionality without Unicode issues
"""

import os
import sys
import time

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from orchestrator import MERNStackOrchestrator


def test_simple_workflow():
    """Test the basic workflow functionality"""
    print("Starting Simple Workflow Test")
    print("=" * 50)
    
    # Initialize orchestrator
    orchestrator = MERNStackOrchestrator()
    
    # Test project prompt
    test_prompt = "Build a simple todo list application with user registration and login."
    
    print(f"Test Prompt: {test_prompt}")
    print()
    
    # Progress callback to track progress
    progress_logs = []
    
    def progress_callback(log_entry):
        progress_logs.append(log_entry)
        print(f"Progress: {log_entry.get('message', '')}")
    
    try:
        # Start the build process
        print("Starting project build...")
        start_time = time.time()
        
        result = orchestrator.build_project(test_prompt, progress_callback)
        
        build_time = time.time() - start_time
        
        print()
        print("Build completed!")
        print(f"Build time: {build_time:.2f} seconds")
        print()
        
        # Analyze results
        if result.get("success"):
            print("SUCCESS: Project built successfully!")
            print()
            
            # Print summary
            project_name = result.get("project_name", "Unknown")
            project_path = result.get("project_path", "")
            
            print(f"Project Name: {project_name}")
            print(f"Project Path: {project_path}")
            print(f"Frontend URL: {result.get('frontend_url', 'Not available')}")
            print(f"Backend URL: {result.get('backend_url', 'Not available')}")
            print()
            
            # Check if project files were created
            if project_path and os.path.exists(project_path):
                print("Project files created successfully!")
                
                # Count files
                file_count = 0
                for root, dirs, files in os.walk(project_path):
                    file_count += len(files)
                
                print(f"Total files created: {file_count}")
                
                # Check for key files
                key_files = [
                    "frontend/package.json",
                    "backend/package.json",
                    "frontend/src/App.jsx",
                    "backend/server.js"
                ]
                
                for key_file in key_files:
                    full_path = os.path.join(project_path, key_file)
                    if os.path.exists(full_path):
                        print(f"✅ {key_file} exists")
                    else:
                        print(f"❌ {key_file} missing")
                
                return True
            else:
                print("❌ Project path not found")
                return False
        else:
            print("❌ Build failed!")
            print(f"Error: {result.get('error', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"❌ Test failed with exception: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        # Cleanup
        print("\nCleaning up...")
        try:
            orchestrator.cleanup()
        except:
            pass


if __name__ == "__main__":
    success = test_simple_workflow()
    
    print()
    print("=" * 50)
    if success:
        print("WORKFLOW TEST PASSED!")
        print("The MERN AI Builder is working correctly.")
    else:
        print("WORKFLOW TEST FAILED!")
        print("There are issues that need to be addressed.")
    
    sys.exit(0 if success else 1)