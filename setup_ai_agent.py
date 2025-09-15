#!/usr/bin/env python3
"""
Setup script for Real AI Agent
"""

import os
import subprocess

def check_openai_key():
    """Check if OpenAI API key is set"""
    api_key = os.getenv('OPENAI_API_KEY')
    if api_key:
        print("✅ OPENAI_API_KEY is set")
        return True
    else:
        print("❌ OPENAI_API_KEY is not set")
        return False

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    
    packages = [
        'requests',
        'openai',
        'pillow',
        'opencv-python'
    ]
    
    for package in packages:
        try:
            subprocess.run(['pip3', 'install', package], check=True)
            print(f"✅ Installed {package}")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")

def setup_instructions():
    """Show setup instructions"""
    print("\n🤖 Real AI Agent Setup Instructions")
    print("=" * 50)
    
    print("\n1. Get OpenAI API Key:")
    print("   - Go to: https://platform.openai.com/api-keys")
    print("   - Create a new API key")
    print("   - Copy the key")
    
    print("\n2. Set the API Key:")
    print("   export OPENAI_API_KEY='your-key-here'")
    print("   # Add this to your ~/.zshrc or ~/.bash_profile")
    
    print("\n3. Test the setup:")
    print("   python3 real_ai_agent.py")
    
    print("\n4. Features:")
    print("   - Real computer vision analysis")
    print("   - Intelligent button detection")
    print("   - Context-aware navigation")
    print("   - Confidence scoring")
    print("   - Fallback analysis if API unavailable")

def main():
    print("🚀 Real AI Agent Setup")
    print("=" * 30)
    
    # Check current setup
    has_key = check_openai_key()
    
    # Install requirements
    install_requirements()
    
    # Show instructions
    setup_instructions()
    
    if not has_key:
        print("\n⚠️  Remember to set your OPENAI_API_KEY before running the agent!")
    else:
        print("\n✅ Setup complete! You can run: python3 real_ai_agent.py")

if __name__ == "__main__":
    main()

