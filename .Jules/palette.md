## 2026-06-21 - CLI Visual Feedback vs Log Files
**Learning:** Pure backend CLI scripts that only log to files lack immediate user feedback, which can lead to users thinking the script is stalled or failing, especially during long-running tasks or startup.
**Action:** Always provide explicit visual feedback (like print statements with emojis) for key operations in CLI scripts, while keeping robust file-based logging for historical debugging.
