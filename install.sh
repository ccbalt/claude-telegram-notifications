#!/bin/bash
# Quick installation script for Claude Telegram Notifications

set -e

echo "🚀 Installing Claude Telegram Notifications..."

# Check if we're in a git repository
if [ ! -d ".git" ]; then
    echo "⚠️  Warning: Current directory is not a git repository"
fi

# Create .claude/hooks directory
echo "📁 Creating .claude/hooks directory..."
mkdir -p .claude/hooks/

# Copy hook files
echo "📋 Copying hook files..."
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cp "$SCRIPT_DIR/notification.py" .claude/hooks/
cp "$SCRIPT_DIR/notify_human.py" .claude/hooks/
chmod +x .claude/hooks/*.py

# Handle hooks.json
if [ -f ".claude/hooks.json" ]; then
    echo "📝 Found existing .claude/hooks.json"
    echo "⚠️  Please manually add this to your .claude/hooks.json:"
    echo ""
    echo '  "notification": {'
    echo '    "command": ".claude/hooks/notification.py",'
    echo '    "description": "Send notifications via Telegram"'
    echo '  }'
    echo ""
else
    echo "📝 Creating .claude/hooks.json..."
    cp "$SCRIPT_DIR/hooks.json" .claude/
fi

# Handle .env file
if [ ! -f ".env" ]; then
    echo "🔐 Creating .env file from template..."
    cp "$SCRIPT_DIR/.env.example" .env
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your Telegram credentials:"
    echo "  - TELEGRAM_BOT_TOKEN=your_bot_token_here"
    echo "  - TELEGRAM_CHANNEL_ID=your_channel_id_here"
else
    echo "✅ .env file already exists"
fi

echo ""
echo "✅ Installation complete!"
echo ""
echo "📱 Next steps:"
echo "1. Edit .env with your Telegram bot token and channel ID"
echo "2. Test with: python3 .claude/hooks/test_notification.py"
echo ""
echo "Need help setting up Telegram? Check the README.md for detailed instructions."