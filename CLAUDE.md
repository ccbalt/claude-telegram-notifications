# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a Python-based notification system that integrates with Claude Code hooks to send Telegram notifications when Claude needs user attention or completes tasks.

## Key Components

- `notification.py` - Main hook script that processes Claude Code notification events and sends them via Telegram
- `hooks.json` - Configuration file that registers the notification hook with Claude Code
- `test_notification.py` - Test script for verifying the notification system works correctly

## Development Commands

### Testing
```bash
python3 test_notification.py
```

### Debugging
Check logs at `/tmp/claude_telegram_notif.log` for troubleshooting notification issues.

## Architecture Notes

The notification system works as follows:
1. Claude Code sends JSON data to the hook via stdin
2. The hook parses the message and adds appropriate emoji prefixes
3. Messages are sent to Telegram using the `~/claude-hooks/notify_human` command
4. All activity is logged for debugging purposes

## Important Considerations

- The system depends on the `notify_human` command being available at `~/claude-hooks/notify_human`
- Telegram credentials must be properly configured in the environment
- The hook script must be executable and placed in `~/.claude/hooks/` directory for Claude Code to use it
- These source files serve as templates that should be copied to the appropriate locations during installation