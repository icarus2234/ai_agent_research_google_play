#!/usr/bin/env python3
"""
Test script for Enhanced AI Agent
"""

import subprocess
import sys
import os

def test_adb_connection():
    """Test if ADB is working"""
    print("🔍 Testing ADB connection...")
    
    try:
        result = subprocess.run(['adb', 'devices'], capture_output=True, text=True, timeout=10)
        if result.returncode == 0 and 'device' in result.stdout:
            print("✅ ADB connection successful")
            return True
        else:
            print("❌ ADB connection failed")
            print(f"Output: {result.stdout}")
            print(f"Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ ADB test failed: {e}")
        return False

def test_required_packages():
    """Test if required packages are installed"""
    print("🔍 Testing required packages...")
    
    required_packages = ['requests', 'PIL']
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'PIL':
                import PIL
            else:
                __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is missing")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n📦 Install missing packages with:")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    
    return True

def test_targets_file():
    """Test if targets.txt exists and has content"""
    print("🔍 Testing targets file...")
    
    if not os.path.exists('targets.txt'):
        print("❌ targets.txt not found")
        print("📝 Create targets.txt with app package names, one per line")
        return False
    
    with open('targets.txt', 'r') as f:
        targets = [line.strip() for line in f.readlines() if line.strip() and not line.strip().startswith('#')]
    
    if not targets:
        print("❌ No targets found in targets.txt")
        print("📝 Add app package names to targets.txt")
        return False
    
    print(f"✅ Found {len(targets)} targets: {', '.join(targets)}")
    return True

def test_screenshots_directory():
    """Test if screenshots directory exists or can be created"""
    print("🔍 Testing screenshots directory...")
    
    try:
        os.makedirs('screenshots', exist_ok=True)
        print("✅ Screenshots directory ready")
        return True
    except Exception as e:
        print(f"❌ Cannot create screenshots directory: {e}")
        return False

def main():
    print("🧪 Enhanced AI Agent Test Suite")
    print("=" * 40)
    
    tests = [
        test_adb_connection,
        test_required_packages,
        test_targets_file,
        test_screenshots_directory
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 40)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Ready to run Enhanced AI Agent")
        print("\n🚀 Run one of these commands:")
        print("  python3 simple_enhanced_agent.py  # Simple version (no API key)")
        print("  python3 enhanced_ai_agent.py     # Enhanced version (needs API key)")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()

