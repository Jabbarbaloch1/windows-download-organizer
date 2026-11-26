# 🗂️ Windows Download Organizer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078D6?logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

A lightweight Python script that watches your Downloads folder and automatically sorts every file into the right category folder. No dependencies, no setup beyond Python.

## ✨ Features

- Sorts **every file type**. Unknown extensions go to `Others/<EXT>`.
- 14 built-in categories (images, documents, videos, code, security files, and more)
- Skips incomplete downloads (`.crdownload`, `.part`, `.tmp`, ...)
- Waits until a file has finished downloading before moving it
- Never overwrites: duplicates become `file_1.pdf`, `file_2.pdf`, ...
- Ignores system files like `desktop.ini` and hidden files
- Only moves files. It never deletes anything and never touches existing folders.
- Zero dependencies (standard library only)

## 📁 Folder Structure

```text
Downloads/
├── Images/
├── Documents/
├── Spreadsheets/
├── Presentations/
├── Videos/
├── Audio/
├── Archives/
├── Installers/
├── Code/
├── Fonts/
├── Databases/
├── Torrents/
├── Design/
├── Security/
├── No Extension/
└── Others/
    ├── DAT/
    └── LOG/
```

## 📋 Supported Categories

| Category | Example extensions |
|---|---|
| Images | `.jpg` `.png` `.gif` `.svg` `.webp` `.psd` |
| Documents | `.pdf` `.docx` `.txt` `.md` `.epub` |
| Spreadsheets | `.xlsx` `.csv` `.ods` |
| Presentations | `.pptx` `.ppt` `.odp` |
| Videos | `.mp4` `.mkv` `.avi` `.mov` |
| Audio | `.mp3` `.wav` `.flac` `.m4a` |
| Archives | `.zip` `.rar` `.7z` `.tar` `.iso` |
| Installers | `.exe` `.msi` `.apk` |
| Code | `.py` `.js` `.html` `.php` `.json` `.ps1` |
| Fonts | `.ttf` `.otf` `.woff2` |
| Databases | `.db` `.sqlite` `.mdb` |
| Security | `.pcap` `.pem` `.ovpn` `.ova` `.vmdk` |
| Others | everything else, grouped by extension |

## 🛠️ Requirements

- Windows 10 or 11
- [Python 3.8+](https://www.python.org/downloads/) (tick **Add python.exe to PATH** during install)

## 🚀 Installation

```powershell
git clone https://github.com/Jabbarbaloch1/windows-download-organizer.git
cd windows-download-organizer
python automate.py
```

Press `CTRL + C` to stop.

## ⚙️ Configuration

Open `automate.py` and edit the settings at the top:

| Setting | Default | Purpose |
|---|---|---|
| `SCAN_EVERY` | `5` | Seconds between scans |
| `SETTLE_TIME` | `3` | Seconds a file must be untouched before it is moved |
| `CATEGORIES` | see file | Add or change extensions and folders |

Example: to put `.log` files in their own folder, add this line to `CATEGORIES`:

```python
"Logs": {".log"},
```

## 🔁 Run Automatically at Startup

1. Rename `automate.py` to `automate.pyw` (runs with no console window).
2. Press `Win + R`, type `shell:startup`, press Enter.
3. Put a shortcut to `automate.pyw` in that folder.

To stop it later, end `pythonw.exe` in Task Manager.

## ❓ Troubleshooting

| Problem | Fix |
|---|---|
| `Python was not found` | Install Python and tick **Add to PATH**, then open a new terminal. Or try `py automate.py`. |
| Files aren't moving | They may still be downloading or open in another program. They are retried every scan. |
| Wrong folder for an extension | Move it to a different category in `CATEGORIES`. |

## 🗺️ Roadmap

- [ ] GUI
- [ ] Activity log file
- [ ] Config file (no code edits needed)
- [ ] Optional sorting by date

## 🤝 Contributing

Issues and pull requests are welcome. Fork the repo, make your change, and open a PR.

## 📜 License

Released under the [MIT License](LICENSE). Add a `LICENSE` file via GitHub: **Add file > Create new file > name it `LICENSE`** and pick the MIT template.

## 👤 Author

**Abdul Jabbar** ([@Jabbarbaloch1](https://github.com/Jabbarbaloch1))
