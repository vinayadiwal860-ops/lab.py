
import os
import shutil
from pathlib import Path

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Python": [".py"],
    "Other": []
}


def organize_files(folder_path):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path!")
        return

    count = 0

    for file in folder.iterdir():
        if not file.is_file():
            continue

        category = "Other"

        for name, extensions in FILE_TYPES.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        destination = folder / category
        destination.mkdir(exist_ok=True)

        new_path = destination / file.name

        # Avoid overwriting existing files
        number = 1
        while new_path.exists():
            new_path = destination / f"{file.stem}_{number}{file.suffix}"
            number += 1

        shutil.move(str(file), str(new_path))
        print(f"Moved: {file.name} -> {category}")
        count += 1

    print("\n-----------------------------")
    print("FILE ORGANIZATION COMPLETED!")
    print(f"Total files organized: {count}")
    print("-----------------------------")


if __name__ == "__main__":
    print("SMART FILE ORGANIZER")
    path = input("Enter folder path: ")
    organize_files(path)
