#!/usr/bin/env python3
"""
Figma File Generator - Creates Figma-compatible files from Android app screenshots
"""

import json
import os
import base64
import time
from pathlib import Path
from PIL import Image
import subprocess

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

def get_image_info(image_path):
    """Get image dimensions and other info"""
    try:
        with Image.open(image_path) as img:
            return {
                'width': img.width,
                'height': img.height,
                'format': img.format,
                'mode': img.mode
            }
    except Exception as e:
        print(f"❌ Error reading image {image_path}: {e}")
        return None

def encode_image_to_base64(image_path):
    """Encode image to base64 for Figma"""
    try:
        with open(image_path, 'rb') as f:
            image_data = f.read()
        return base64.b64encode(image_data).decode('utf-8')
    except Exception as e:
        print(f"❌ Error encoding image {image_path}: {e}")
        return None

def create_figma_json(screenshots_data, output_file):
    """Create Figma-compatible JSON file"""
    print(f"🎨 Creating Figma JSON file: {output_file}")
    
    # Figma file structure
    figma_data = {
        "document": {
            "id": "0:0",
            "name": "Android App Screenshots",
            "type": "DOCUMENT",
            "children": []
        },
        "components": {},
        "componentSets": {},
        "styles": {},
        "name": "Android App Screenshots",
        "lastModified": int(time.time() * 1000),
        "thumbnailUrl": "",
        "version": "1.0.0",
        "role": "owner",
        "editorType": "figma",
        "linkAccess": "view"
    }
    
    # Create frames for each app
    y_offset = 0
    frame_spacing = 100
    
    for app_name, app_data in screenshots_data.items():
        # Create main frame for app
        app_frame = {
            "id": f"app_{app_name}",
            "name": f"App: {app_name}",
            "type": "FRAME",
            "x": 0,
            "y": y_offset,
            "width": 1200,
            "height": 800,
            "backgroundColor": {"r": 0.95, "g": 0.95, "b": 0.95, "a": 1},
            "children": []
        }
        
        # Add app title
        title_text = {
            "id": f"title_{app_name}",
            "name": "App Title",
            "type": "TEXT",
            "x": 20,
            "y": 20,
            "width": 400,
            "height": 40,
            "characters": f"📱 {app_name}",
            "style": {
                "fontFamily": "Inter",
                "fontSize": 24,
                "fontWeight": 700,
                "fillColor": {"r": 0.2, "g": 0.2, "b": 0.2, "a": 1}
            }
        }
        app_frame["children"].append(title_text)
        
        # Add screenshots
        x_offset = 20
        y_offset_screenshots = 80
        
        for page_type, screenshots in app_data.items():
            if not screenshots:
                continue
                
            # Add page type label
            page_label = {
                "id": f"label_{app_name}_{page_type}",
                "name": f"{page_type.title()} Label",
                "type": "TEXT",
                "x": x_offset,
                "y": y_offset_screenshots - 30,
                "width": 200,
                "height": 20,
                "characters": f"📋 {page_type.title()}",
                "style": {
                    "fontFamily": "Inter",
                    "fontSize": 16,
                    "fontWeight": 600,
                    "fillColor": {"r": 0.4, "g": 0.4, "b": 0.4, "a": 1}
                }
            }
            app_frame["children"].append(page_label)
            
            # Add screenshots for this page type
            for i, screenshot in enumerate(screenshots):
                if i >= 3:  # Limit to 3 screenshots per page type
                    break
                    
                # Create rectangle for screenshot
                screenshot_rect = {
                    "id": f"screenshot_{app_name}_{page_type}_{i}",
                    "name": f"Screenshot {i+1}",
                    "type": "RECTANGLE",
                    "x": x_offset,
                    "y": y_offset_screenshots,
                    "width": 200,
                    "height": 350,
                    "backgroundColor": {"r": 0.9, "g": 0.9, "b": 0.9, "a": 1},
                    "cornerRadius": 8,
                    "children": []
                }
                
                # Add screenshot info text
                info_text = {
                    "id": f"info_{app_name}_{page_type}_{i}",
                    "name": "Screenshot Info",
                    "type": "TEXT",
                    "x": 10,
                    "y": 10,
                    "width": 180,
                    "height": 30,
                    "characters": f"📸 {os.path.basename(screenshot)}",
                    "style": {
                        "fontFamily": "Inter",
                        "fontSize": 12,
                        "fontWeight": 400,
                        "fillColor": {"r": 0.6, "g": 0.6, "b": 0.6, "a": 1}
                    }
                }
                screenshot_rect["children"].append(info_text)
                
                app_frame["children"].append(screenshot_rect)
                
                x_offset += 220
                if x_offset > 1000:  # Wrap to next row
                    x_offset = 20
                    y_offset_screenshots += 380
        
        # Update frame height based on content
        app_frame["height"] = y_offset_screenshots + 400
        
        figma_data["document"]["children"].append(app_frame)
        y_offset += app_frame["height"] + frame_spacing
    
    # Save JSON file
    with open(output_file, 'w') as f:
        json.dump(figma_data, f, indent=2)
    
    print(f"✅ Figma JSON created: {output_file}")
    return True

def create_html_preview(screenshots_data, output_file):
    """Create HTML preview that can be imported into Figma"""
    print(f"🌐 Creating HTML preview: {output_file}")
    
    html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Android App Screenshots - Figma Preview</title>
    <style>
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            margin: 0;
            padding: 20px;
            background: #f5f5f5;
        }
        .app-section {
            background: white;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 30px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        .app-title {
            font-size: 24px;
            font-weight: 700;
            color: #333;
            margin-bottom: 20px;
            border-bottom: 2px solid #e0e0e0;
            padding-bottom: 10px;
        }
        .page-type {
            margin-bottom: 25px;
        }
        .page-type-title {
            font-size: 18px;
            font-weight: 600;
            color: #666;
            margin-bottom: 15px;
        }
        .screenshots-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
        }
        .screenshot-item {
            background: #f8f8f8;
            border-radius: 8px;
            padding: 10px;
            text-align: center;
            border: 2px solid #e0e0e0;
            transition: transform 0.2s;
        }
        .screenshot-item:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        .screenshot-image {
            max-width: 100%;
            height: auto;
            border-radius: 6px;
            margin-bottom: 10px;
        }
        .screenshot-info {
            font-size: 12px;
            color: #888;
            word-break: break-all;
        }
        .no-screenshots {
            color: #999;
            font-style: italic;
            text-align: center;
            padding: 20px;
        }
        .header {
            text-align: center;
            margin-bottom: 30px;
        }
        .header h1 {
            color: #333;
            margin-bottom: 10px;
        }
        .header p {
            color: #666;
            margin: 0;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>📱 Android App Screenshots</h1>
        <p>Generated for Figma import - {timestamp}</p>
    </div>
"""
    
    # Add app sections
    for app_name, app_data in screenshots_data.items():
        html_content += f"""
    <div class="app-section">
        <div class="app-title">📱 {app_name}</div>
"""
        
        for page_type, screenshots in app_data.items():
            html_content += f"""
        <div class="page-type">
            <div class="page-type-title">📋 {page_type.title()}</div>
            <div class="screenshots-grid">
"""
            
            if screenshots:
                for screenshot in screenshots:
                    if os.path.exists(screenshot):
                        # Encode image to base64 for embedding
                        try:
                            with open(screenshot, 'rb') as f:
                                image_data = f.read()
                            image_base64 = base64.b64encode(image_data).decode('utf-8')
                            image_ext = os.path.splitext(screenshot)[1].lower()
                            mime_type = f"image/{image_ext[1:]}" if image_ext else "image/png"
                            
                            html_content += f"""
                <div class="screenshot-item">
                    <img src="data:{mime_type};base64,{image_base64}" 
                         alt="{os.path.basename(screenshot)}" 
                         class="screenshot-image">
                    <div class="screenshot-info">{os.path.basename(screenshot)}</div>
                </div>
"""
                        except Exception as e:
                            html_content += f"""
                <div class="screenshot-item">
                    <div class="no-screenshots">❌ Error loading: {os.path.basename(screenshot)}</div>
                </div>
"""
                    else:
                        html_content += f"""
                <div class="screenshot-item">
                    <div class="no-screenshots">❌ File not found: {os.path.basename(screenshot)}</div>
                </div>
"""
            else:
                html_content += """
                <div class="no-screenshots">No screenshots available</div>
"""
            
            html_content += """
            </div>
        </div>
"""
        
        html_content += """
    </div>
"""
    
    html_content += """
</body>
</html>
"""
    
    # Replace timestamp placeholder
    html_content = html_content.replace("{timestamp}", time.strftime("%Y-%m-%d %H:%M:%S"))
    
    # Save HTML file
    with open(output_file, 'w') as f:
        f.write(html_content)
    
    print(f"✅ HTML preview created: {output_file}")
    return True

def organize_screenshots_by_app(screenshots_dir):
    """Organize screenshots by app and page type"""
    print(f"📁 Organizing screenshots from: {screenshots_dir}")
    
    screenshots_data = {}
    
    if not os.path.exists(screenshots_dir):
        print(f"❌ Screenshots directory not found: {screenshots_dir}")
        return screenshots_data
    
    # Scan for screenshot files
    for filename in os.listdir(screenshots_dir):
        if not filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            continue
            
        # Parse filename to extract app name and page type
        # Expected format: {package}_{type}_{step}_{timestamp}.png
        parts = filename.replace('.png', '').replace('.jpg', '').replace('.jpeg', '').split('_')
        
        if len(parts) < 2:
            continue
            
        app_name = parts[0]
        page_type = "general"
        
        # Determine page type from filename
        if any(keyword in filename.lower() for keyword in ['onboarding', 'welcome', 'tutorial']):
            page_type = "onboarding"
        elif any(keyword in filename.lower() for keyword in ['payment', 'pay', 'subscribe', 'purchase']):
            page_type = "payment"
        elif any(keyword in filename.lower() for keyword in ['home', 'main', 'dashboard']):
            page_type = "home"
        elif any(keyword in filename.lower() for keyword in ['feature', 'function']):
            page_type = "features"
        elif any(keyword in filename.lower() for keyword in ['input', 'email', 'form']):
            page_type = "input"
        
        # Initialize app data if not exists
        if app_name not in screenshots_data:
            screenshots_data[app_name] = {
                "onboarding": [],
                "payment": [],
                "home": [],
                "features": [],
                "input": [],
                "general": []
            }
        
        # Add screenshot to appropriate category
        screenshot_path = os.path.join(screenshots_dir, filename)
        screenshots_data[app_name][page_type].append(screenshot_path)
    
    # Print summary
    for app_name, app_data in screenshots_data.items():
        total_screenshots = sum(len(screenshots) for screenshots in app_data.values())
        print(f"📱 {app_name}: {total_screenshots} screenshots")
        for page_type, screenshots in app_data.items():
            if screenshots:
                print(f"   📋 {page_type}: {len(screenshots)} screenshots")
    
    return screenshots_data

def take_screenshots_for_figma(package, output_dir, max_screenshots=10):
    """Take screenshots specifically for Figma generation"""
    print(f"📸 Taking screenshots for Figma: {package}")
    
    timestamp = int(time.time())
    screenshots_taken = 0
    
    # Create output directory
    Path(output_dir).mkdir(exist_ok=True)
    
    # Launch app
    print(f"🚀 Launching app: {package}")
    success, stdout, stderr = run_adb_command(['shell', 'monkey', '-p', package, '-c', 'android.intent.category.LAUNCHER', '1'])
    if not success:
        print(f"❌ Failed to launch app: {stderr}")
        return False
    
    print(f"✅ App launched successfully")
    time.sleep(5)  # Wait for app to load
    
    # Take screenshots with different page type prefixes
    page_types = ['onboarding', 'home', 'features', 'input', 'payment']
    
    for i in range(max_screenshots):
        if screenshots_taken >= max_screenshots:
            break
            
        # Determine page type for this screenshot
        page_type = page_types[i % len(page_types)]
        
        # Take screenshot
        screenshot_file = f"{output_dir}/{package}_{page_type}_{i+1}_{timestamp}.png"
        if take_screenshot(screenshot_file):
            screenshots_taken += 1
            print(f"✅ Screenshot {screenshots_taken}/{max_screenshots} taken: {page_type}")
            
            # Wait between screenshots
            time.sleep(2)
            
            # Try to interact with the app to get different screens
            if i < max_screenshots - 1:
                # Try tapping in different areas
                width, height = 1080, 2400  # Default screen size
                tap_x = (width // 4) * ((i % 4) + 1)
                tap_y = (height // 3) * ((i % 3) + 1)
                
                print(f"👆 Tapping at ({tap_x}, {tap_y}) to navigate")
                run_adb_command(['shell', 'input', 'tap', str(tap_x), str(tap_y)])
                time.sleep(2)
    
    print(f"🎉 Screenshots completed: {screenshots_taken} screenshots taken")
    return screenshots_taken > 0

def main():
    print("🎨 Figma File Generator for Android App Screenshots")
    print("=" * 60)
    
    # Check if ADB is available
    adb_path = find_adb()
    if not adb_path:
        print("❌ ADB not found. Please install Android SDK platform-tools")
        print("   Or add ADB to your PATH environment variable")
        return
    
    print(f"✅ ADB found: {adb_path}")
    
    # Check for existing screenshots
    screenshots_dir = "screenshots"
    if not os.path.exists(screenshots_dir) or not os.listdir(screenshots_dir):
        print("📸 No existing screenshots found. Taking new screenshots...")
        
        # Read targets
        targets_file = "targets.txt"
        if not os.path.exists(targets_file):
            print(f"❌ Targets file not found: {targets_file}")
            return
        
        with open(targets_file, 'r') as f:
            targets = [line.strip() for line in f.readlines() if line.strip() and not line.strip().startswith('#')]
        
        if not targets:
            print("❌ No targets found in targets.txt")
            return
        
        print(f"📱 Found {len(targets)} apps to screenshot")
        
        # Take screenshots for each app
        for target in targets:
            take_screenshots_for_figma(target, screenshots_dir)
    
    # Organize screenshots
    screenshots_data = organize_screenshots_by_app(screenshots_dir)
    
    if not screenshots_data:
        print("❌ No screenshots found to organize")
        return
    
    # Create Figma files
    output_dir = "figma_output"
    Path(output_dir).mkdir(exist_ok=True)
    
    # Generate Figma JSON
    figma_json_file = f"{output_dir}/android_app_screenshots.figma.json"
    create_figma_json(screenshots_data, figma_json_file)
    
    # Generate HTML preview
    html_preview_file = f"{output_dir}/android_app_screenshots.html"
    create_html_preview(screenshots_data, html_preview_file)
    
    print(f"\n🎉 Figma files generated successfully!")
    print(f"📁 Output directory: {output_dir}/")
    print(f"📄 Figma JSON: {figma_json_file}")
    print(f"🌐 HTML Preview: {html_preview_file}")
    print(f"\n💡 To import into Figma:")
    print(f"   1. Open the HTML file in your browser")
    print(f"   2. Take screenshots of the HTML preview")
    print(f"   3. Import the screenshots into Figma")
    print(f"   4. Or use the JSON file as a reference for manual import")

if __name__ == "__main__":
    main()

