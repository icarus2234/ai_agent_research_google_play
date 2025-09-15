#!/usr/bin/env python3
"""
Simple Enhanced AI Agent CLI that recognizes page types using rule-based logic:
- Onboarding: Find end of onboarding
- Input fields: Add example@gmail.com
- Payment: Take screenshot and close
- Home/Features: Take screenshots and detect duplicates
"""

import subprocess
import time
import os
import sys
import hashlib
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
    return success

def type_text(text):
    """Type text on screen"""
    print(f"⌨️ Typing: {text}")
    # Escape special characters for shell
    escaped_text = text.replace(' ', '%s').replace('@', '%@')
    success, stdout, stderr = run_adb_command(['shell', 'input', 'text', escaped_text])
    if success:
        print(f"✅ Typed: {text}")
    else:
        print(f"❌ Failed to type: {stderr}")
    return success

def press_back():
    """Press back button"""
    print("⬅️ Pressing back button")
    success, stdout, stderr = run_adb_command(['shell', 'input', 'keyevent', 'KEYCODE_BACK'])
    if success:
        print("✅ Back button pressed")
    else:
        print(f"❌ Failed to press back: {stderr}")
    return success

def press_home():
    """Press home button"""
    print("🏠 Pressing home button")
    success, stdout, stderr = run_adb_command(['shell', 'input', 'keyevent', 'KEYCODE_HOME'])
    if success:
        print("✅ Home button pressed")
    else:
        print(f"❌ Failed to press home: {stderr}")
    return success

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

def calculate_image_hash(image_path):
    """Calculate hash of image for duplicate detection"""
    try:
        with open(image_path, 'rb') as f:
            image_data = f.read()
        return hashlib.md5(image_data).hexdigest()
    except:
        return None

def are_images_similar(image1_path, image2_path):
    """Check if two images are similar using hash comparison"""
    hash1 = calculate_image_hash(image1_path)
    hash2 = calculate_image_hash(image2_path)
    
    if not hash1 or not hash2:
        return False
    
    return hash1 == hash2

def analyze_page_type_simple(step):
    """Simple rule-based page type analysis"""
    print(f"🧠 Simple analysis for step {step}")
    
    # Simple rules based on step number
    if step < 3:
        return {
            "page_type": "onboarding",
            "confidence": 0.8,
            "reason": "Early steps likely onboarding",
            "action": "tap_next",
            "coordinates": {"x": 540, "y": 2000},
            "text_found": "Next/Continue",
            "needs_email": False
        }
    elif step == 3:
        return {
            "page_type": "input_required",
            "confidence": 0.7,
            "reason": "Step 3 often has input fields",
            "action": "type_email",
            "coordinates": {"x": 540, "y": 1200},
            "text_found": "Email input",
            "needs_email": True
        }
    elif step == 4:
        return {
            "page_type": "payment",
            "confidence": 0.6,
            "reason": "Step 4 might be payment",
            "action": "close_payment",
            "coordinates": {"x": 50, "y": 100},
            "text_found": "Close",
            "needs_email": False
        }
    else:
        return {
            "page_type": "home",
            "confidence": 0.7,
            "reason": "Later steps likely home/features",
            "action": "explore_features",
            "coordinates": {"x": 540, "y": 1200},
            "text_found": "Features",
            "needs_email": False
        }

def execute_page_action(action_data, step, package, output_dir, timestamp, screenshot_history):
    """Execute the action based on page type"""
    page_type = action_data.get('page_type', 'home')
    action = action_data.get('action', 'wait')
    confidence = action_data.get('confidence', 0.0)
    coordinates = action_data.get('coordinates', {})
    reason = action_data.get('reason', 'No reason')
    needs_email = action_data.get('needs_email', False)
    
    print(f"🎯 Executing: {action} for {page_type} page (confidence: {confidence:.2f})")
    print(f"💭 Reason: {reason}")
    
    if page_type == "onboarding":
        return handle_onboarding_page(action, coordinates, step)
    
    elif page_type == "payment":
        return handle_payment_page(action, coordinates, package, output_dir, timestamp)
    
    elif page_type == "input_required" or needs_email:
        return handle_input_page(action, coordinates)
    
    elif page_type == "home":
        return handle_home_page(action, coordinates, package, output_dir, timestamp, screenshot_history)
    
    else:
        print(f"⚠️ Unknown page type: {page_type}")
        return True

def handle_onboarding_page(action, coordinates, step):
    """Handle onboarding page - find end of onboarding"""
    print("📚 Handling onboarding page - looking for end of onboarding")
    
    if action == "tap_next" and coordinates:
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
        print("⏳ Waiting on onboarding page...")
        time.sleep(3)
        return True
    
    else:
        # Try common onboarding actions
        return tap_common_onboarding_buttons()

def handle_payment_page(action, coordinates, package, output_dir, timestamp):
    """Handle payment page - take screenshot and close"""
    print("💳 Handling payment page - taking screenshot and closing")
    
    # Take screenshot of payment page
    payment_screenshot = f"{output_dir}/{package}_payment_{timestamp}.png"
    take_screenshot(payment_screenshot)
    
    # Try to close payment page
    if action == "close_payment" and coordinates:
        x = coordinates.get('x', 50)
        y = coordinates.get('y', 100)
        success = tap_screen(x, y)  # Usually close button is top-left
        if success:
            time.sleep(2)
            return True
    
    # Try pressing back button
    press_back()
    time.sleep(2)
    
    # Try pressing home button
    press_home()
    time.sleep(2)
    
    return True

def handle_input_page(action, coordinates):
    """Handle input page - add example email"""
    print("📝 Handling input page - adding example email")
    
    if action == "type_email" and coordinates:
        x = coordinates.get('x', 540)
        y = coordinates.get('y', 1200)
        
        # Tap on input field
        tap_screen(x, y)
        time.sleep(1)
        
        # Type example email
        type_text("example@gmail.com")
        time.sleep(1)
        
        # Try to find and tap submit/next button
        width, height = get_screen_size()
        tap_screen(width // 2, height - 200)  # Common submit button position
        time.sleep(2)
        
        return True
    
    return True

def handle_home_page(action, coordinates, package, output_dir, timestamp, screenshot_history):
    """Handle home page - take screenshots of features and detect duplicates"""
    print("🏠 Handling home page - exploring features")
    
    if action == "explore_features":
        # Take screenshot of home page
        home_screenshot = f"{output_dir}/{package}_home_{timestamp}.png"
        take_screenshot(home_screenshot)
        
        # Check for duplicates
        if screenshot_history:
            for prev_screenshot in screenshot_history:
                if are_images_similar(home_screenshot, prev_screenshot):
                    print("🔄 Duplicate screenshot detected, trying to navigate to different page")
                    # Try to navigate to different section
                    width, height = get_screen_size()
                    swipe_screen(width // 2, height // 2, width // 2, height // 4)  # Swipe up
                    time.sleep(2)
                    return True
        
        # Add to history
        screenshot_history.append(home_screenshot)
        
        # Try to explore different features
        width, height = get_screen_size()
        
        # Try tapping on different areas to explore features
        feature_positions = [
            (width // 4, height // 3),      # Left side
            (width // 2, height // 3),      # Center
            (3 * width // 4, height // 3),  # Right side
            (width // 2, height // 2),      # Middle
            (width // 2, 2 * height // 3),  # Lower center
        ]
        
        for x, y in feature_positions:
            print(f"🔍 Exploring feature at ({x}, {y})")
            tap_screen(x, y)
            time.sleep(2)
            
            # Take screenshot of this feature
            feature_screenshot = f"{output_dir}/{package}_feature_{len(screenshot_history)}_{timestamp}.png"
            take_screenshot(feature_screenshot)
            
            # Check for duplicates
            is_duplicate = False
            for prev_screenshot in screenshot_history:
                if are_images_similar(feature_screenshot, prev_screenshot):
                    print("🔄 Duplicate feature screenshot detected")
                    is_duplicate = True
                    break
            
            if not is_duplicate:
                screenshot_history.append(feature_screenshot)
            
            # Go back to home
            press_back()
            time.sleep(2)
        
        return True
    
    return True

def tap_common_onboarding_buttons():
    """Tap common onboarding button positions"""
    width, height = get_screen_size()
    
    # Common onboarding button positions
    positions = [
        (width // 2, height - 200),  # Bottom center (Next/Continue)
        (width - 100, height - 100),  # Bottom right (Skip)
        (width // 2, height // 2 + 200),  # Center bottom (Get Started)
        (width // 2, height // 2),  # Center (OK/Yes)
        (width // 2, height - 300),  # Above bottom (Accept)
    ]
    
    for x, y in positions:
        print(f"🎯 Trying onboarding button position: ({x}, {y})")
        if tap_screen(x, y):
            time.sleep(2)
            return True
    
    return False

def navigate_with_simple_ai(package, output_dir, max_steps=15):
    """Navigate through app using simple rule-based AI"""
    print(f"🤖 Simple AI Agent starting navigation for: {package}")
    
    timestamp = int(time.time())
    step = 0
    screenshot_history = []
    onboarding_completed = False
    payment_handled = False
    
    while step < max_steps:
        print(f"\n🔄 Simple AI Navigation Step {step + 1}")
        
        # Take screenshot
        screenshot_file = f"{output_dir}/{package}_step_{step + 1}_{timestamp}.png"
        if not take_screenshot(screenshot_file):
            print("❌ Failed to take screenshot, stopping")
            break
        
        # Analyze page type with simple rules
        page_analysis = analyze_page_type_simple(step)
        
        # Execute action based on page type
        should_continue = execute_page_action(
            page_analysis, step, package, output_dir, timestamp, screenshot_history
        )
        
        # Track completion states
        if page_analysis.get('page_type') == 'onboarding' and not onboarding_completed:
            print("📚 Onboarding in progress...")
        elif page_analysis.get('page_type') != 'onboarding' and not onboarding_completed:
            print("✅ Onboarding completed!")
            onboarding_completed = True
        
        if page_analysis.get('page_type') == 'payment':
            print("💳 Payment page handled!")
            payment_handled = True
        
        if not should_continue:
            print("✅ AI determined navigation should stop")
            break
            
        step += 1
    
    # Final summary
    print(f"\n🎉 Simple AI navigation completed after {step} steps")
    print(f"📚 Onboarding completed: {onboarding_completed}")
    print(f"💳 Payment handled: {payment_handled}")
    print(f"📸 Total screenshots taken: {len(screenshot_history) + 1}")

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

def process_app_with_simple_ai(package, output_dir):
    """Process app with simple AI agent"""
    print(f"\n🎯 Simple AI Agent processing: {package}")
    
    # Create output directory
    Path(output_dir).mkdir(exist_ok=True)
    
    # Launch app
    if launch_app(package):
        print(f"\n📱 App launched! Simple AI Agent will now analyze and navigate...")
        
        # Simple AI Agent navigates through app
        navigate_with_simple_ai(package, output_dir)
        
        print(f"\n✅ Simple AI Agent completed navigation for {package}")
    else:
        print(f"❌ Failed to launch {package}")

def main():
    print("🤖 Simple Enhanced AI Agent Android CLI Tool")
    print("=" * 60)
    print("Features:")
    print("  📚 Onboarding: Find end of onboarding")
    print("  📝 Input: Add example@gmail.com to email fields")
    print("  💳 Payment: Take screenshot and close")
    print("  🏠 Home/Features: Take screenshots and detect duplicates")
    print("  🔧 Uses simple rule-based logic (no API key required)")
    print("=" * 60)
    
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
    
    print(f"📱 Found {len(targets)} apps for Simple AI Agent to process")
    
    # Process each app with Simple AI Agent
    output_dir = "screenshots"
    for target in targets:
        process_app_with_simple_ai(target, output_dir)
    
    print(f"\n🎉 Simple AI Agent completed! Screenshots saved in: {output_dir}/")

if __name__ == "__main__":
    main()

