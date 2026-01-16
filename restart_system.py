#!/usr/bin/env python3
"""
System Restart Script
Kills existing processes and starts the system fresh
"""

import subprocess
import time
import os
import signal

def kill_processes():
    """Kill existing backend and frontend processes"""
    try:
        # Kill Python processes running main.py
        subprocess.run(['taskkill', '/f', '/im', 'python.exe'], capture_output=True)
        print("Killed Python processes")
        
        # Kill Node.js processes
        subprocess.run(['taskkill', '/f', '/im', 'node.exe'], capture_output=True)
        print("Killed Node.js processes")
        
        time.sleep(2)
        
    except Exception as e:
        print(f"Error killing processes: {e}")

def start_backend():
    """Start the backend server"""
    try:
        os.chdir('backend')
        subprocess.Popen(['python', 'main.py'])
        print("Started backend server")
        time.sleep(3)
        return True
    except Exception as e:
        print(f"Error starting backend: {e}")
        return False

def start_frontend():
    """Start the frontend development server"""
    try:
        os.chdir('../frontend')
        subprocess.Popen(['npm', 'run', 'dev'])
        print("Started frontend server")
        return True
    except Exception as e:
        print(f"Error starting frontend: {e}")
        return False

if __name__ == "__main__":
    print("=== Restarting MERN AI Builder System ===")
    
    # Kill existing processes
    kill_processes()
    
    # Start services
    backend_ok = start_backend()
    frontend_ok = start_frontend()
    
    print("\n=== System Status ===")
    print(f"Backend: {'✅ Running' if backend_ok else '❌ Failed'}")
    print(f"Frontend: {'✅ Running' if frontend_ok else '❌ Failed'}")
    
    if backend_ok and frontend_ok:
        print("\n🎉 System restarted successfully!")
        print("Backend: http://127.0.0.1:5000")
        print("Frontend: http://127.0.0.1:3000")
    else:
        print("\n⚠️ Some services failed to start. Check the logs above.")