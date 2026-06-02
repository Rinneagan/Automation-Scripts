## 2024-06-02 - Added visual feedback to CLI tool

**Learning:** CLI scripts that only write to log files are opaque to users and lack immediate feedback. The lack of terminal output makes it unclear if the script is running, blocked, or finished.

**Action:** When working on CLI scripts, always provide helpful `print()` statements to stdout (preferably with clear emojis or visual cues) so the user gets instant feedback alongside any formal logging.
