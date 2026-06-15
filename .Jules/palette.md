## 2024-06-15 - Importance of stdout feedback in CLI tools
**Learning:** For background CLI tools (like a file watcher), the command line standard output *is* the user interface. Background-only logging with no console output leaves users wondering if the app is actually working or silently failing. Emojis can significantly enhance the scannability of terminal output.
**Action:** Always provide immediate `print()` feedback with distinct visual cues (like emojis) for background scripts so users feel confident the tool is actively running and functioning as expected.
