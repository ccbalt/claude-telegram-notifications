#!/usr/bin/env python3
"""
Claude notification hook for sending Telegram messages.
This script sends a notification to Telegram when Claude needs human attention.
"""

import os
import sys
import json
import time
import requests
from typing import Optional

def load_env():
    """Load environment variables from .env file"""
    # Try local .env first (for per-project setup)
    env_paths = [
        os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.env'),  # Parent directory
        '.env',  # Current directory
        os.path.expanduser("~/.env")  # Home directory
    ]
    
    for env_path in env_paths:
        if os.path.exists(env_path):
            with open(env_path, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        os.environ[key] = value
                break  # Stop after loading the first .env file found

def send_telegram_message(message: str, parse_mode: str = "Markdown") -> bool:
    """Send a message via Telegram bot API"""
    load_env()
    
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHANNEL_ID")
    
    if not bot_token or not chat_id:
        print("Error: Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHANNEL_ID", file=sys.stderr)
        return False
    
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": parse_mode,
        "disable_notification": False
    }
    
    max_retries = 3
    retry_delay = 1
    
    for attempt in range(max_retries):
        try:
            response = requests.post(url, json=payload, timeout=30)
            
            if response.status_code == 200:
                print(f"Notification sent successfully")
                return True
            elif response.status_code == 429:
                # Rate limited
                print(f"Rate limited, waiting 60 seconds...", file=sys.stderr)
                time.sleep(60)
            else:
                print(f"Telegram API error: {response.status_code} - {response.text}", file=sys.stderr)
                
        except Exception as e:
            print(f"Failed to send notification: {e}", file=sys.stderr)
        
        if attempt < max_retries - 1:
            time.sleep(retry_delay)
            retry_delay *= 2
    
    return False

def main():
    """Main entry point for the notification hook"""
    # Read the message from command line args or stdin
    if len(sys.argv) > 1:
        # Message provided as command line argument
        message = " ".join(sys.argv[1:])
    else:
        # Read from stdin (for pipe usage)
        message = sys.stdin.read().strip()
    
    if not message:
        message = "🔔 Claude needs your attention!"
    
    # Format the message with timestamp
    from datetime import datetime
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    formatted_message = f"🤖 *Claude Notification*\n\n{message}\n\n⏰ {timestamp}"
    
    # Send the notification
    success = send_telegram_message(formatted_message)
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()