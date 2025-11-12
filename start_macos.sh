#!/bin/bash
# MacOS M4 Startup Script

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Check if pytz is installed
python3 -c "import pytz" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing required package: pytz"
    pip install pytz --break-system-packages -q
    echo ""
fi

# Remove any extended attributes that might block execution
xattr -c "$SCRIPT_DIR/macos_native.py" 2>/dev/null

# Open a new Terminal window with large size and run MacOS M4
osascript <<EOF
tell application "Terminal"
    activate
    set newWindow to do script "cd '$SCRIPT_DIR' && /usr/bin/python3 macos_native.py"
    set current settings of newWindow to settings set "Pro"
    -- Make window very large (centered on screen)
    -- Format: {left, top, right, bottom}
    set bounds of front window to {50, 50, 1870, 1150}
    set custom title of front window to "MacOS M4"
end tell
EOF
