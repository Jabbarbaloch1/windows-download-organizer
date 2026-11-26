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
```

## ▶️ How to Use

**1. Start the organizer**

```powershell
python automate.py
```

You should see:

```text
Watching: C:\Users\YourName\Downloads
Press CTRL+C to stop.
```

**2. Download files as normal**

Leave the window open. Every file that lands in your Downloads folder is moved automatically:

```text
Moved: invoice.pdf -> Documents
Moved: photo.png -> Images
Moved: setup.exe -> Installers
Moved: data.xyz -> Others\XYZ
```

**3. Stop it**

Press `CTRL + C` in the terminal.

**Tips**

- If `python` isn't recognized, try `py automate.py`.
- Keep this project folder **outside** the top level of Downloads if you can (for example `Documents\Projects`), so the script never touches its own files.
- For hands-free use, see "Run Automatically at Startup" below.

## ⚙️ How It Works

1. Every 5 seconds the script scans the top level of your Downloads folder.
2. It skips folders, temp files (`.crdownload`, `.part`, ...) and files still being written.
3. It looks up the file extension and picks a category folder.
4. It creates the folder if needed and moves the file there.
5. If a file with the same name exists, it renames it to `name_1.ext`, `name_2.ext`, and so on.

## 🔧 Configuration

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
| Wrong folder for an extension | Move it to a different category in `CATEGORIES`.
