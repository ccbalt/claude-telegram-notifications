#!/usr/bin/env python3
"""
Test script for the notification hook
"""
import json
import subprocess
import sys
import os

# Test different message types
test_messages = [
    {"message": "Test notification from Claude Code"},
    {"message": "Waiting for user input..."},
    {"message": "Permission required to continue"},
    {"message": "Error: Failed to build project"},
    {"message": "Task completed successfully!"},
    {"message": "Build finished and all tests passed"},
    {
        "message": "Task completed successfully!",
        "response": """I've successfully created a Telegram notification hook for Claude Code on your Raspberry Pi! Here's what I set up:

**Created files:**
- `~/.claude/hooks/notification.py` - The notification hook that sends messages via Telegram
- `~/.claude/hooks.json` - Configuration to register the hook with Claude Code  
- `test_notification.py` - Test script to verify functionality

**Features:**
- Reads JSON input from stdin (same as your macOS hook)
- Adds emoji prefixes based on message content:
  - ⏸️ for waiting/input messages
  - 🔐 for permission/confirm messages  
  - ⚠️ for error/failed messages
  - ✅ for completed/finished messages
  - 🔔 for general notifications
- Uses your existing `notify_human` command to send via Telegram
- Logs activity to `/tmp/claude_telegram_notif.log` for debugging

The hook has been tested successfully and should now send Claude Code notifications to your Telegram channel!"""
    }
]

print("Testing Claude notification hook...")
for i, test_data in enumerate(test_messages, 1):
    print(f"\nTest {i}: {test_data['message']}")
    
    try:
        # Run the notification hook
        result = subprocess.run(
            ['.claude/hooks/notification.py'] if os.path.exists('.claude/hooks/notification.py') else ['./notification.py'],
            input=json.dumps(test_data),
            text=True,
            capture_output=True,
            check=False
        )
        
        if result.returncode == 0:
            print("✓ Success")
        else:
            print(f"✗ Failed: {result.stderr}")
            
    except Exception as e:
        print(f"✗ Error: {e}")

print("\nCheck /tmp/claude_telegram_notif.log for detailed logs")
print("You should see the notifications in your Telegram channel!")