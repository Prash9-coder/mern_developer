#!/usr/bin/env python3
"""
Complete Workflow Test
Tests the entire MERN AI Builder workflow from start to finish
"""

import os
import sys
import time
import json
import subprocess
import requests
from pathlib import Path

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from orchestrator import MERNStackOrchestrator


def test_complete_workflow():
    """Test the complete workflow"""
    print("🚀 Starting Complete Workflow Test")
    print("=" * 60)
    
    # Initialize orchestrator
    orchestrator = MERNStackOrchestrator()
    
    # Test project prompt
    test_prompt = "Build a modern e-commerce website with product catalog, shopping cart, and user registration. Include a dashboard for admin users."
    
    print(f"📝 Test Prompt: {test_prompt}")
    print()
    
    # Progress callback to track progress
    progress_logs = []
    
    def progress_callback(log_entry):
        progress_logs.append(log_entry)
        print(f"📊 {log_entry.get('message', '')}")
    
    try:
        # Start the build process
        print("🏗️ Starting project build...")
        start_time = time.time()
        
        result = orchestrator.build_project(test_prompt, progress_callback)
        
        build_time = time.time() - start_time
        
        print()
        print("✅ Build completed!")
        print(f"⏱️ Build time: {build_time:.2f} seconds")
        print()
        
        # Analyze results
        if result.get("success"):
            print("🎉 SUCCESS: Project built successfully!")
            print()
            
            # Print summary
            project_name = result.get("project_name", "Unknown")
            project_path = result.get("project_path", "")
            files_created = result.get("files_created", 0)
            errors_fixed = result.get("errors_fixed", 0)
            
            print("📊 BUILD SUMMARY:")
            print(f"   Project Name: {project_name}")
            print(f"   Project Path: {project_path}")
            print(f"   Files Created: {files_created}")
            print(f"   Errors Fixed: {errors_fixed}")
            print(f"   Build Time: {build_time:.2f}s")
            print()
            
            # Print URLs
            urls = result.get("urls", {})
            if urls:
                print("🌐 ACCESS URLS:")
                for name, url in urls.items():
                    print(f"   {name.title()}: {url}")
                print()
            
            # Print verification results
            verification = result.get("verification", {})
            if verification:
                print("✅ VERIFICATION RESULTS:")
                for key, value in verification.items():
                    status = "✅" if value else "❌"
                    print(f"   {key}: {status} {value}")
                print()
            
            # Print error fixing results
            if errors_fixed > 0:
                print(f"🔧 ERROR FIXING: Fixed {errors_fixed} errors during build!")
            else:
                print("✅ NO ERRORS: Project built without errors!")
            print()
            
            # Test if servers are running
            print("🧪 TESTING SERVERS:")
            test_servers(result.get("urls", {}))
            
            return True
            
        else:
            print("❌ FAILED: Build failed!")
            error = result.get("error", "Unknown error")
            print(f"   Error: {error}")
            
            # Print recent logs for debugging
            print("\n📋 RECENT LOGS:")
            for log in progress_logs[-10:]:
                print(f"   {log.get('message', '')}")
            
            return False
            
    except Exception as e:
        print(f"❌ EXCEPTION: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        # Cleanup
        print("\n🧹 Cleaning up...")
        try:
            orchestrator.cleanup()
        except:
            pass


def test_servers(urls: dict):
    """Test if servers are responding"""
    print()
    
    for name, url in urls.items():
        if not url:
            continue
            
        try:
            print(f"   Testing {name} server at {url}...")
            
            # Add timeout to prevent hanging
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                print(f"   ✅ {name} server is responding (Status: {response.status_code})")
            else:
                print(f"   ⚠️ {name} server responded with status {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print(f"   ❌ {name} server is not responding (Connection Error)")
        except requests.exceptions.Timeout:
            print(f"   ❌ {name} server is not responding (Timeout)")
        except Exception as e:
            print(f"   ❌ {name} server test failed: {str(e)}")


def main():
    """Main test function"""
    print("🧪 MERN AI Builder - Complete Workflow Test")
    print("=" * 60)
    print()
    
    # Check if required dependencies are installed
    print("🔍 Checking dependencies...")
    
    required_packages = [
        "fastapi", "uvicorn", "pydantic", "python-dotenv",
        "requests", "subprocess32", "pathlib", "threading"
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        print("Please install missing packages and try again.")
        return False
    
    print("✅ All required packages are available")
    print()
    
    # Run the test
    success = test_complete_workflow()
    
    print()
    print("=" * 60)
    if success:
        print("🎉 WORKFLOW TEST PASSED!")
        print("The complete MERN AI Builder workflow is working correctly.")
    else:
        print("❌ WORKFLOW TEST FAILED!")
        print("There are issues with the workflow that need to be addressed.")
    
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)