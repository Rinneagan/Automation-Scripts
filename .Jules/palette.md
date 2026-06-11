## 2024-05-24 - Provide Visual Feedback for CLI Tools
**Learning:** Headless CLI scripts that rely exclusively on background log files (`logging`) feel unresponsive and broken to users, as there is no visual indication that actions are taking place. This leads to user confusion and potentially abandoning the tool or re-running it unnecessarily.
**Action:** Always provide immediate visual feedback via `stdout` (e.g., `print()` statements) alongside background file logging. Use emojis as visual cues to help users quickly parse the CLI output and feel confident the tool is working.
