# Claude Telegram Notifications

A notification system for Claude Code that sends messages to Telegram when Claude needs your attention or completes tasks.

## Overview

This repository provides a notification hook for [Claude Code](https://claude.ai/code) that integrates with Telegram, allowing you to receive real-time notifications on your phone or desktop. Perfect for long-running tasks, permission requests, or when Claude needs your input.

## Features

- Real-time Telegram notifications from Claude Code
- Emoji prefixes based on message content:
  - ⏸️ Waiting/input messages
  - 🔐 Permission/confirmation requests  
  - ⚠️ Error/failure alerts
  - ✅ Task completion notifications
  - 🔔 General notifications
- Full Claude response included in notifications (when available)
- Debug logging to `/tmp/claude_telegram_notif.log`
- Works with Claude Code's hook system

## Prerequisites

- Python 3.6+
- Claude Code installed and configured
- A Telegram account

## Setup Telegram Bot and Channel

### 1. Create a Telegram Bot

1. Open Telegram and search for **@BotFather**
2. Send `/newbot` and follow the prompts
3. Choose a name for your bot (e.g., "Claude Notifications")
4. Choose a username for your bot (must end in `bot`)
5. Save the API token you receive (format: `123456789:AAHdqTcvCH1vGWJxfSeofSAs0K5PALDsaw`)

### 2. Create a Telegram Channel/Group

1. Create a new group in Telegram (can be private)
2. Add your bot as an administrator
3. Send a test message to the group

### 3. Get the Channel ID

1. Open [Telegram Web](https://web.telegram.org/k/)
2. Navigate to your group
3. Look at the URL - it will contain the channel ID
   - Example: `https://web.telegram.org/k/#-123456789`
   - Your channel ID is `-123456789` (including the minus sign)

### 4. Configure Environment Variables

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your credentials:
   ```
   TELEGRAM_BOT_TOKEN=123456789:AAHdqTcvCH1vGWJxfSeofSAs0K5PALDsaw
   TELEGRAM_CHANNEL_ID=-123456789
   ```

## Installation

You can install this either globally (for all projects) or per-project.

### Quick Start - Per-Project Installation (Recommended)

#### Option 1: Automated Installation (Easiest)

```bash
# Clone this repository
git clone https://github.com/YOUR_USERNAME/claude-telegram-notifications.git

# Navigate to your project and run the install script
cd /path/to/your/project
/path/to/claude-telegram-notifications/install.sh

# Edit .env with your Telegram credentials
nano .env
```

#### Option 2: Manual Installation

1. **Clone this repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/claude-telegram-notifications.git
   ```

2. **Copy files to your project**
   ```bash
   # Navigate to your project directory
   cd /path/to/your/project

   # Copy the hook files into .claude/hooks folder
   mkdir -p .claude/hooks/
   cp /path/to/claude-telegram-notifications/notification.py .claude/hooks/
   cp /path/to/claude-telegram-notifications/notify_human.py .claude/hooks/
   chmod +x .claude/hooks/*.py
   ```

3. **Add hook configuration**
   
   If you already have a `.claude/hooks.json` file, add this entry:
   ```json
   {
     "notification": {
       "command": ".claude/hooks/notification.py",
       "description": "Send notifications via Telegram"
     }
   }
   ```
   
   If you don't have one yet, copy the provided one:
   ```bash
   cp /path/to/claude-telegram-notifications/hooks.json .claude/
   ```

4. **Configure your Telegram credentials**
   ```bash
   # Copy the example env file to your project root
   cp /path/to/claude-telegram-notifications/.env.example .env
   
   # Edit .env and add your bot token and channel ID
   # TELEGRAM_BOT_TOKEN=your_bot_token_here
   # TELEGRAM_CHANNEL_ID=your_channel_id_here
   ```

That's it! Both `notification.py` and `notify_human.py` have been copied to your project's `.claude/hooks/` directory.

### Option B: Global Installation

For a system-wide installation that works across all projects:

```bash
# Copy to your home Claude directory
mkdir -p ~/.claude/hooks/
cp notification.py notify_human.py ~/.claude/hooks/
chmod +x ~/.claude/hooks/*.py

# Add to global hooks.json
cp hooks.json ~/.claude/

# Set up global environment file
cp .env.example ~/.env
```

### Verify the Installation

```bash
# Test from the claude-telegram-notifications directory
python3 test_notification.py

# Or test directly
python3 .claude/hooks/notify_human.py "Test notification!"
```

You should receive test notifications in your Telegram channel!

## Usage

Once installed, Claude Code will automatically send notifications to your Telegram channel when:

- Claude is waiting for user input
- Permission is required to continue
- An error occurs during execution
- A task is completed successfully
- Any other notification event is triggered

## Repository Structure after installation in your project:
```
your-project/
├── .claude/
│   ├── hooks/
│   │   ├── notification.py
│   │   └── notify_human.py
│   └── hooks.json
└── .env               # Your Telegram credentials
```

## Troubleshooting

### Notifications not working?

1. **Check the logs:**
   ```bash
   tail -f /tmp/claude_telegram_notif.log
   ```

2. **Verify environment variables:**
   ```bash
   # Should show your bot token and channel ID
   grep TELEGRAM ~/.env
   ```

3. **Test the notify_human command directly:**
   ```bash
   ~/claude-hooks/notify_human "Test message"
   ```

4. **Ensure bot has admin permissions:**
   - Go to your Telegram group settings
   - Check that your bot is listed as an administrator

5. **Check file permissions:**
   ```bash
   ls -la ~/.claude/hooks/notification.py  # Should be executable
   ```