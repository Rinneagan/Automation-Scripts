## 2024-03-24 - CLI Output Feedback
**Learning:** CLI tools need immediate standard output feedback for good UX, even when background logging is present. Users should not have to inspect a log file to know if the tool is doing anything.
**Action:** Always add print statements (preferably with emojis for visual cues) alongside logging statements for key user-facing actions in CLI scripts.
