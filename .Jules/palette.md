## 2024-07-08 - Added Visual Feedback to CLI Scripts
**Learning:** Background CLI scripts that only use file-based logging can appear frozen or unresponsive to users, leading to a poor UX and potential premature termination.
**Action:** Always provide immediate visual feedback via `stdout` (e.g., using print statements with emojis) for long-running scripts or batch operations to reassure the user that the program is functioning correctly.
