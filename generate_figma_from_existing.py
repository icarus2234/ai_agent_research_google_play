#!/usr/bin/env python3
"""
Generate Figma files from existing screenshots
"""

import os
import sys
from pathlib import Path

def main():
    print("🎨 Figma Generator from Existing Screenshots")
    print("=" * 50)
    
    # Check if screenshots exist
    screenshots_dir = "screenshots"
    if not os.path.exists(screenshots_dir) or not os.listdir(screenshots_dir):
        print("❌ No screenshots found in screenshots/ directory")
        print("💡 First run one of these to generate screenshots:")
        print("   python3 simple_enhanced_agent.py")
        print("   python3 enhanced_ai_agent.py")
        print("   python3 real_ai_agent.py")
        return
    
    print("✅ Screenshots found! Generating Figma files...")
    
    # Import and run the figma importer
    try:
        from figma_importer import main as figma_main
        figma_main()
    except ImportError:
        print("❌ figma_importer.py not found")
        print("💡 Make sure all required files are present")
    except Exception as e:
        print(f"❌ Error generating Figma files: {e}")

if __name__ == "__main__":
    main()
