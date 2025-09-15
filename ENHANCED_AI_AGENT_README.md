# Enhanced AI Agent CLI Tools

This directory contains enhanced AI agent tools that can recognize different page types and handle them accordingly.

## Features

### 🤖 Enhanced AI Agent (`enhanced_ai_agent.py`)
- **Page Type Recognition**: Uses OpenAI Vision API to analyze screenshots and determine page types
- **Onboarding Handling**: Finds the end of onboarding flows
- **Input Field Handling**: Automatically adds `example@gmail.com` to email fields
- **Payment Page Handling**: Takes screenshots and closes payment pages
- **Feature Exploration**: Takes screenshots of app features and detects duplicates
- **Duplicate Detection**: Uses image hashing to avoid taking duplicate screenshots

### 🔧 Simple Enhanced Agent (`simple_enhanced_agent.py`)
- **Rule-based Logic**: Uses simple rules instead of AI API calls
- **Same Features**: All the same functionality as the enhanced version
- **No API Key Required**: Works without OpenAI API key
- **Faster**: No network calls, faster execution

## Page Types Recognized

### 📚 Onboarding
- **Indicators**: "Welcome", "Get Started", "Next", "Skip", "Continue", progress dots
- **Action**: Navigate through onboarding to find the end
- **Behavior**: Taps next buttons, swipes through screens, skips when possible

### 📝 Input Required
- **Indicators**: Email input fields, text input areas, forms
- **Action**: Adds `example@gmail.com` to email fields
- **Behavior**: Taps on input fields, types example email, submits form

### 💳 Payment
- **Indicators**: "Pay", "Subscribe", "Purchase", "Buy", "Upgrade", price information
- **Action**: Takes screenshot and closes payment page
- **Behavior**: Screenshots payment page, tries to close using back/home buttons

### 🏠 Home/Features
- **Indicators**: Main navigation, feature buttons, dashboard, app functionality
- **Action**: Explores features and takes screenshots
- **Behavior**: Taps on different areas, takes screenshots, detects duplicates

## Usage

### Prerequisites
1. Android device connected via ADB
2. Python 3.6+
3. Required packages: `pip install requests pillow`
4. (Optional) OpenAI API key for enhanced version

### Setup
1. Make sure your Android device is connected and ADB is working
2. Add app package names to `targets.txt` (one per line)
3. Create screenshots directory: `mkdir screenshots`

### Running the Enhanced AI Agent
```bash
# Set OpenAI API key (optional, will use fallback if not set)
export OPENAI_API_KEY='your-key-here'

# Run the enhanced AI agent
python3 enhanced_ai_agent.py
```

### Running the Simple Enhanced Agent
```bash
# No API key required
python3 simple_enhanced_agent.py
```

## Configuration

### targets.txt
Add your app package names, one per line:
```
com.example.app1
com.example.app2
com.example.app3
```

### Screenshots
Screenshots are saved in the `screenshots/` directory with descriptive names:
- `{package}_step_{number}_{timestamp}.png` - General navigation steps
- `{package}_onboarding_{timestamp}.png` - Onboarding screens
- `{package}_payment_{timestamp}.png` - Payment pages
- `{package}_home_{timestamp}.png` - Home page
- `{package}_feature_{number}_{timestamp}.png` - Feature screenshots

## How It Works

### 1. App Launch
- Checks if app is installed
- Launches app using ADB monkey command
- Waits for app to load

### 2. Page Analysis
- Takes screenshot of current screen
- Analyzes page type using AI (enhanced) or rules (simple)
- Determines appropriate action

### 3. Action Execution
- **Onboarding**: Taps next/skip buttons, swipes through screens
- **Input**: Types example email in input fields
- **Payment**: Screenshots and closes payment page
- **Home**: Explores features and takes screenshots

### 4. Duplicate Detection
- Calculates MD5 hash of each screenshot
- Compares with previous screenshots
- Skips duplicate screenshots
- Tries to navigate to different areas if duplicates detected

### 5. Navigation
- Uses ADB commands to interact with device
- Taps, swipes, types text, presses back/home
- Handles different screen sizes automatically

## Troubleshooting

### Common Issues
1. **ADB not found**: Make sure Android SDK platform-tools are in PATH
2. **Device not detected**: Check USB debugging is enabled
3. **App not installed**: Verify package names in targets.txt
4. **API errors**: Check OpenAI API key and internet connection

### Debug Mode
Add print statements or modify the code to see more detailed output about what the agent is doing.

## Customization

### Adding New Page Types
1. Modify the `analyze_page_type_with_ai()` function
2. Add new page type handling in `execute_page_action()`
3. Create new handler functions for the page type

### Modifying Actions
1. Edit the action execution functions
2. Adjust coordinates and timing
3. Add new interaction methods

### Changing Email
Modify the `type_text("example@gmail.com")` calls to use a different email address.

## Examples

### Basic Usage
```bash
# Run simple version
python3 simple_enhanced_agent.py

# Run enhanced version with AI
export OPENAI_API_KEY='your-key'
python3 enhanced_ai_agent.py
```

### Custom Targets
```bash
# Create custom targets file
echo "com.whatsapp" > my_targets.txt
echo "com.instagram" >> my_targets.txt

# Modify the script to use custom targets file
# Change targets_file = "targets.txt" to targets_file = "my_targets.txt"
```

## Output

The agent will provide detailed console output showing:
- Page type detection
- Actions being taken
- Screenshot information
- Progress through different page types
- Final summary of completed tasks

Screenshots are organized by app package name and include timestamps for easy identification.
