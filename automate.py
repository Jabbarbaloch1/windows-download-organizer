
import os
import time
import shutil
from pathlib import Path

# Your Windows Downloads folder
DOWNLOADS = Path.home() / "Downloads"

# File categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Installers": [".exe", ".msi"],
    "Code": [".py", ".js", ".html", ".css", ".php", ".java", ".json"],
}

TEMP_EXTENSIONS = {
    ".crdownload", ".part", ".tmp", ".download"
}


def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category
    return "Others"


def unique_path(destination):
    if not destination.exists():
        return destination

    counter = 1
    while True:
        new_path = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        if not new_path.exists():
            return new_path
        counter += 1


def organize():
    for file in DOWNLOADS.iterdir():

        # Only organize files, not folders
        if not file.is_file():
            continue

        # Ignore temporary download files
        if file.suffix.lower() in TEMP_EXTENSIONS:
            continue

        # Wait until the file size is stable
        try:
            size1 = file.stat().st_size
            time.sleep(1)
            size2 = file.stat().st_size

            if size1 != size2:
                continue

            category = get_category(file.suffix.lower())

            folder = DOWNLOADS / category
            folder.mkdir(exist_ok=True)

            destination = unique_path(folder / file.name)

            shutil.move(str(file), str(destination))

            print(f"Moved: {file.name} -> {category}")

        except (PermissionError, FileNotFoundError):
            continue


print("Download Organizer is running...")
print("Press CTRL+C to stop.")

while True:
    organize()
    time.sleep(5)
