import os
from pathlib import Path

# Base directory (current working directory)
BASE_DIR = Path.cwd() / "test_files"

DRY_RUN = False

# Files that must NEVER be moved
EXCLUDED_FILES = {
    "organizer.py",
    "README.md",
    ".gitignore"
}

# File category mapping
FILE_CATEGORIES = {
    "Documents": [".txt", ".pdf"],
    "Images": [".jpg", ".png", ".jpeg"],
    "Data": [".csv"]
}


def get_category(file_path):
    for category, extensions in FILE_CATEGORIES.items():
        if file_path.suffix.lower() in extensions:
            return category
    return "Others"


def organize_files():
    for item in BASE_DIR.iterdir():
        if item.is_dir():
            continue

        print(f"[SCAN] {item.name}")


        # Skip protected project files
        if item.name in EXCLUDED_FILES:
            continue

        if item.is_file():
            category = get_category(item)
            target_dir = BASE_DIR / category
            target_dir.mkdir(exist_ok=True)

            target_path = target_dir / item.name

            if DRY_RUN:
                print(f"[DRY RUN] Would move {item.name} -> {category}/")
            else:
                item.rename(target_path)
                print(f"Moved {item.name} -> {category}/")


if __name__ == "__main__":
    organize_files()

