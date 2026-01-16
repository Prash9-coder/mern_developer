#!/usr/bin/env python3
"""
Fix port conflict issues for generated projects
"""

import os
import subprocess
import sys

def fix_port_conflicts():
    """Fix port conflicts and provide solutions"""
    
    print("Port Conflict Fix Tool")
    print("=" * 30)
    
    # Check if port 5000 is in use
    try:
        result = subprocess.run(
            ["netstat", "-ano", "|", "findstr", ":5000"], 
            shell=True, 
            capture_output=True, 
            text=True
        )
        
        if result.returncode == 0 and result.stdout.strip():
            print("⚠️  Port 5000 is currently in use!")
            print("\nProcesses using port 5000:")
            print(result.stdout)
            
            print("\n🔧 SOLUTIONS:")
            print("1. Kill the process using port 5000:")
            print("   taskkill /PID <PROCESS_ID> /F")
            print("   (Replace <PROCESS_ID> with the PID from above)")
            
            print("\n2. Use the NEW enhanced server (automatic port selection):")
            print("   The enhanced AI builder now uses dynamic ports!")
            print("   New projects will automatically find available ports.")
            
            print("\n3. Run a different project on a different port:")
            print("   cd generated_projects/your-project/backend")
            print("   set PORT=5001 && npm run dev")
            
        else:
            print("✅ Port 5000 is available!")
            
    except Exception as e:
        print(f"Could not check port status: {e}")
    
    print("\n" + "=" * 30)
    print("ENHANCED SOLUTION")
    print("=" * 30)
    print("The enhanced AI builder now includes:")
    print("✅ Dynamic port detection")
    print("✅ Automatic port selection")
    print("✅ Port conflict resolution")
    print("✅ Frontend-backend port synchronization")
    
    print("\nNew projects will:")
    print("• Automatically find available ports")
    print("• Avoid port conflicts")
    print("• Work immediately without manual fixes")
    
    return True

def kill_process_on_port(port):
    """Kill process running on specified port"""
    try:
        # Find process using the port
        result = subprocess.run(
            ["netstat", "-ano", "|", "findstr", f":{port}"], 
            shell=True, 
            capture_output=True, 
            text=True
        )
        
        if result.returncode == 0 and result.stdout.strip():
            lines = result.stdout.strip().split('\n')
            for line in lines:
                if f':{port}' in line:
                    parts = line.split()
                    if len(parts) >= 5:
                        pid = parts[-1]
                        print(f"Killing process {pid} on port {port}...")
                        kill_result = subprocess.run(
                            ["taskkill", "/PID", pid, "/F"], 
                            capture_output=True, 
                            text=True
                        )
                        if kill_result.returncode == 0:
                            print(f"✅ Successfully killed process {pid}")
                            return True
                        else:
                            print(f"❌ Failed to kill process {pid}")
                            return False
        else:
            print(f"No process found using port {port}")
            return True
            
    except Exception as e:
        print(f"Error killing process: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "kill":
        port = sys.argv[2] if len(sys.argv) > 2 else "5000"
        kill_process_on_port(port)
    else:
        fix_port_conflicts()