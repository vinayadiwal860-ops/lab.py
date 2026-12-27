
import os
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Programs": [".py", ".java", ".cpp", ".exe"],
    "Archives": [".zip", ".rar", ".7z"]
}

def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def organize_files(folder_path):
    if not os.path.isdir(folder_path):
        print("Error: Folder does not exist!")
        return

    count = 0

    for filename in os.listdir(folder_path):
        source = os.path.join(folder_path, filename)

        if os.path.isfile(source):
            extension = os.path.splitext(filename)[1]

            if not extension:
                continue

            category = get_category(extension)
            destination_folder = os.path.join(folder_path, category)

            os.makedirs(destination_folder, exist_ok=True)

            destination = os.path.join(destination_folder, filename)

            # Avoid overwriting duplicate files
            name, ext = os.path.splitext(filename)
            number = 1

            while os.path.exists(destination):
                new_name = f"{name}_{number}{ext}"
                destination = os.path.join(
                    destination_folder, new_name
                )
                number += 1

            shutil.move(source, destination)
            print(f"Moved: {filename} -> {category}")
            count += 1

    print("\nOrganization completed!")
    print("Total files organized:", count)

print("==============================")
print("     SMART FILE ORGANIZER")
print("==============================")

path = input("Enter folder path to organize: ").strip().strip('"')

organize_files(path)
