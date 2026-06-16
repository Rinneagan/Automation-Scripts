## 2026-06-16 - Adding Immediate Visual Feedback to CLI Scripts
**Learning:** Background logging is essential for debugging, but CLI users need immediate, visible feedback (like emojis and clear status messages) on stdout to understand what the script is doing in real-time. Without it, the script can appear unresponsive or opaque.
**Action:** Always include user-facing `print()` statements with visual cues (e.g., emojis) for key lifecycle events (start, stop, progress) alongside standard file-based logging in CLI applications.
