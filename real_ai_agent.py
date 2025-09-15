#!/usr/bin/env python3
"""
Real AI Agent using computer vision and ML to understand screen content
"""

import subprocess
import time
import os
import sys
import json
import base64
import requests
from pathlib import Path

def find_adb():
    """Find ADB executable"""
    possible_paths = [
        'adb',  # In PATH
        '~/Library/Android/sdk/platform-tools/adb',
        '~/Android/Sdk/platform-tools/adb',
        '/usr/local/bin/adb',
        '/opt/homebrew/bin/adb'
    ]
    
    for path in possible_paths:
        expanded_path = os.path.expanduser(path)
        if os.path.exists(expanded_path):
            return expanded_path
    
    return None

def run_adb_command(cmd):
    """Run ADB command and return result"""
    adb_path = find_adb()
    if not adb_path:
        return False, "", "ADB not found"
    
    try:
        result = subprocess.run([adb_path] + cmd, capture_output=True, text=True, timeout=30)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def take_screenshot(filename):
    """Take a screenshot"""
    print(f"📸 Taking screenshot: {filename}")
    
    # Take screenshot on device
    success, stdout, stderr = run_adb_command(['shell', 'screencap', '-p', '/sdcard/screenshot.png'])
    if not success:
        print(f"❌ Failed to take screenshot: {stderr}")
        return False
    
    # Pull screenshot to local machine
    success, stdout, stderr = run_adb_command(['pull', '/sdcard/screenshot.png', filename])
    if success:
        print(f"✅ Screenshot saved: {filename}")
        return True
    else:
        print(f"❌ Failed to save screenshot: {stderr}")
        return False

def tap_screen(x, y):
    """Tap at specific coordinates"""
    success, stdout, stderr = run_adb_command(['shell', 'input', 'tap', str(x), str(y)])
    if success:
        print(f"👆 Tapped at ({x}, {y})")
    else:
        print(f"❌ Failed to tap: {stderr}")
    return success

def swipe_screen(x1, y1, x2, y2, duration=300):
    """Swipe from one point to another"""
    success, stdout, stderr = run_adb_command(['shell', 'input', 'swipe', str(x1), str(y1), str(x2), str(y2), str(duration)])
    if success:
        print(f"👆 Swiped from ({x1}, {y1}) to ({x2}, {y2})")
    else:
        print(f"❌ Failed to swipe: {stderr}")
    return False

def get_screen_size():
    """Get device screen size"""
    success, stdout, stderr = run_adb_command(['shell', 'wm', 'size'])
    if success:
        for line in stdout.split('\n'):
            if 'Physical size:' in line:
                size_part = line.split(':')[1].strip()
                width, height = map(int, size_part.split('x'))
                return width, height
    return 1080, 2400  # Default fallback

def analyze_screen_with_ai(image_path):
    """Use AI to analyze screen content and suggest actions"""
    print(f"🧠 AI analyzing screen: {image_path}")
    
    try:
        # Read image and encode as base64
        with open(image_path, 'rb') as f:
            image_data = f.read()
        
        image_base64 = base64.b64encode(image_data).decode('utf-8')
        
        # Use OpenAI Vision API to analyze the screen
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            print("❌ OPENAI_API_KEY not set. Using fallback analysis.")
            return fallback_screen_analysis(image_path)
        
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            "model": "gpt-4o",  # Updated model name
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """Analyze this mobile app screen and suggest the next action. Look for:
1. Buttons that say "Next", "Continue", "Get Started", "Skip", "Allow", "Accept", "OK", "Yes", "No"
2. Navigation elements like arrows, dots, or swipe indicators
3. Text fields that need input
4. Onboarding progress indicators
5. Any interactive elements

Respond with a JSON object like:
{
    "action": "tap" | "swipe_left" | "swipe_right" | "wait" | "finish",
    "confidence": 0.0-1.0,
    "reason": "explanation of why this action was chosen",
    "coordinates": {"x": 540, "y": 1200} (if action is tap),
    "text_found": "button text that was detected"
}"""
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{image_base64}"
                            }
                        }
                    ]
                }
            ],
            "max_tokens": 500
        }
        
        response = requests.post('https://api.openai.com/v1/chat/completions', 
                               headers=headers, json=payload, timeout=30)
        
        print(f"🔍 API Response Status: {response.status_code}")
        if response.status_code != 200:
            print(f"🔍 API Response Body: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            ai_response = result['choices'][0]['message']['content']
            
            # Try to parse JSON response
            try:
                ai_data = json.loads(ai_response)
                print(f"🤖 AI Decision: {ai_data.get('action', 'unknown')}")
                print(f"💭 Reason: {ai_data.get('reason', 'No reason provided')}")
                print(f"🎯 Confidence: {ai_data.get('confidence', 0.0)}")
                return ai_data
            except json.JSONDecodeError:
                print(f"⚠️ Could not parse AI response as JSON: {ai_response}")
                return fallback_screen_analysis(image_path)
        else:
            print(f"❌ AI API error: {response}")
            return fallback_screen_analysis(image_path)
            
    except Exception as e:
        print(f"❌ AI analysis error: {e}")
        return fallback_screen_analysis(image_path)

def fallback_screen_analysis(image_path):
    """Fallback analysis when AI is not available"""
    print("🔄 Using fallback screen analysis...")
    
    # Simple fallback logic
    return {
        "action": "tap",
        "confidence": 0.5,
        "reason": "Fallback: trying common button position",
        "coordinates": {"x": 540, "y": 2000},
        "text_found": "unknown"
    }

def execute_ai_action(action_data, step):
    """Execute the action suggested by AI"""
    action = action_data.get('action', 'wait')
    confidence = action_data.get('confidence', 0.0)
    coordinates = action_data.get('coordinates', {})
    reason = action_data.get('reason', 'No reason')
    
    print(f"🎯 Executing: {action} (confidence: {confidence:.2f})")
    print(f"💭 Reason: {reason}")
    
    if action == "tap" and coordinates:
        x = coordinates.get('x', 540)
        y = coordinates.get('y', 2000)
        success = tap_screen(x, y)
        if success:
            time.sleep(2)
        return success
        
    elif action == "swipe_left":
        width, height = get_screen_size()
        success = swipe_screen(width - 100, height // 2, 100, height // 2)
        if success:
            time.sleep(2)
        return success
        
    elif action == "swipe_right":
        width, height = get_screen_size()
        success = swipe_screen(100, height // 2, width - 100, height // 2)
        if success:
            time.sleep(2)
        return success
        
    elif action == "wait":
        print("⏳ Waiting and observing...")
        time.sleep(3)
        return True
        
    elif action == "finish":
        print("✅ AI determined onboarding is complete")
        return False  # Signal to stop
        
    else:
        print(f"⚠️ Unknown action: {action}")
        return True

def navigate_with_real_ai(package, output_dir, max_steps=15):
    """Navigate through onboarding using real AI"""
    print(f"🤖 Real AI Agent starting navigation for: {package}")
    
    timestamp = int(time.time())
    step = 0
    
    while step < max_steps:
        print(f"\n🔄 AI Navigation Step {step + 1}")
        
        # Take screenshot
        screenshot_file = f"{output_dir}/{package}_ai_step_{step + 1}_{timestamp}.png"
        if not take_screenshot(screenshot_file):
            print("❌ Failed to take screenshot, stopping")
            break
        
        # Analyze screen with AI
        ai_decision = analyze_screen_with_ai(screenshot_file)
        
        # Execute AI decision
        should_continue = execute_ai_action(ai_decision, step)
        
        if not should_continue:
            print("✅ AI determined navigation should stop")
            break
            
        step += 1
    
    # Final screenshot
    final_screenshot = f"{output_dir}/{package}_ai_final_{timestamp}.png"
    take_screenshot(final_screenshot)
    print(f"🎉 AI navigation completed after {step} steps")

def launch_app(package):
    """Launch app by package name"""
    print(f"🚀 Launching app: {package}")
    
    # Check if app is installed
    success, stdout, stderr = run_adb_command(['shell', 'pm', 'list', 'packages', package])
    if not success or package not in stdout:
        print(f"❌ App {package} is not installed")
        return False
    
    print(f"✅ App {package} is installed")
    
    # Launch using monkey
    success, stdout, stderr = run_adb_command(['shell', 'monkey', '-p', package, '-c', 'android.intent.category.LAUNCHER', '1'])
    if success:
        print(f"✅ Successfully launched: {package}")
        time.sleep(5)  # Wait for app to load
        return True
    else:
        print(f"❌ Failed to launch: {package} - {stderr}")
        return False

def process_app_with_real_ai(package, output_dir):
    """Process app with real AI agent"""
    print(f"\n🎯 Real AI Agent processing: {package}")
    
    # Create output directory
    Path(output_dir).mkdir(exist_ok=True)
    
    # Launch app
    if launch_app(package):
        print(f"\n📱 App launched! Real AI Agent will now analyze and navigate...")
        
        # AI Agent navigates through onboarding
        navigate_with_real_ai(package, output_dir)
        
        print(f"\n✅ Real AI Agent completed navigation for {package}")
    else:
        print(f"❌ Failed to launch {package}")

def main():
    print("🤖 Real AI Agent Android CLI Tool")
    print("=" * 50)
    
    # Check for OpenAI API key
    if not os.getenv('OPENAI_API_KEY'):
        print("⚠️  OPENAI_API_KEY not set. Will use fallback analysis.")
        print("   To use real AI, set: export OPENAI_API_KEY='your-key-here'")
        print("   Get your key from: https://platform.openai.com/api-keys")
        print()
    
    # Check device
    success, stdout, stderr = run_adb_command(['devices'])
    if not success or 'device' not in stdout:
        print("❌ No Android device found")
        sys.exit(1)
    
    print("✅ Android device detected")
    
    # Read targets
    targets_file = "targets.txt"
    if not os.path.exists(targets_file):
        print(f"❌ Targets file not found: {targets_file}")
        sys.exit(1)
    
    with open(targets_file, 'r') as f:
        targets = [line.strip() for line in f.readlines() if line.strip() and not line.strip().startswith('#')]
    
    if not targets:
        print("❌ No targets found in targets.txt")
        sys.exit(1)
    
    print(f"📱 Found {len(targets)} apps for Real AI Agent to process")
    
    # Process each app with Real AI Agent
    output_dir = "screenshots"
    for target in targets:
        process_app_with_real_ai(target, output_dir)
    
    print(f"\n🎉 Real AI Agent completed! Screenshots saved in: {output_dir}/")

if __name__ == "__main__":
    main()
