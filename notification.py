#!/usr/bin/env python3
"""
Notification Hook - Sends Claude notifications via Telegram
"""
import json
import sys
import subprocess
import datetime
import os

# Log script start
log_file = '/tmp/claude_telegram_notif.log'
with open(log_file, 'a') as f:
    f.write(f"\n--- Script started at {datetime.datetime.now()} ---\n")

try:
    # Read input from stdin
    input_data = json.load(sys.stdin)
    
    message = input_data.get('message', 'Claude Code needs your attention')
    full_response = input_data.get('response', '')  # Check if full response is available
    
    # Debug logging - log all available fields
    with open(log_file, 'a') as f:
        f.write(f"Notification received: {message}\n")
        f.write(f"Input data fields: {list(input_data.keys())}\n")
        if full_response:
            f.write(f"Full response available: {len(full_response)} chars\n")
    
    # Add emoji prefix based on message content
    if 'waiting' in message.lower() or 'input' in message.lower():
        notification_text = f"⏸️ {message}"
    elif 'permission' in message.lower() or 'confirm' in message.lower():
        notification_text = f"🔐 {message}"
    elif 'error' in message.lower() or 'failed' in message.lower():
        notification_text = f"⚠️ {message}"
    elif 'completed' in message.lower() or 'finished' in message.lower() or 'done' in message.lower():
        notification_text = f"✅ {message}"
    else:
        notification_text = f"🔔 {message}"
    
    # Append full response if available
    if full_response:
        notification_text += f"\n\n━━━━━━━━━━━━━━━━━━━━\n📝 Claude's Response:\n━━━━━━━━━━━━━━━━━━━━\n\n{full_response}"
    
    # Send via telegram using notify_human command
    # First try local notify_human.py (for per-project installation)
    local_notify = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notify_human.py")
    if os.path.exists(local_notify):
        notify_command = local_notify
    else:
        # Fall back to global installation
        notify_command = os.path.expanduser("~/claude-hooks/notify_human")
    
    with open(log_file, 'a') as f:
        f.write(f"Sending notification via: {notify_command}\n")
        
    try:
        result = subprocess.run(
            [notify_command, notification_text],
            capture_output=True,
            text=True,
            check=False
        )
        
        with open(log_file, 'a') as f:
            f.write(f"notify_human result: {result.returncode}\n")
            f.write(f"stdout: {result.stdout}\n")
            f.write(f"stderr: {result.stderr}\n")
            
        if result.returncode != 0:
            print(f"Notification failed: {result.stderr}", file=sys.stderr)
            sys.exit(1)
            
    except FileNotFoundError as e:
        with open(log_file, 'a') as f:
            f.write(f"notify_human not found: {e}\n")
        print(f"notify_human command not found: {e}", file=sys.stderr)
        sys.exit(1)
        
    except Exception as e:
        with open(log_file, 'a') as f:
            f.write(f"Notification error: {type(e).__name__}: {str(e)}\n")
        print(f"Notification error: {str(e)}", file=sys.stderr)
        sys.exit(1)
    
except Exception as e:
    with open(log_file, 'a') as f:
        f.write(f"Main exception: {type(e).__name__}: {str(e)}\n")
    print(f"Notification hook error: {str(e)}", file=sys.stderr)
    sys.exit(1)
    
# Log successful completion
with open(log_file, 'a') as f:
    f.write("Script completed successfully\n")