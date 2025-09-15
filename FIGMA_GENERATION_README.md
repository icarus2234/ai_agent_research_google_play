# Figma File Generation from Android App Screenshots

This system can generate Figma-compatible files from Android app screenshots, making it easy to import and organize your app screenshots in Figma for design analysis, documentation, or presentation purposes.

## 🎯 What It Does

1. **Takes Screenshots**: Uses the enhanced AI agents to capture screenshots of different page types
2. **Organizes by Type**: Automatically categorizes screenshots by page type (onboarding, payment, home, features, input)
3. **Generates Figma Files**: Creates multiple Figma-compatible formats
4. **Interactive Preview**: Provides an HTML preview for easy viewing and importing

## 📁 Files Created

### Generated Files
- **`figma_plugin_data.json`** - Figma plugin data with base64-encoded images
- **`figma_frames.json`** - Figma frames JSON for direct import
- **`screenshots_preview.html`** - Interactive HTML preview with copy/download functionality

### Screenshot Organization
- **`screenshots/`** - Directory containing all captured screenshots
- Organized by: `{package}_{page_type}_{step}_{timestamp}.png`

## 🚀 Quick Start

### Option 1: Demo Mode (No ADB Required)
```bash
# Run demo with placeholder screenshots
python3 demo_figma_generator.py
```

### Option 2: Real Screenshots (ADB Required)
```bash
# First, take real screenshots
python3 simple_enhanced_agent.py
# or
python3 enhanced_ai_agent.py

# Then generate Figma files
python3 figma_importer.py
```

### Option 3: Full Pipeline (ADB Required)
```bash
# Take screenshots and generate Figma files in one go
python3 figma_generator.py
```

## 📱 Page Types Recognized

### 📚 Onboarding
- **Keywords**: onboarding, welcome, tutorial, get started
- **Purpose**: First-time user experience flows
- **Screenshots**: Welcome screens, tutorial steps, permission requests

### 💳 Payment
- **Keywords**: payment, pay, subscribe, purchase, billing
- **Purpose**: Payment and subscription flows
- **Screenshots**: Pricing pages, payment forms, subscription plans

### 🏠 Home
- **Keywords**: home, main, dashboard
- **Purpose**: Main app interface
- **Screenshots**: Dashboard, main navigation, user interface

### ⚡ Features
- **Keywords**: feature, function, functionality
- **Purpose**: App features and functionality
- **Screenshots**: Feature screens, functionality demonstrations

### 📝 Input
- **Keywords**: input, email, form, signup
- **Purpose**: User input and forms
- **Screenshots**: Login forms, signup screens, input fields

## 🎨 Figma Import Methods

### Method 1: HTML Preview (Recommended)
1. Open `figma_output/screenshots_preview.html` in your browser
2. Right-click on any image → "Copy image" or "Save image as"
3. Import the copied/saved images into Figma
4. Use the organized layout as a reference for your Figma frames

### Method 2: JSON Import
1. Use `figma_frames.json` as a reference for frame structure
2. Manually create frames in Figma based on the JSON structure
3. Import screenshots and place them in the appropriate frames

### Method 3: Plugin Data
1. Use `figma_plugin_data.json` for custom Figma plugin development
2. Contains base64-encoded images and metadata
3. Can be processed by custom Figma plugins

## 🔧 Configuration

### Screenshot Settings
- **Resolution**: 1080x2400 (Android standard)
- **Format**: PNG
- **Naming**: `{package}_{page_type}_{step}_{timestamp}.png`

### Figma Frame Settings
- **App Frame Width**: 1200px
- **Screenshot Item Size**: 200x350px
- **Grid Layout**: Auto-fit with 20px gaps
- **Max Items per Page Type**: 6

## 📊 Output Structure

```
figma_output/
├── figma_plugin_data.json    # Plugin data with base64 images
├── figma_frames.json         # Figma frames JSON
└── screenshots_preview.html  # Interactive HTML preview

screenshots/
├── com.app1_onboarding_1_timestamp.png
├── com.app1_home_1_timestamp.png
├── com.app1_payment_1_timestamp.png
└── ...
```

## 🎯 Use Cases

### 1. App Design Analysis
- Compare different apps' onboarding flows
- Analyze payment page designs
- Study feature implementations

### 2. Documentation
- Create app flow documentation
- Generate design system references
- Build user journey maps

### 3. Presentation
- Create app comparison presentations
- Generate design portfolio materials
- Build client presentations

### 4. Research
- Conduct competitive analysis
- Study UI/UX patterns
- Analyze design trends

## 🔍 Features

### Interactive HTML Preview
- **Click to View**: Click any screenshot to view full-size
- **Copy to Clipboard**: Copy images directly to clipboard
- **Download**: Download individual screenshots
- **Responsive Design**: Works on desktop and mobile
- **Search & Filter**: Easy navigation through screenshots

### Figma Integration
- **Frame Structure**: Pre-organized frames for easy import
- **Metadata**: Includes screenshot metadata and timestamps
- **Base64 Encoding**: Images embedded for easy transfer
- **Grid Layout**: Organized grid layout for clean presentation

### Screenshot Organization
- **Automatic Categorization**: AI-powered page type detection
- **Duplicate Detection**: Prevents duplicate screenshots
- **Timestamp Tracking**: Chronological organization
- **Metadata Preservation**: Maintains screenshot information

## 🛠️ Customization

### Adding New Page Types
1. Modify the page type detection logic in the scripts
2. Add new keywords to the detection patterns
3. Update the HTML template to include new page types

### Changing Screenshot Layout
1. Modify the grid layout in `create_interactive_html()`
2. Adjust frame dimensions in `create_figma_frames_json()`
3. Update CSS styles for different layouts

### Custom Styling
1. Edit the CSS in the HTML template
2. Modify colors, fonts, and spacing
3. Add custom branding or logos

## 🐛 Troubleshooting

### Common Issues
1. **No Screenshots Found**: Run the AI agent first to generate screenshots
2. **ADB Not Found**: Install Android SDK platform-tools
3. **Permission Errors**: Check file permissions and directory access
4. **Image Loading Issues**: Verify screenshot files exist and are valid

### Debug Mode
- Add print statements to see detailed processing information
- Check the console output for error messages
- Verify file paths and permissions

## 📈 Performance

### Screenshot Processing
- **Speed**: ~2-3 seconds per screenshot
- **Memory**: ~50MB for 100 screenshots
- **Storage**: ~500KB per screenshot (PNG format)

### Figma Generation
- **Speed**: ~1-2 seconds for 100 screenshots
- **File Size**: ~1-2MB for HTML preview
- **Memory**: ~100MB peak during generation

## 🔮 Future Enhancements

### Planned Features
- **Figma Plugin**: Direct Figma plugin for seamless import
- **Auto-Import**: Automatic Figma import via API
- **Template System**: Customizable Figma templates
- **Batch Processing**: Process multiple apps simultaneously
- **Cloud Storage**: Integration with cloud storage services

### Advanced Features
- **AI Analysis**: Automatic UI/UX analysis
- **Design Recommendations**: AI-powered design suggestions
- **Export Formats**: Additional export formats (Sketch, Adobe XD)
- **Collaboration**: Team collaboration features

## 📞 Support

If you encounter any issues or have questions:
1. Check the console output for error messages
2. Verify your setup (ADB, Python packages, file permissions)
3. Review the generated files for any issues
4. Check the troubleshooting section above

## 🎉 Success!

Once you've generated your Figma files, you'll have:
- ✅ Organized screenshots by app and page type
- ✅ Interactive HTML preview for easy viewing
- ✅ Figma-compatible files for import
- ✅ Professional presentation of your app analysis

Happy designing! 🎨

