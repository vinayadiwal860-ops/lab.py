
import os
import shutil
from pathlib import Path

# Smart File Organizer
# Automatically organizes files by extension.

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Code": [".py", ".java", ".cpp", ".c", ".html", ".css", ".js"],
    "Media": [".mp4", ".mp3", ".wav", ".mkv"],
    "Archives": [".zip", ".rar", ".7z"],
}


def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"


def organize_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Error: Folder does not exist.")
        return

    moved_files = 0

    for file in folder.iterdir():
        if file.is_file():
            category = get_category(file.suffix)

            destination_folder = folder / category
            destination_folder.mkdir(exist_ok=True)

            destination = destination_folder / file.name

            # Avoid overwriting existing files
            if destination.exists():
                print(f"Skipped duplicate: {file.name}")
                continue

            shutil.move(str(file), str(destination))
            print(f"Moved: {file.name} -> {category}")
            moved_files += 1

    print(f"\nOrganization completed!")
    print(f"Total files organized: {moved_files}")


if __name__ == "__main__":
    print("================================")
    print("     SMART FILE ORGANIZER")
    print("================================")

    path = input("Enter folder path to organize: ")
    organize_folder(path)
