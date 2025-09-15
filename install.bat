@echo off
REM Enhanced AI Agent & Figma Generator - Installation Script for Windows

echo 🚀 Enhanced AI Agent ^& Figma Generator - Installation Script
echo ============================================================
echo.

REM Check if Python is installed
echo ℹ️  Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed
    echo ℹ️  Please install Python 3.6+ from https://python.org
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% found

REM Check Python version (basic check)
python -c "import sys; exit(0 if sys.version_info >= (3, 6) else 1)" >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python 3.6 or higher is required
    echo ℹ️  Current version: %PYTHON_VERSION%
    pause
    exit /b 1
)
echo ✅ Python version is compatible (3.6+)

REM Check if pip is available
echo.
echo ℹ️  Checking pip installation...
python -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip is not available
    echo ℹ️  Installing pip...
    curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
    python get-pip.py
    del get-pip.py
    echo ✅ pip installed
) else (
    echo ✅ pip is available
)

REM Install Python dependencies
echo.
echo ℹ️  Installing Python dependencies...
if exist requirements.txt (
    python -m pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo ❌ Failed to install dependencies
        pause
        exit /b 1
    )
    echo ✅ Dependencies installed successfully
) else (
    echo ❌ requirements.txt not found
    pause
    exit /b 1
)

REM Create necessary directories
echo.
echo ℹ️  Creating necessary directories...
if not exist screenshots mkdir screenshots
if not exist figma_output mkdir figma_output
if not exist apks mkdir apks
echo ✅ Directories created

REM Check for ADB
echo.
echo ℹ️  Checking for ADB...
where adb >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  ADB not found in PATH
    echo ℹ️  To install ADB:
    echo ℹ️  1. Install Android Studio from https://developer.android.com/studio
    echo ℹ️  2. Or download Platform Tools from https://developer.android.com/studio/releases/platform-tools
    echo ℹ️  3. Add the platform-tools directory to your PATH
) else (
    echo ✅ ADB found in PATH
)

echo.
echo ============================================================
echo ✅ Installation completed successfully!
echo.
echo ℹ️  Next steps:
echo ℹ️  1. Connect your Android device and enable USB debugging
echo ℹ️  2. Run: python setup_and_run.py
echo.
echo ℹ️  Optional: Set OPENAI_API_KEY environment variable for enhanced AI features
echo ℹ️  set OPENAI_API_KEY=your-api-key-here
echo.
echo ℹ️  For more information, see the README files in this directory
echo.
pause
