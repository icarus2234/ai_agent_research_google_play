#!/usr/bin/env python3
"""
Enhanced AI Agent CLI that recognizes page types and handles them accordingly:
- Onboarding: Find end of onboarding
- Input fields: Add example@gmail.com
- Payment: Take screenshot and close
- Home/Features: Take screenshots and detect duplicates
"""

import subprocess
import time
import os
import sys
import json
import base64
import requests
import hashlib
from pathlib import Path
from PIL import Image
import io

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

def validate_coordinates(x, y, width, height):
    """Validate and clamp coordinates to screen bounds"""
    # Clamp coordinates to screen bounds
    x = max(0, min(x, width - 1))
    y = max(0, min(y, height - 1))
    
    print(f"📍 Validated coordinates: ({x}, {y}) for screen {width}x{height}")
    return x, y

def calculate_image_hash(image_path):
    """Calculate hash of image for duplicate detection"""
    try:
        with open(image_path, 'rb') as f:
            image_data = f.read()
        return hashlib.md5(image_data).hexdigest()
    except:
        return None

def are_images_similar(image1_path, image2_path, threshold=0.95):
    """Check if two images are similar using hash comparison"""
    hash1 = calculate_image_hash(image1_path)
    hash2 = calculate_image_hash(image2_path)
    
    if not hash1 or not hash2:
        return False
    
    return hash1 == hash2

def analyze_page_type_with_ai(image_path, screenshot_count=0, page_type_counts=None):
    """Use AI to analyze page type and suggest actions with enhanced navigation detection"""
    print(f"🧠 AI analyzing page type: {image_path}")
    
    if page_type_counts is None:
        page_type_counts = {"onboarding": 0, "home": 0, "payment": 0, "input_required": 0}
    
    # Get actual screen size for coordinate validation
    width, height = get_screen_size()
    print(f"📱 Screen resolution: {width}x{height}")
    
    try:
        # Read image and encode as base64
        with open(image_path, 'rb') as f:
            image_data = f.read()
        
        image_base64 = base64.b64encode(image_data).decode('utf-8')
        
        # Use OpenAI Vision API to analyze the screen
        api_key = 'test'
        if not api_key:
            print("❌ OPENAI_API_KEY not set. Using fallback analysis.")
            return fallback_page_analysis()
        
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            "model": "gpt-4.1",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": f"""Analyze this mobile app screen and determine the page type with enhanced navigation detection. Current screenshot count: {screenshot_count}

SCREEN RESOLUTION: {width}x{height}
IMPORTANT: All coordinates must be within this screen resolution range (0-{width} for X, 0-{height} for Y)

SCREENSHOT LIMITS:
- Onboarding: Maximum 20 screenshots
- Home/Features: Maximum 10 screenshots  
- Payment: Maximum 2 screenshots
- Input fields: No limit

DETECTION PRIORITIES:

1. ONBOARDING indicators (max 20 screenshots):
   - "Welcome", "Get Started", "Next", "Skip", "Continue", "Let's Go", "Start", "Begin"
   - Progress dots, indicators, or step counters
   - Tutorial/guide content, tooltips, overlays
   - First-time user experience elements
   - "Skip", "Already have an account", "Sign In", "Login" buttons
   - Arrow buttons, swipe indicators, "Tap to continue" prompts
   - "Allow", "Enable", "Grant permission" buttons
   - "Not now", "Maybe later", "Decline" options

2. PAYMENT indicators (max 2 screenshots):
   - "Pay", "Subscribe", "Purchase", "Buy", "Upgrade", "Premium"
   - Price information: $, €, £, ¥, currency symbols, numbers with decimal points
   - Payment methods: credit card icons, PayPal, Apple Pay, Google Pay
   - Billing information, subscription plans, pricing tiers
   - "X", "✕", "×", "Close", "Cancel" buttons to exit payment
   - Price displays: "Free", "Trial", "Monthly", "Yearly", "One-time"

3. HOME/FEATURES indicators (max 10 screenshots):
   - Main navigation bars (top/bottom)
   - Tab bars, menu items, icons
   - Feature buttons, app functionality
   - Dashboard, main content area
   - User profile, settings access

4. INPUT FIELDS:
   - Email input fields, text inputs
   - Forms requiring user data
   - Login/signup forms

NAVIGATION DETECTION:
- Look for bottom navigation bar with 3-5 icons
- Identify clickable icons: Home, Search, Profile, Settings, Menu, etc.
- Detect tab bars, hamburger menus, back buttons
- Find "Skip", "Next", "Continue" buttons
- Look for close buttons (X, ✕, ×) especially on payment screens
- Detect price information and payment-related content

ONBOARDING BUTTON DETECTION:
- Look for clickable buttons: "Next", "Skip", "Continue", "Get Started", "Allow", "Not now"
- Identify button CENTER positions and provide precise X,Y coordinates for the CENTER of the button
- Detect progress indicators and navigation elements
- Find "Skip" or "Already have an account" options to bypass onboarding
- Look for permission dialogs and their action buttons
- IMPORTANT: Provide coordinates for the CENTER of the button, not the edge
- COORDINATE RANGE: X must be 0-{width}, Y must be 0-{height}

PAYMENT PAGE EXIT STRATEGY:
- Look for "X", "✕", "×" close icons (usually top-right or top-left)
- Find "Close", "Cancel", "Back" buttons
- Detect "Skip", "Maybe Later", "Not Now" options
- Look for "Already have an account?" or "Sign in" links

CURRENT COUNTS: {page_type_counts}

Respond with a JSON object like:
{{
    "page_type": "onboarding" | "payment" | "home" | "input_required",
    "confidence": 0.0-1.0,
    "reason": "detailed explanation of classification",
    "action": "tap" | "swipe_left" | "swipe_right" | "type_email" | "close_payment" | "explore_features" | "tap_bottom_nav" | "wait" | "stop_screenshots" | "find_close_icon" | "tap_onboarding_button",
    "coordinates": {{"x": 540, "y": 1200}} (if action is tap or tap_onboarding_button - CENTER of button, X: 0-{width}, Y: 0-{height}),
    "bottom_nav_icon": "home" | "search" | "profile" | "settings" | "menu" | "discover" (if action is tap_bottom_nav),
    "text_found": "button text that was detected",
    "button_type": "next" | "skip" | "continue" | "get_started" | "allow" | "not_now" | "sign_in" | "login" (if onboarding button detected),
    "needs_email": true/false (if input_required page type),
    "should_take_screenshot": true/false (based on limits and content),
    "navigation_elements": ["bottom_nav", "top_nav", "hamburger_menu", "back_button", "close_button"],
    "price_detected": true/false (if payment page with price information),
    "close_button_found": true/false (if close/cancel button detected),
    "onboarding_button_found": true/false (if clickable onboarding button detected)
}}"""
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
            "max_tokens": 800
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
                print(f"🤖 AI Page Type: {ai_data.get('page_type', 'unknown')}")
                print(f"💭 Reason: {ai_data.get('reason', 'No reason provided')}")
                print(f"🎯 Confidence: {ai_data.get('confidence', 0.0)}")
                return ai_data
            except json.JSONDecodeError:
                print(f"⚠️ Could not parse AI response as JSON: {ai_response}")
                return fallback_page_analysis()
        else:
            print(f"❌ AI API error: {response}")
            return fallback_page_analysis()
            
    except Exception as e:
        print(f"❌ AI analysis error: {e}")
        return fallback_page_analysis()

def fallback_page_analysis():
    """Fallback analysis when AI is not available"""
    print("🔄 Using fallback page analysis...")
    
    return {
        "page_type": "home",
        "confidence": 0.3,
        "reason": "Fallback: assuming home page",
        "action": "explore_features",
        "coordinates": {"x": 540, "y": 1200},
        "text_found": "unknown",
        "needs_email": False
    }

def execute_page_action(action_data, step, package, output_dir, timestamp, screenshot_history, page_type_counts):
    """Execute the action based on page type with enhanced navigation"""
    page_type = action_data.get('page_type', 'home')
    action = action_data.get('action', 'wait')
    confidence = action_data.get('confidence', 0.0)
    coordinates = action_data.get('coordinates', {})
    reason = action_data.get('reason', 'No reason')
    needs_email = action_data.get('needs_email', False)
    should_take_screenshot = action_data.get('should_take_screenshot', True)
    bottom_nav_icon = action_data.get('bottom_nav_icon', '')
    navigation_elements = action_data.get('navigation_elements', [])
    
    print(f"🎯 Executing: {action} for {page_type} page (confidence: {confidence:.2f})")
    print(f"💭 Reason: {reason}")
    print(f"📸 Should take screenshot: {should_take_screenshot}")
    
    # Check screenshot limits
    if not should_take_screenshot:
        print(f"⏸️ Skipping screenshot due to limits or content analysis")
        return True
    
    # Handle bottom navigation bar clicking
    if action == "tap_bottom_nav" and bottom_nav_icon:
        return handle_bottom_navigation(bottom_nav_icon, page_type, package, output_dir, timestamp, screenshot_history)
    
    # Handle onboarding button clicking
    if action == "tap_onboarding_button" and coordinates:
        return handle_onboarding_button_click(coordinates, page_type, package, output_dir, timestamp, screenshot_history, page_type_counts)
    
    # Handle close icon finding for payment pages
    if action == "find_close_icon":
        return find_and_click_close_icon()
    
    # Handle stop screenshots action
    if action == "stop_screenshots":
        print(f"🛑 AI determined to stop taking screenshots for {page_type}")
        return False
    
    if page_type == "onboarding":
        return handle_onboarding_page(action, coordinates, step, package, output_dir, timestamp, screenshot_history, page_type_counts)
    
    elif page_type == "payment":
        return handle_payment_page(action, coordinates, package, output_dir, timestamp, screenshot_history, page_type_counts)
    
    elif page_type == "input_required" or needs_email:
        return handle_input_page(action, coordinates, package, output_dir, timestamp, screenshot_history)
    
    elif page_type == "home":
        return handle_home_page(action, coordinates, package, output_dir, timestamp, screenshot_history, page_type_counts)
    
    else:
        print(f"⚠️ Unknown page type: {page_type}")
        return True

def handle_onboarding_button_click(coordinates, page_type, package, output_dir, timestamp, screenshot_history, page_type_counts):
    """Handle clicking on onboarding buttons with AI-detected coordinates"""
    print(f"🎯 Handling onboarding button click")
    
    # Check screenshot limit for onboarding (max 20)
    if page_type_counts.get("onboarding", 0) >= 20:
        print("🛑 Onboarding screenshot limit reached (20)")
        return False
    
    # Get screen size for validation
    width, height = get_screen_size()
    
    x = coordinates.get('x', 540)
    y = coordinates.get('y', 2000)
    
    # Validate and clamp coordinates to screen bounds
    validated_x, validated_y = validate_coordinates(x, y, width, height)
    
    print(f"🎯 Clicking onboarding button at validated coordinates: ({validated_x}, {validated_y})")
    
    # Take screenshot before clicking
    onboarding_screenshot = f"{output_dir}/{package}_onboarding_{page_type_counts.get('onboarding', 0)}_{timestamp}.png"
    if take_screenshot(onboarding_screenshot):
        screenshot_history.append(onboarding_screenshot)
        page_type_counts["onboarding"] = page_type_counts.get("onboarding", 0) + 1
    
    # Click the button at validated coordinates
    success = tap_screen(validated_x, validated_y)
    if success:
        print("✅ Onboarding button clicked successfully")
        time.sleep(3)  # Wait for navigation
        return True
    else:
        print("❌ Failed to click onboarding button, trying fallback positions")
        return try_onboarding_fallback_buttons()

def try_onboarding_fallback_buttons():
    """Try common onboarding button positions as fallback"""
    print("🔄 Trying fallback onboarding button positions")
    
    width, height = get_screen_size()
    
    # Common onboarding button positions
    fallback_positions = [
        (width // 2, height - 200),      # Bottom center (Next/Continue)
        (width - 100, height - 100),     # Bottom right (Skip)
        (width // 2, height // 2 + 200), # Center bottom (Get Started)
        (width // 2, height // 2),       # Center (OK/Yes)
        (width // 2, height - 300),      # Above bottom (Accept)
        (width - 50, height - 150),      # Bottom right area (Skip)
        (50, height - 150),              # Bottom left area (Back)
    ]
    
    for x, y in fallback_positions:
        print(f"🎯 Trying fallback onboarding button centered position: ({x}, {y})")
        if tap_screen(x, y):
            time.sleep(3)
            return True
    
    return False

def handle_bottom_navigation(icon_type, page_type, package, output_dir, timestamp, screenshot_history):
    """Handle bottom navigation bar clicking"""
    print(f"🔽 Handling bottom navigation: {icon_type}")
    
    width, height = get_screen_size()
    
    # Common bottom navigation positions (assuming 5-icon layout)
    icon_positions = {
        "home": (width // 6, height - 100),
        "search": (2 * width // 6, height - 100),
        "discover": (3 * width // 6, height - 100),
        "profile": (4 * width // 6, height - 100),
        "settings": (5 * width // 6, height - 100),
        "menu": (width - 50, height - 100)
    }
    
    # Try different bottom nav layouts
    if icon_type in icon_positions:
        x, y = icon_positions[icon_type]
        print(f"🎯 Clicking {icon_type} icon at centered position: ({x}, {y})")
        success = tap_screen(x, y)
        if success:
            time.sleep(3)  # Wait for navigation
            
            # Take screenshot of new page
            nav_screenshot = f"{output_dir}/{package}_nav_{icon_type}_{timestamp}.png"
            if take_screenshot(nav_screenshot):
                screenshot_history.append(nav_screenshot)
            
            return True
    else:
        # Try common bottom nav positions
        bottom_positions = [
            (width // 5, height - 100),      # 5-icon layout
            (2 * width // 5, height - 100),
            (3 * width // 5, height - 100),
            (4 * width // 5, height - 100),
            (width // 4, height - 100),      # 4-icon layout
            (2 * width // 4, height - 100),
            (3 * width // 4, height - 100),
        ]
        
        for x, y in bottom_positions:
            print(f"🎯 Trying bottom nav centered position: ({x}, {y})")
            if tap_screen(x, y):
                time.sleep(3)
                nav_screenshot = f"{output_dir}/{package}_nav_bottom_{timestamp}.png"
                if take_screenshot(nav_screenshot):
                    screenshot_history.append(nav_screenshot)
                return True
    
    return False

def handle_onboarding_page(action, coordinates, step, package, output_dir, timestamp, screenshot_history, page_type_counts):
    """Handle onboarding page - find end of onboarding with screenshot limits"""
    print("📚 Handling onboarding page - looking for end of onboarding")
    
    # Check screenshot limit for onboarding (max 20)
    if page_type_counts.get("onboarding", 0) >= 20:
        print("🛑 Onboarding screenshot limit reached (20)")
        return False
    
    # Take screenshot of onboarding page
    onboarding_screenshot = f"{output_dir}/{package}_onboarding_{page_type_counts.get('onboarding', 0)}_{timestamp}.png"
    if take_screenshot(onboarding_screenshot):
        screenshot_history.append(onboarding_screenshot)
        page_type_counts["onboarding"] = page_type_counts.get("onboarding", 0) + 1
    
    if action == "tap" and coordinates:
        # Get screen size for validation
        width, height = get_screen_size()
        
        x = coordinates.get('x', 540)
        y = coordinates.get('y', 2000)
        
        # Validate and clamp coordinates to screen bounds
        validated_x, validated_y = validate_coordinates(x, y, width, height)
        
        print(f"🎯 Clicking onboarding element at validated coordinates: ({validated_x}, {validated_y})")
        success = tap_screen(validated_x, validated_y)
        if success:
            time.sleep(3)  # Wait for navigation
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

def handle_payment_page(action, coordinates, package, output_dir, timestamp, screenshot_history, page_type_counts):
    """Handle payment page - take screenshot and close with enhanced close icon detection"""
    print("💳 Handling payment page - taking screenshot and closing")
    
    # Check screenshot limit for payment (max 2)
    if page_type_counts.get("payment", 0) >= 2:
        print("🛑 Payment screenshot limit reached (2)")
        # Still try to close the payment page
        return find_and_click_close_icon()
    
    # Take screenshot of payment page
    payment_screenshot = f"{output_dir}/{package}_payment_{page_type_counts.get('payment', 0)}_{timestamp}.png"
    if take_screenshot(payment_screenshot):
        screenshot_history.append(payment_screenshot)
        page_type_counts["payment"] = page_type_counts.get("payment", 0) + 1
    
    # Try to close payment page using AI-detected coordinates
    if action == "close_payment" and coordinates:
        # Get screen size for validation
        width, height = get_screen_size()
        
        x = coordinates.get('x', 50)
        y = coordinates.get('y', 100)
        
        # Validate and clamp coordinates to screen bounds
        validated_x, validated_y = validate_coordinates(x, y, width, height)
        
        print(f"🎯 Clicking close button at validated coordinates: ({validated_x}, {validated_y})")
        success = tap_screen(validated_x, validated_y)
        if success:
            time.sleep(2)
            return True
    
    # Try to find and click close icon
    if action == "find_close_icon":
        return find_and_click_close_icon()
    
    # Fallback: try common close button positions
    return find_and_click_close_icon()

def find_and_click_close_icon():
    """Find and click close/cancel icons on payment pages"""
    print("🔍 Looking for close/cancel icons on payment page")
    
    width, height = get_screen_size()
    
    # Common close button positions
    close_positions = [
        (width - 50, 50),      # Top-right corner
        (50, 50),              # Top-left corner
        (width - 100, 50),     # Top-right area
        (100, 50),             # Top-left area
        (width // 2, 50),      # Top center
        (width - 30, 30),      # Very top-right
        (30, 30),              # Very top-left
    ]
    
    # Try each position (these are already centered positions)
    for x, y in close_positions:
        print(f"🎯 Trying close button position: ({x}, {y})")
        if tap_screen(x, y):
            time.sleep(2)
            print("✅ Close button clicked successfully")
            return True
    
    # Try pressing back button as fallback
    print("⬅️ Trying back button as fallback")
    press_back()
    time.sleep(2)
    
    # Try pressing home button as last resort
    print("🏠 Trying home button as last resort")
    press_home()
    time.sleep(2)
    
    return True

def handle_input_page(action, coordinates, package, output_dir, timestamp, screenshot_history):
    """Handle input page - add example email"""
    print("📝 Handling input page - adding example email")
    
    # Take screenshot of input page
    input_screenshot = f"{output_dir}/{package}_input_{timestamp}.png"
    if take_screenshot(input_screenshot):
        screenshot_history.append(input_screenshot)
    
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

def handle_home_page(action, coordinates, package, output_dir, timestamp, screenshot_history, page_type_counts):
    """Handle home page - take screenshots of features and detect duplicates with limits"""
    print("🏠 Handling home page - exploring features")
    
    # Check screenshot limit for home (max 10)
    if page_type_counts.get("home", 0) >= 10:
        print("🛑 Home screenshot limit reached (10)")
        return False
    
    if action == "explore_features":
        # Take screenshot of home page
        home_screenshot = f"{output_dir}/{package}_home_{page_type_counts.get('home', 0)}_{timestamp}.png"
        if take_screenshot(home_screenshot):
            screenshot_history.append(home_screenshot)
            page_type_counts["home"] = page_type_counts.get("home", 0) + 1
        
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
        
        # Try to explore different features (limited by screenshot count)
        width, height = get_screen_size()
        max_features = min(5, 10 - page_type_counts.get("home", 0))  # Don't exceed home limit
        
        # Try tapping on different areas to explore features
        feature_positions = [
            (width // 4, height // 3),      # Left side
            (width // 2, height // 3),      # Center
            (3 * width // 4, height // 3),  # Right side
            (width // 2, height // 2),      # Middle
            (width // 2, 2 * height // 3),  # Lower center
        ]
        
        for i, (x, y) in enumerate(feature_positions[:max_features]):
            if page_type_counts.get("home", 0) >= 10:
                print("🛑 Home screenshot limit reached during feature exploration")
                break
                
            print(f"🔍 Exploring feature at ({x}, {y})")
            tap_screen(x, y)
            time.sleep(2)
            
            # Take screenshot of this feature
            feature_screenshot = f"{output_dir}/{package}_feature_{page_type_counts.get('home', 0)}_{timestamp}.png"
            if take_screenshot(feature_screenshot):
                # Check for duplicates
                is_duplicate = False
                for prev_screenshot in screenshot_history:
                    if are_images_similar(feature_screenshot, prev_screenshot):
                        print("🔄 Duplicate feature screenshot detected")
                        is_duplicate = True
                        break
                
                if not is_duplicate:
                    screenshot_history.append(feature_screenshot)
                    page_type_counts["home"] = page_type_counts.get("home", 0) + 1
            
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

def navigate_with_enhanced_ai(package, output_dir, max_steps=30):
    """Navigate through app using enhanced AI that recognizes page types with screenshot limits"""
    print(f"🤖 Enhanced AI Agent starting navigation for: {package}")
    
    timestamp = int(time.time())
    step = 0
    screenshot_history = []
    page_type_counts = {"onboarding": 0, "home": 0, "payment": 0, "input_required": 0}
    onboarding_completed = False
    payment_handled = False
    
    while step < max_steps:
        print(f"\n🔄 Enhanced AI Navigation Step {step + 1}")
        print(f"📊 Screenshot counts: {page_type_counts}")
        
        # Take screenshot
        screenshot_file = f"{output_dir}/{package}_step_{step + 1}_{timestamp}.png"
        if not take_screenshot(screenshot_file):
            print("❌ Failed to take screenshot, stopping")
            break
        
        # Analyze page type with AI (pass current counts)
        page_analysis = analyze_page_type_with_ai(screenshot_file, len(screenshot_history), page_type_counts)
        
        # Execute action based on page type
        should_continue = execute_page_action(
            page_analysis, step, package, output_dir, timestamp, screenshot_history, page_type_counts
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
        
        # Check if we've hit screenshot limits
        total_screenshots = sum(page_type_counts.values())
        if total_screenshots >= 32:  # 20 + 10 + 2 = 32 max
            print("🛑 Maximum total screenshots reached (32)")
            break
        
        if not should_continue:
            print("✅ AI determined navigation should stop")
            break
            
        step += 1
    
    # Final summary
    print(f"\n🎉 Enhanced AI navigation completed after {step} steps")
    print(f"📚 Onboarding completed: {onboarding_completed}")
    print(f"💳 Payment handled: {payment_handled}")
    print(f"📸 Screenshot counts: {page_type_counts}")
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

def process_app_with_enhanced_ai(package, output_dir):
    """Process app with enhanced AI agent"""
    print(f"\n🎯 Enhanced AI Agent processing: {package}")
    
    # Create output directory
    Path(output_dir).mkdir(exist_ok=True)
    
    # Launch app
    if launch_app(package):
        print(f"\n📱 App launched! Enhanced AI Agent will now analyze and navigate...")
        
        # Enhanced AI Agent navigates through app
        navigate_with_enhanced_ai(package, output_dir)
        
        print(f"\n✅ Enhanced AI Agent completed navigation for {package}")
    else:
        print(f"❌ Failed to launch {package}")

def main():
    print("🤖 Enhanced AI Agent Android CLI Tool")
    print("=" * 50)
    print("Features:")
    print("  📚 Onboarding: Find end of onboarding (max 20 screenshots)")
    print("  📝 Input: Add example@gmail.com to email fields")
    print("  💳 Payment: Take screenshot and close (max 2 screenshots)")
    print("  🏠 Home/Features: Take screenshots and detect duplicates (max 10 screenshots)")
    print("  🔽 Bottom Navigation: Click on navigation bar icons")
    print("  🧠 Smart AI: Enhanced page detection and navigation decisions")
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
    
    print(f"📱 Found {len(targets)} apps for Enhanced AI Agent to process")
    
    # Process each app with Enhanced AI Agent
    output_dir = "screenshots"
    for target in targets:
        process_app_with_enhanced_ai(target, output_dir)
    
    print(f"\n🎉 Enhanced AI Agent completed! Screenshots saved in: {output_dir}/")

if __name__ == "__main__":
    main()
