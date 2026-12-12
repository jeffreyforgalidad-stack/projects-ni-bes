# Projects by Jeffrey

Four Python projects built on Android using Termux and Pydroid3 — file management, backup automation, library management, and merge tracking.

## Projects

### 1. Linis - File Organizer 🧹
`linis-ni-bes/linis_v3.2_hybrid.py`

A safe file organizer for Android storage.

- Organizes files by category and by date
- Duplicate detection using MD5 hash, not just filename
- Safe rename: if a file already exists, only the duplicate is renamed with a timestamp
- Input validation: empty input re-prompts instead of using a default folder
- Built-in menu for cleaning + email backup

Run:
```bash
python linis-ni-bes/linis_v3.2_hybrid.py
python email-backup/email_backup.py
python library/library_final.py
python merge-tracker/merge_tracker_v6.py

## Tech Stack
- Python 3
- Termux (Android)
- Pydroid3 (Android)
- Git / GitHub
- Gmail SMTP

## Author
Jeffrey Forgalidad
Built on Android with Termux and Pydroid3, learning Python by building real tools.
