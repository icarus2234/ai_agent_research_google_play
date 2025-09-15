#!/bin/bash
# Enhanced AI Agent & Figma Generator - Installation Script for Unix/Linux/macOS

set -e  # Exit on any error

echo "🚀 Enhanced AI Agent & Figma Generator - Installation Script"
echo "============================================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# Check if Python 3 is installed
check_python() {
    print_info "Checking Python installation..."
    
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
        print_status "Python $PYTHON_VERSION found"
        
        # Check if version is 3.6 or higher
        if python3 -c 'import sys; exit(0 if sys.version_info >= (3, 6) else 1)'; then
            print_status "Python version is compatible (3.6+)"
        else
            print_error "Python 3.6 or higher is required. Current version: $PYTHON_VERSION"
            print_info "Please install Python 3.6+ from https://python.org"
            exit 1
        fi
    else
        print_error "Python 3 is not installed"
        print_info "Please install Python 3.6+ from https://python.org"
        exit 1
    fi
}

# Check if pip is installed
check_pip() {
    print_info "Checking pip installation..."
    
    if python3 -m pip --version &> /dev/null; then
        print_status "pip is available"
    else
        print_error "pip is not available"
        print_info "Installing pip..."
        curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
        python3 get-pip.py
        rm get-pip.py
        print_status "pip installed"
    fi
}

# Install Python dependencies
install_dependencies() {
    print_info "Installing Python dependencies..."
    
    if [ -f "requirements.txt" ]; then
        python3 -m pip install -r requirements.txt
        print_status "Dependencies installed successfully"
    else
        print_error "requirements.txt not found"
        exit 1
    fi
}

# Check for ADB (Android Debug Bridge)
check_adb() {
    print_info "Checking for ADB..."
    
    if command -v adb &> /dev/null; then
        print_status "ADB found in PATH"
        return 0
    fi
    
    # Check common ADB locations
    ADB_PATHS=(
        "$HOME/Library/Android/sdk/platform-tools/adb"  # macOS
        "$HOME/Android/Sdk/platform-tools/adb"          # Linux
        "/usr/local/bin/adb"
        "/opt/homebrew/bin/adb"
    )
    
    for path in "${ADB_PATHS[@]}"; do
        if [ -f "$path" ]; then
            print_status "ADB found at: $path"
            print_info "You may want to add this to your PATH:"
            print_info "export PATH=\"\$(dirname $path):\$PATH\""
            return 0
        fi
    done
    
    print_warning "ADB not found"
    print_info "To install ADB:"
    print_info "  macOS: brew install android-platform-tools"
    print_info "  Ubuntu/Debian: sudo apt install android-tools-adb"
    print_info "  Or download from: https://developer.android.com/studio/releases/platform-tools"
}

# Create necessary directories
create_directories() {
    print_info "Creating necessary directories..."
    
    mkdir -p screenshots
    mkdir -p figma_output
    mkdir -p apks
    
    print_status "Directories created"
}

# Make Python scripts executable
make_executable() {
    print_info "Making scripts executable..."
    
    chmod +x setup_and_run.py
    chmod +x enhanced_ai_agent.py
    chmod +x simple_enhanced_agent.py
    chmod +x generate_figma_from_existing.py
    chmod +x figma_importer.py
    chmod +x figma_generator.py
    
    print_status "Scripts made executable"
}

# Main installation function
main() {
    echo
    check_python
    check_pip
    install_dependencies
    create_directories
    make_executable
    check_adb
    
    echo
    echo "============================================================"
    print_status "Installation completed successfully!"
    echo
    print_info "Next steps:"
    print_info "1. Connect your Android device and enable USB debugging"
    print_info "2. Run: python3 setup_and_run.py"
    echo
    print_info "Optional: Set OPENAI_API_KEY environment variable for enhanced AI features"
    print_info "  export OPENAI_API_KEY='your-api-key-here'"
    echo
    print_info "For more information, see the README files in this directory"
}

# Run main function
main "$@"
