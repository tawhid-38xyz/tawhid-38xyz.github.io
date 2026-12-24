"""Sort the files in a folder into sub-folders by file type.

Usage:
    python organizer.py FOLDER          preview only, nothing is moved
    python organizer.py FOLDER --move   actually move the files
"""
import sys
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx", ".csv"},
    "Videos": {".mp4", ".mkv", ".mov"},
    "Audio": {".mp3", ".wav"},
    "Code": {".py", ".c", ".cpp", ".html"},
}


def category_of(file):
    """Return the folder name for a file, based on its extension."""
    for name, extensions in CATEGORIES.items():
        if file.suffix.lower() in extensions:
            return name
    return "Others"


def organize(folder, move):
    count = 0
    script = Path(__file__).resolve()
    for file in sorted(folder.iterdir()):
        # Skip folders, hidden files and this script itself
        if not file.is_file() or file.name.startswith(".") or file.resolve() == script:
            continue
        target = folder / category_of(file) / file.name
        if target.exists():
            print(f"Skipped (already exists): {file.name}")
            continue
        print(f"{file.name}  ->  {target.parent.name}/")
        if move:
            target.parent.mkdir(exist_ok=True)
            file.rename(target)
        count += 1
    print(f"\n{count} file(s) {'moved' if move else 'would be moved'}.")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    folder = Path(sys.argv[1])
    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        return
    organize(folder, "--move" in sys.argv)


if __name__ == "__main__":
    main()
