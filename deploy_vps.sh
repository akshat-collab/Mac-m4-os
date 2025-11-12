#!/bin/bash
# Deploy MacOS M4 to a VPS server via SSH

if [ -z "$1" ]; then
    echo "Usage: ./deploy_vps.sh user@server.com"
    exit 1
fi

SERVER=$1
REMOTE_DIR="~/macos-m4"

echo "🚀 Deploying MacOS M4 to $SERVER..."

# Create remote directory
ssh $SERVER "mkdir -p $REMOTE_DIR"

# Copy files
echo "📦 Copying files..."
scp macos_native.py start_macos.sh README_NATIVE.md $SERVER:$REMOTE_DIR/

# Install dependencies and make executable
echo "⚙️  Setting up on remote server..."
ssh $SERVER "cd $REMOTE_DIR && \
    chmod +x macos_native.py start_macos.sh && \
    python3 -c 'import pytz' 2>/dev/null || pip3 install pytz --user"

echo "✅ Deployment complete!"
echo ""
echo "To run on remote server:"
echo "  ssh $SERVER -t 'cd $REMOTE_DIR && ./start_macos.sh'"
echo ""
echo "Or add to PATH:"
echo "  ssh $SERVER 'echo \"export PATH=\\\$PATH:$REMOTE_DIR\" >> ~/.bashrc'"

