#!/usr/bin/env python3
"""
Complete setup and run script for Enhanced AI Agent and Figma Generation
This script handles everything needed to run the enhanced AI agent and generate Figma files.
"""

import os
import sys
import subprocess
import platform
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.6 or higher"""
    if sys.version_info < (3, 6):
        print("❌ Python 3.6 or higher is required")
        print(f"   Current version: {sys.version}")
        print("   Please install Python 3.6+ from https://python.org")
        return False
    print(f"✅ Python {sys.version.split()[0]} detected")
    return True

def check_pip():
    """Check if pip is available"""
    try:
        subprocess.run([sys.executable, "-m", "pip", "--version"], 
                      check=True, capture_output=True)
        print("✅ pip is available")
        return True
    except subprocess.CalledProcessError:
        print("❌ pip is not available")
        print("   Please install pip or use get-pip.py")
        return False

def install_requirements():
    """Install required Python packages"""
    print("\n📦 Installing Python dependencies...")
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def check_adb():
    """Check if ADB is available"""
    print("\n🔍 Checking for ADB...")
    
    # Try to find ADB in common locations
    adb_paths = [
        'adb',  # In PATH
        '~/Library/Android/sdk/platform-tools/adb',  # macOS
        '~/Android/Sdk/platform-tools/adb',  # Linux
        '~/AppData/Local/Android/Sdk/platform-tools/adb.exe',  # Windows
        '/usr/local/bin/adb',
        '/opt/homebrew/bin/adb'
    ]
    
    for path in adb_paths:
        expanded_path = os.path.expanduser(path)
        if shutil.which(expanded_path) or os.path.exists(expanded_path):
            print(f"✅ ADB found at: {expanded_path}")
            return True
    
    print("❌ ADB not found")
    print("   Please install Android SDK Platform Tools:")
    print("   - macOS: brew install android-platform-tools")
    print("   - Linux: sudo apt install android-tools-adb")
    print("   - Windows: Download from https://developer.android.com/studio/releases/platform-tools")
    return False

def check_device_connection():
    """Check if Android device is connected"""
    print("\n📱 Checking device connection...")
    try:
        result = subprocess.run(['adb', 'devices'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            lines = result.stdout.strip().split('\n')[1:]  # Skip header
            devices = [line for line in lines if line.strip() and 'device' in line]
            if devices:
                print(f"✅ {len(devices)} device(s) connected")
                for device in devices:
                    print(f"   {device}")
                return True
            else:
                print("❌ No devices connected")
                print("   Please connect your Android device and enable USB debugging")
                return False
        else:
            print("❌ ADB command failed")
            return False
    except subprocess.TimeoutExpired:
        print("❌ ADB command timed out")
        return False
    except FileNotFoundError:
        print("❌ ADB command not found")
        return False

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    directories = ['screenshots', 'figma_output', 'apks']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created/verified directory: {directory}")

def run_enhanced_agent():
    """Run the enhanced AI agent"""
    print("\n🤖 Running Enhanced AI Agent...")
    print("   This will take screenshots of your Android app")
    print("   Make sure your app is open on the device")
    
    try:
        # Check if OpenAI API key is set
        if not os.getenv('OPENAI_API_KEY'):
            print("⚠️  OPENAI_API_KEY not set, using simple enhanced agent instead")
            subprocess.run([sys.executable, "simple_enhanced_agent.py"], check=True)
        else:
            print("✅ Using enhanced AI agent with OpenAI API")
            subprocess.run([sys.executable, "enhanced_ai_agent.py"], check=True)
        
        print("✅ Enhanced AI Agent completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Enhanced AI Agent failed: {e}")
        return False
    except KeyboardInterrupt:
        print("\n⚠️  Enhanced AI Agent interrupted by user")
        return False

def generate_figma():
    """Generate Figma files from screenshots"""
    print("\n🎨 Generating Figma files...")
    
    # Check if screenshots exist
    screenshots_dir = Path("screenshots")
    if not screenshots_dir.exists() or not list(screenshots_dir.iterdir()):
        print("❌ No screenshots found")
        print("   Please run the enhanced AI agent first")
        return False
    
    try:
        subprocess.run([sys.executable, "generate_figma_from_existing.py"], check=True)
        print("✅ Figma files generated successfully")
        print("   Check the 'figma_output' directory for generated files")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Figma generation failed: {e}")
        return False

def main():
    """Main setup and run function"""
    print("🚀 Enhanced AI Agent & Figma Generator Setup")
    print("=" * 50)
    
    # Step 1: Check Python
    if not check_python_version():
        return False
    
    # Step 2: Check pip
    if not check_pip():
        return False
    
    # Step 3: Install requirements
    if not install_requirements():
        return False
    
    # Step 4: Create directories
    create_directories()
    
    # Step 5: Check ADB
    if not check_adb():
        print("\n⚠️  ADB not found, but continuing...")
        print("   You can install ADB later and run the script again")
    
    # Step 6: Check device connection
    device_connected = check_device_connection()
    
    if not device_connected:
        print("\n⚠️  No device connected")
        print("   Please connect your Android device and enable USB debugging")
        print("   Then run this script again")
        return False
    
    # Step 7: Run enhanced agent
    print("\n" + "=" * 50)
    print("🎯 Ready to run Enhanced AI Agent!")
    print("   Make sure your Android app is open on the device")
    input("   Press Enter to continue...")
    
    if not run_enhanced_agent():
        return False
    
    # Step 8: Generate Figma files
    print("\n" + "=" * 50)
    print("🎨 Ready to generate Figma files!")
    input("   Press Enter to continue...")
    
    if not generate_figma():
        return False
    
    print("\n" + "=" * 50)
    print("🎉 Setup and execution completed successfully!")
    print("   Check the following directories for results:")
    print("   - screenshots/ - Screenshots taken from your app")
    print("   - figma_output/ - Generated Figma files")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
