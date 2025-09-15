#!/usr/bin/env python3
"""
Demo Figma Generator - Creates sample Figma files with placeholder screenshots
"""

import json
import os
import base64
import time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import webbrowser

def create_placeholder_screenshot(width, height, text, filename):
    """Create a placeholder screenshot for demo purposes"""
    print(f"📸 Creating placeholder screenshot: {filename}")
    
    # Create image
    img = Image.new('RGB', (width, height), color='#f0f0f0')
    draw = ImageDraw.Draw(img)
    
    # Try to use a default font, fallback to basic if not available
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
        small_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
    except:
        try:
            font = ImageFont.load_default()
            small_font = ImageFont.load_default()
        except:
            font = None
            small_font = None
    
    # Draw background pattern
    for i in range(0, width, 50):
        for j in range(0, height, 50):
            if (i + j) % 100 == 0:
                draw.rectangle([i, j, i+50, j+50], fill='#e8e8e8')
    
    # Draw main text
    if font:
        # Get text bounding box
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Center text
        x = (width - text_width) // 2
        y = (height - text_height) // 2 - 50
        
        # Draw text with shadow
        draw.text((x+2, y+2), text, fill='#666666', font=font)
        draw.text((x, y), text, fill='#333333', font=font)
    else:
        # Fallback without font
        draw.text((width//2-100, height//2-20), text, fill='#333333')
    
    # Draw filename
    if small_font:
        filename_text = f"📱 {filename}"
        bbox = draw.textbbox((0, 0), filename_text, font=small_font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        y = height - 40
        draw.text((x, y), filename_text, fill='#666666', font=small_font)
    
    # Draw some UI elements
    # Header bar
    draw.rectangle([0, 0, width, 80], fill='#007AFF')
    draw.text((20, 30), "📱 App Name", fill='white', font=font)
    
    # Status bar
    draw.rectangle([0, height-40, width, height], fill='#000000')
    draw.text((20, height-30), "9:41", fill='white', font=small_font)
    draw.text((width-100, height-30), "100%", fill='white', font=small_font)
    
    # Save image
    img.save(filename)
    return True

def create_demo_screenshots():
    """Create demo screenshots for different page types"""
    print("🎬 Creating demo screenshots...")
    
    # Create screenshots directory
    screenshots_dir = "screenshots"
    Path(screenshots_dir).mkdir(exist_ok=True)
    
    # Demo apps and their screenshots
    demo_data = {
        "com.example.app1": {
            "onboarding": [
                "Welcome to App1",
                "Get Started Guide",
                "Tutorial Step 1",
                "Tutorial Step 2"
            ],
            "home": [
                "Main Dashboard",
                "User Profile",
                "Settings Menu"
            ],
            "features": [
                "Feature 1 - Chat",
                "Feature 2 - Photos",
                "Feature 3 - Settings"
            ],
            "payment": [
                "Subscription Plans",
                "Payment Method",
                "Billing Information"
            ],
            "input": [
                "Email Signup",
                "Profile Setup",
                "Preferences"
            ]
        },
        "com.example.app2": {
            "onboarding": [
                "Welcome Screen",
                "Permissions Request",
                "Setup Complete"
            ],
            "home": [
                "Main Interface",
                "Navigation Menu"
            ],
            "features": [
                "Core Feature",
                "Advanced Feature"
            ]
        }
    }
    
    timestamp = int(time.time())
    screenshot_count = 0
    
    for app_name, page_types in demo_data.items():
        for page_type, screenshots in page_types.items():
            for i, screenshot_text in enumerate(screenshots):
                filename = f"{screenshots_dir}/{app_name}_{page_type}_{i+1}_{timestamp}.png"
                create_placeholder_screenshot(1080, 2400, screenshot_text, filename)
                screenshot_count += 1
    
    print(f"✅ Created {screenshot_count} demo screenshots")
    return True

def create_figma_plugin_data(screenshots_data, output_file):
    """Create Figma plugin data that can be imported"""
    print(f"🔌 Creating Figma plugin data: {output_file}")
    
    plugin_data = {
        "version": "1.0.0",
        "name": "Android App Screenshots",
        "description": "Screenshots organized by app and page type",
        "created": int(time.time() * 1000),
        "apps": []
    }
    
    for app_name, app_data in screenshots_data.items():
        app_info = {
            "name": app_name,
            "package": app_name,
            "screenshots": {
                "onboarding": [],
                "payment": [],
                "home": [],
                "features": [],
                "input": [],
                "general": []
            }
        }
        
        for page_type, screenshots in app_data.items():
            for screenshot_path in screenshots:
                if os.path.exists(screenshot_path):
                    # Get image info
                    try:
                        with Image.open(screenshot_path) as img:
                            width, height = img.size
                    except:
                        width, height = 1080, 2400  # Default
                    
                    # Encode image to base64
                    try:
                        with open(screenshot_path, 'rb') as f:
                            image_data = f.read()
                        image_base64 = base64.b64encode(image_data).decode('utf-8')
                    except:
                        image_base64 = ""
                    
                    screenshot_info = {
                        "filename": os.path.basename(screenshot_path),
                        "path": screenshot_path,
                        "width": width,
                        "height": height,
                        "data": image_base64,
                        "timestamp": int(os.path.getmtime(screenshot_path) * 1000)
                    }
                    
                    app_info["screenshots"][page_type].append(screenshot_info)
        
        plugin_data["apps"].append(app_info)
    
    # Save plugin data
    with open(output_file, 'w') as f:
        json.dump(plugin_data, f, indent=2)
    
    print(f"✅ Figma plugin data created: {output_file}")
    return True

def create_figma_frames_json(screenshots_data, output_file):
    """Create Figma frames JSON that can be imported as frames"""
    print(f"🖼️ Creating Figma frames JSON: {output_file}")
    
    frames_data = {
        "document": {
            "id": "0:0",
            "name": "Android App Screenshots",
            "type": "DOCUMENT",
            "children": []
        },
        "name": "Android App Screenshots",
        "lastModified": int(time.time() * 1000),
        "version": "1.0.0"
    }
    
    y_offset = 0
    frame_spacing = 100
    
    for app_name, app_data in screenshots_data.items():
        # Create main frame for app
        app_frame = {
            "id": f"app_{app_name.replace('.', '_')}",
            "name": f"App: {app_name}",
            "type": "FRAME",
            "x": 0,
            "y": y_offset,
            "width": 1200,
            "height": 800,
            "backgroundColor": {"r": 0.95, "g": 0.95, "b": 0.95, "a": 1},
            "layoutMode": "NONE",
            "children": []
        }
        
        # Add app title
        title_text = {
            "id": f"title_{app_name.replace('.', '_')}",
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
        
        # Add screenshots in a grid
        x_offset = 20
        y_offset_screenshots = 80
        max_width = 1100
        item_width = 200
        item_height = 350
        items_per_row = max_width // (item_width + 20)
        
        current_row = 0
        current_col = 0
        
        for page_type, screenshots in app_data.items():
            if not screenshots:
                continue
                
            # Add page type label
            page_label = {
                "id": f"label_{app_name.replace('.', '_')}_{page_type}",
                "name": f"{page_type.title()} Label",
                "type": "TEXT",
                "x": x_offset,
                "y": y_offset_screenshots + (current_row * (item_height + 60)) - 30,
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
            for i, screenshot in enumerate(screenshots[:6]):  # Limit to 6 per page type
                if not os.path.exists(screenshot):
                    continue
                
                # Calculate position
                x_pos = x_offset + (current_col * (item_width + 20))
                y_pos = y_offset_screenshots + (current_row * (item_height + 60))
                
                # Create rectangle for screenshot
                screenshot_rect = {
                    "id": f"screenshot_{app_name.replace('.', '_')}_{page_type}_{i}",
                    "name": f"Screenshot {i+1}",
                    "type": "RECTANGLE",
                    "x": x_pos,
                    "y": y_pos,
                    "width": item_width,
                    "height": item_height,
                    "backgroundColor": {"r": 0.9, "g": 0.9, "b": 0.9, "a": 1},
                    "cornerRadius": 8,
                    "children": []
                }
                
                # Add screenshot info text
                info_text = {
                    "id": f"info_{app_name.replace('.', '_')}_{page_type}_{i}",
                    "name": "Screenshot Info",
                    "type": "TEXT",
                    "x": 10,
                    "y": 10,
                    "width": item_width - 20,
                    "height": 30,
                    "characters": f"📸 {os.path.basename(screenshot)[:20]}...",
                    "style": {
                        "fontFamily": "Inter",
                        "fontSize": 10,
                        "fontWeight": 400,
                        "fillColor": {"r": 0.6, "g": 0.6, "b": 0.6, "a": 1}
                    }
                }
                screenshot_rect["children"].append(info_text)
                
                app_frame["children"].append(screenshot_rect)
                
                # Update grid position
                current_col += 1
                if current_col >= items_per_row:
                    current_col = 0
                    current_row += 1
        
        # Update frame height based on content
        app_frame["height"] = y_offset_screenshots + (current_row + 1) * (item_height + 60) + 20
        
        frames_data["document"]["children"].append(app_frame)
        y_offset += app_frame["height"] + frame_spacing
    
    # Save JSON file
    with open(output_file, 'w') as f:
        json.dump(frames_data, f, indent=2)
    
    print(f"✅ Figma frames JSON created: {output_file}")
    return True

def create_interactive_html(screenshots_data, output_file):
    """Create interactive HTML that can be easily imported into Figma"""
    print(f"🌐 Creating interactive HTML: {output_file}")
    
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Android App Screenshots - Figma Import</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: #f5f5f5;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 40px;
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .header h1 {{
            color: #333;
            margin-bottom: 10px;
            font-size: 32px;
        }}
        
        .header p {{
            color: #666;
            font-size: 16px;
        }}
        
        .app-section {{
            background: white;
            border-radius: 12px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .app-title {{
            font-size: 28px;
            font-weight: 700;
            color: #333;
            margin-bottom: 30px;
            border-bottom: 3px solid #e0e0e0;
            padding-bottom: 15px;
        }}
        
        .page-type {{
            margin-bottom: 40px;
        }}
        
        .page-type-title {{
            font-size: 20px;
            font-weight: 600;
            color: #666;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        
        .screenshots-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }}
        
        .screenshot-item {{
            background: #f8f8f8;
            border-radius: 12px;
            padding: 15px;
            text-align: center;
            border: 2px solid #e0e0e0;
            transition: all 0.3s ease;
            cursor: pointer;
            position: relative;
            overflow: hidden;
        }}
        
        .screenshot-item:hover {{
            transform: translateY(-4px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.15);
            border-color: #007AFF;
        }}
        
        .screenshot-image {{
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            margin-bottom: 15px;
            max-height: 300px;
            object-fit: contain;
        }}
        
        .screenshot-info {{
            font-size: 12px;
            color: #888;
            word-break: break-all;
            margin-bottom: 10px;
        }}
        
        .screenshot-actions {{
            display: flex;
            gap: 10px;
            justify-content: center;
        }}
        
        .btn {{
            padding: 6px 12px;
            border: none;
            border-radius: 6px;
            font-size: 11px;
            cursor: pointer;
            transition: all 0.2s ease;
        }}
        
        .btn-primary {{
            background: #007AFF;
            color: white;
        }}
        
        .btn-primary:hover {{
            background: #0056CC;
        }}
        
        .btn-secondary {{
            background: #f0f0f0;
            color: #666;
        }}
        
        .btn-secondary:hover {{
            background: #e0e0e0;
        }}
        
        .no-screenshots {{
            color: #999;
            font-style: italic;
            text-align: center;
            padding: 40px;
            background: #f8f8f8;
            border-radius: 8px;
        }}
        
        .stats {{
            display: flex;
            gap: 20px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }}
        
        .stat-item {{
            background: #f0f0f0;
            padding: 10px 15px;
            border-radius: 8px;
            font-size: 14px;
            color: #666;
        }}
        
        .modal {{
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0,0,0,0.8);
        }}
        
        .modal-content {{
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            max-width: 90%;
            max-height: 90%;
        }}
        
        .modal-image {{
            max-width: 100%;
            max-height: 100%;
            border-radius: 8px;
        }}
        
        .close {{
            position: absolute;
            top: 15px;
            right: 25px;
            color: white;
            font-size: 35px;
            font-weight: bold;
            cursor: pointer;
        }}
        
        .close:hover {{
            color: #ccc;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📱 Android App Screenshots</h1>
            <p>Generated for Figma import - {time.strftime("%Y-%m-%d %H:%M:%S")}</p>
            <div class="stats">
                <div class="stat-item">📱 Apps: {len(screenshots_data)}</div>
                <div class="stat-item">📸 Total Screenshots: {sum(sum(len(screenshots) for screenshots in app_data.values()) for app_data in screenshots_data.values())}</div>
            </div>
        </div>
"""
    
    # Add app sections
    for app_name, app_data in screenshots_data.items():
        total_screenshots = sum(len(screenshots) for screenshots in app_data.values())
        html_content += f"""
        <div class="app-section">
            <div class="app-title">📱 {app_name}</div>
            <div class="stats">
                <div class="stat-item">📸 Total: {total_screenshots}</div>
"""
        
        for page_type, screenshots in app_data.items():
            if screenshots:
                html_content += f'<div class="stat-item">📋 {page_type.title()}: {len(screenshots)}</div>'
        
        html_content += """
            </div>
"""
        
        for page_type, screenshots in app_data.items():
            html_content += f"""
            <div class="page-type">
                <div class="page-type-title">📋 {page_type.title()}</div>
                <div class="screenshots-grid">
"""
            
            if screenshots:
                for i, screenshot in enumerate(screenshots):
                    if os.path.exists(screenshot):
                        # Encode image to base64 for embedding
                        try:
                            with open(screenshot, 'rb') as f:
                                image_data = f.read()
                            image_base64 = base64.b64encode(image_data).decode('utf-8')
                            image_ext = os.path.splitext(screenshot)[1].lower()
                            mime_type = f"image/{image_ext[1:]}" if image_ext else "image/png"
                            
                            html_content += f"""
                    <div class="screenshot-item" onclick="openModal('{image_base64}', '{mime_type}', '{os.path.basename(screenshot)}')">
                        <img src="data:{mime_type};base64,{image_base64}" 
                             alt="{os.path.basename(screenshot)}" 
                             class="screenshot-image">
                        <div class="screenshot-info">{os.path.basename(screenshot)}</div>
                        <div class="screenshot-actions">
                            <button class="btn btn-primary" onclick="event.stopPropagation(); copyToClipboard('{image_base64}')">Copy</button>
                            <button class="btn btn-secondary" onclick="event.stopPropagation(); downloadImage('{image_base64}', '{os.path.basename(screenshot)}')">Download</button>
                        </div>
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
    
    # Add modal and JavaScript
    html_content += """
    </div>
    
    <!-- Modal for full-size images -->
    <div id="imageModal" class="modal">
        <span class="close" onclick="closeModal()">&times;</span>
        <div class="modal-content">
            <img id="modalImage" class="modal-image" src="" alt="">
        </div>
    </div>
    
    <script>
        function openModal(imageData, mimeType, filename) {
            const modal = document.getElementById('imageModal');
            const modalImg = document.getElementById('modalImage');
            modal.style.display = 'block';
            modalImg.src = `data:${mimeType};base64,${imageData}`;
            modalImg.alt = filename;
        }
        
        function closeModal() {
            document.getElementById('imageModal').style.display = 'none';
        }
        
        function copyToClipboard(imageData) {
            // Create a temporary canvas to convert base64 to blob
            const canvas = document.createElement('canvas');
            const ctx = canvas.getContext('2d');
            const img = new Image();
            
            img.onload = function() {
                canvas.width = img.width;
                canvas.height = img.height;
                ctx.drawImage(img, 0, 0);
                
                canvas.toBlob(function(blob) {
                    navigator.clipboard.write([
                        new ClipboardItem({
                            [blob.type]: blob
                        })
                    ]).then(() => {
                        alert('Image copied to clipboard!');
                    }).catch(err => {
                        console.error('Failed to copy image: ', err);
                        alert('Failed to copy image to clipboard');
                    });
                });
            };
            
            img.src = `data:image/png;base64,${imageData}`;
        }
        
        function downloadImage(imageData, filename) {
            const link = document.createElement('a');
            link.href = `data:image/png;base64,${imageData}`;
            link.download = filename;
            link.click();
        }
        
        // Close modal when clicking outside
        window.onclick = function(event) {
            const modal = document.getElementById('imageModal');
            if (event.target === modal) {
                closeModal();
            }
        }
    </script>
</body>
</html>
"""
    
    # Save HTML file
    with open(output_file, 'w') as f:
        f.write(html_content)
    
    print(f"✅ Interactive HTML created: {output_file}")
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

def main():
    print("🎬 Demo Figma Generator for Android App Screenshots")
    print("=" * 60)
    
    # Create demo screenshots
    print("🎬 Creating demo screenshots...")
    create_demo_screenshots()
    
    # Organize screenshots
    screenshots_data = organize_screenshots_by_app("screenshots")
    
    if not screenshots_data:
        print("❌ No screenshots found to organize")
        return
    
    # Create output directory
    output_dir = "figma_output"
    Path(output_dir).mkdir(exist_ok=True)
    
    # Generate different Figma-compatible files
    print(f"\n🎨 Generating Figma files...")
    
    # 1. Figma plugin data
    plugin_file = f"{output_dir}/figma_plugin_data.json"
    create_figma_plugin_data(screenshots_data, plugin_file)
    
    # 2. Figma frames JSON
    frames_file = f"{output_dir}/figma_frames.json"
    create_figma_frames_json(screenshots_data, frames_file)
    
    # 3. Interactive HTML
    html_file = f"{output_dir}/screenshots_preview.html"
    create_interactive_html(screenshots_data, html_file)
    
    print(f"\n🎉 Demo Figma files generated successfully!")
    print(f"📁 Output directory: {output_dir}/")
    print(f"🔌 Plugin data: {plugin_file}")
    print(f"🖼️ Frames JSON: {frames_file}")
    print(f"🌐 Interactive HTML: {html_file}")
    
    print(f"\n💡 How to import into Figma:")
    print(f"   1. Open the HTML file in your browser: {html_file}")
    print(f"   2. Right-click on images and 'Copy image' or 'Save image as'")
    print(f"   3. Import the images into Figma")
    print(f"   4. Use the JSON files as reference for organizing frames")
    
    # Open HTML file in browser
    try:
        webbrowser.open(f"file://{os.path.abspath(html_file)}")
        print(f"\n🌐 Opening HTML preview in browser...")
    except:
        print(f"\n🌐 Please open the HTML file manually: {html_file}")

if __name__ == "__main__":
    main()

