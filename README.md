# 🤖 Enhanced AI Agent & Figma Generator

> **Transform Android apps into Figma designs automatically!**

A powerful tool that intelligently captures screenshots from Android apps and generates professional Figma design files. Perfect for designers, developers, and product managers who want to quickly analyze and document mobile app interfaces.

## ✨ What Makes This Special

- 🧠 **AI-Powered Recognition**: Automatically identifies different page types (onboarding, forms, payments, features)
- 📱 **Smart Navigation**: Handles complex app flows without manual intervention
- 🎨 **Figma Integration**: Generates ready-to-import Figma files with proper layouts
- 🔄 **Duplicate Detection**: Avoids capturing redundant screenshots
- 🚀 **One-Command Setup**: Get started in minutes, not hours

## 🚀 Quick Start (2 Minutes!)

### 🎯 Super Simple Setup

**Step 1: Download & Install**
```bash
# Clone or download this repository
git clone <your-repo-url>
cd cli_adnroid_research

# One-command setup (macOS/Linux)
chmod +x install.sh && ./install.sh

# Or for Windows
install.bat
```

**Step 2: Connect & Run**
```bash
# Connect your Android device with USB debugging enabled
# Then run everything automatically:
python3 setup_and_run.py
```

**That's it!** 🎉 Your screenshots will be in `screenshots/` and Figma files in `figma_output/`

### 📋 Prerequisites Checklist

- [ ] **Python 3.6+** installed
- [ ] **Android device** with USB debugging enabled
- [ ] **USB cable** to connect device
- [ ] **Internet connection** (for AI features, optional)

### 🔧 Manual Setup (If Needed)

If the automatic setup doesn't work, here's the manual process:

1. **Install Python 3.6+** from [python.org](https://python.org)

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install ADB (Android Debug Bridge):**
   - **macOS:** `brew install android-platform-tools`
   - **Ubuntu/Debian:** `sudo apt install android-tools-adb`
   - **Windows:** Download from [Android Studio](https://developer.android.com/studio)

4. **Enable USB Debugging on Android:**
   - Go to Settings → About Phone → Tap "Build Number" 7 times
   - Go to Settings → Developer Options → Enable "USB Debugging"
   - Connect device via USB

5. **Run the tool:**
   ```bash
   python3 setup_and_run.py
   ```

## 🎯 How It Works

### 1. 🤖 AI-Powered Analysis
The tool uses advanced AI to analyze your Android app screenshots and automatically:
- **Identifies page types** (onboarding, forms, payments, features)
- **Navigates complex flows** without manual intervention
- **Detects duplicates** to avoid redundant screenshots
- **Captures at optimal moments** for best results

### 2. 📱 Smart Android Interaction
- **Automated tapping and swiping** through app interfaces
- **Form filling** with realistic test data
- **Payment page handling** (screenshots without completing transactions)
- **Feature exploration** to capture all app functionality

### 3. 🎨 Figma Integration
- **Automatic conversion** of screenshots to Figma-compatible formats
- **Layout analysis** and proper frame creation
- **Interactive preview** for easy review and import
- **Multiple export formats** for different use cases

## 🚀 Key Features

### 🧠 Intelligent Page Recognition
- **Onboarding Pages**: Detects welcome screens, tutorials, and setup flows
- **Input Forms**: Identifies email fields, text inputs, and registration forms
- **Payment Pages**: Recognizes subscription, purchase, and payment interfaces
- **Feature Pages**: Explores main app functionality and navigation

### 📸 Smart Screenshot Capture
- **Context-aware timing** for optimal screenshot quality
- **Duplicate prevention** using advanced image hashing
- **Batch processing** for efficient capture of multiple screens
- **High-resolution output** suitable for design work

### 🎨 Figma Export Options
- **Figma Plugin Data** - Direct import into Figma
- **Frames JSON** - Structured layout data
- **Interactive HTML Preview** - Review before importing
- **Organized by page type** - Easy navigation and analysis

## 🎯 Page Types Handled

### 📚 Onboarding Pages
- **Detection**: "Welcome", "Get Started", "Next", "Skip" buttons
- **Action**: Navigates through onboarding to find the main app
- **Behavior**: Taps next buttons, swipes through screens

### 📝 Input Forms
- **Detection**: Email fields, text inputs, forms
- **Action**: Adds `example@gmail.com` to email fields
- **Behavior**: Taps fields, types example data, submits forms

### 💳 Payment Pages
- **Detection**: "Pay", "Subscribe", "Purchase", price information
- **Action**: Takes screenshot and closes payment page
- **Behavior**: Screenshots payment UI, navigates away

### 🏠 Home/Feature Pages
- **Detection**: Main navigation, feature buttons, dashboard
- **Action**: Explores features and takes screenshots
- **Behavior**: Taps different areas, captures feature screenshots

## 🔧 Configuration

### Environment Variables
```bash
# Optional: For enhanced AI features
export OPENAI_API_KEY="your-api-key-here"

# Optional: Custom ADB path
export ADB_PATH="/path/to/adb"
```

### API Keys
- **OpenAI API Key** (optional): For enhanced AI page recognition
- **Without API Key**: Uses rule-based logic (still very effective)

## 💡 Usage Examples

### 🎯 Basic Usage
```bash
# Complete automated workflow
python3 setup_and_run.py
```

### 🔧 Advanced Usage
```bash
# Run only the AI agent (with OpenAI API)
python3 enhanced_ai_agent.py

# Run simple agent (no API key needed)
python3 simple_enhanced_agent.py

# Generate Figma from existing screenshots
python3 generate_figma_from_existing.py
```

### ⚙️ Configuration
```bash
# Set OpenAI API key for enhanced features
export OPENAI_API_KEY="your-api-key-here"

# Custom ADB path
export ADB_PATH="/path/to/adb"
```

## 📁 Project Structure

```
📦 Enhanced AI Agent & Figma Generator
├── 🤖 AI Agents
│   ├── enhanced_ai_agent.py          # Main AI agent with OpenAI integration
│   ├── simple_enhanced_agent.py      # Rule-based agent (no API key needed)
│   └── real_ai_agent.py              # Alternative AI implementation
├── 🎨 Figma Generation
│   ├── generate_figma_from_existing.py # Main Figma generation script
│   ├── figma_importer.py             # Figma file creation utilities
│   ├── figma_generator.py            # Figma generation logic
│   └── demo_figma_generator.py       # Demo and testing
├── 🚀 Setup & Installation
│   ├── setup_and_run.py              # Complete automated setup
│   ├── install.sh                    # Unix/Linux/macOS installer
│   ├── install.bat                   # Windows installer
│   └── requirements.txt              # Python dependencies
├── 📚 Documentation
│   ├── README.md                     # This file
│   ├── ENHANCED_AI_AGENT_README.md   # Detailed AI agent docs
│   └── FIGMA_GENERATION_README.md    # Figma generation docs
├── 📁 Output Directories
│   ├── screenshots/                  # Captured screenshots
│   ├── figma_output/                 # Generated Figma files
│   └── apks/                        # APK files (if any)
└── 🔧 Configuration
    ├── .gitignore                   # Git ignore rules
    ├── targets.txt                  # Target app configuration
    └── package.json                 # Node.js dependencies (if needed)
```

## 🛠️ Manual Usage

### Run Enhanced AI Agent Only
```bash
python3 enhanced_ai_agent.py
```

### Run Simple Agent (No API Key)
```bash
python3 simple_enhanced_agent.py
```

### Generate Figma from Existing Screenshots
```bash
python3 generate_figma_from_existing.py
```

## 📋 Prerequisites

### System Requirements
- **Python 3.6+**
- **Android device** with USB debugging enabled
- **ADB (Android Debug Bridge)**
- **Internet connection** (for OpenAI API, optional)

### Python Dependencies
- `appium-python-client` - Android automation
- `requests` - HTTP requests
- `Pillow` - Image processing
- `openai` - AI API integration (optional)

## 🔍 Troubleshooting

### 🚨 Common Issues & Solutions

#### 📱 Device Connection Problems
```bash
# Check if device is connected
adb devices

# If no devices shown:
# 1. Enable USB Debugging on your Android device
# 2. Allow USB debugging when prompted
# 3. Try a different USB cable
# 4. Restart ADB server:
adb kill-server
adb start-server
```

#### 🐍 Python Issues
```bash
# Check Python version (need 3.6+)
python3 --version

# If Python not found, install from python.org
# Reinstall dependencies if needed:
pip install -r requirements.txt --force-reinstall

# If permission errors on macOS/Linux:
chmod +x *.py
chmod +x install.sh
```

#### 🔑 API Key Issues
```bash
# If you get OpenAI API errors:
# 1. Get API key from https://platform.openai.com/api-keys
# 2. Set environment variable:
export OPENAI_API_KEY="your-api-key-here"

# Or use the simple agent (no API key needed):
python3 simple_enhanced_agent.py
```

#### 📸 Screenshot Issues
- **No screenshots taken**: Check if app is open and visible on device
- **Blurry screenshots**: Ensure device screen is on and app is in foreground
- **Permission denied**: Check if ADB has proper permissions

#### 🎨 Figma Generation Issues
- **No Figma files**: Ensure screenshots exist in `screenshots/` directory
- **Empty Figma files**: Check if screenshots are valid image files
- **Import errors**: Try the HTML preview first to verify content

### 🆘 Getting Help

1. **Check the logs** - Look for error messages in the terminal output
2. **Verify prerequisites** - Ensure Python, ADB, and device are properly set up
3. **Try simple mode** - Use `simple_enhanced_agent.py` if AI features fail
4. **Check device connection** - Ensure Android device is properly connected
5. **Review documentation** - Check the detailed README files for specific components

## 📖 Advanced Usage

### Custom Page Detection
Modify the page detection logic in `enhanced_ai_agent.py` or `simple_enhanced_agent.py` to handle specific app patterns.

### Custom Figma Templates
Edit `figma_importer.py` to customize the Figma file generation and styling.

### Batch Processing
Use the scripts in a batch processing workflow for multiple apps or devices.

## 🎉 What's Next?

### 🚀 After Running the Tool

1. **Review Screenshots**: Check the `screenshots/` directory for captured images
2. **Import to Figma**: Use the files in `figma_output/` to import into Figma
3. **Analyze Results**: Use the HTML preview to review before importing
4. **Iterate**: Run again with different apps or settings

### 🎨 Figma Import Process

1. **Open Figma** and create a new file
2. **Import the JSON**: Use `figma_frames.json` for direct import
3. **Use Plugin Data**: Import `figma_plugin_data.json` with Figma plugins
4. **Review HTML Preview**: Open `screenshots_preview.html` in browser first

### 🔧 Customization Options

- **Modify page detection** for specific app patterns
- **Adjust screenshot timing** for better quality
- **Customize Figma templates** for your design system
- **Add new page types** for specialized workflows

## 🤝 Contributing

We welcome contributions! Here's how to get involved:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes** and test thoroughly
4. **Commit your changes**: `git commit -m 'Add amazing feature'`
5. **Push to the branch**: `git push origin feature/amazing-feature`
6. **Open a Pull Request**

### 🐛 Reporting Issues

Found a bug? Please report it:
1. Check existing issues first
2. Provide detailed reproduction steps
3. Include system information (OS, Python version, device model)
4. Attach relevant logs and screenshots

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support & Community

### 📚 Documentation
- **Main README**: This file (overview and quick start)
- **AI Agent Docs**: `ENHANCED_AI_AGENT_README.md` (detailed AI features)
- **Figma Docs**: `FIGMA_GENERATION_README.md` (Figma generation details)

### 🆘 Getting Help
1. **Check troubleshooting** section above
2. **Review documentation** files
3. **Try simple mode** if AI features fail
4. **Open an issue** for bugs or feature requests
5. **Join discussions** in the repository

### 🌟 Show Your Support
- ⭐ **Star the repository** if you find it useful
- 🐛 **Report bugs** to help improve the tool
- 💡 **Suggest features** for future enhancements
- 📢 **Share with others** who might benefit

---

**Happy designing!** 🎨✨

*Transform your Android apps into beautiful Figma designs with just one command.*
