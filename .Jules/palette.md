## 2024-06-12 - Immediate stdout feedback in CLI background operations
**Learning:** Background file operations in CLI scripts require immediate stdout feedback. Without visual cues, users often think a process has stalled or failed, especially when there's no UI. Relying solely on log files is insufficient for good CLI UX.
**Action:** Always add simple `print()` statements with emojis alongside background `logging` to provide immediate, friendly visual feedback for users during long-running or silent CLI processes.
