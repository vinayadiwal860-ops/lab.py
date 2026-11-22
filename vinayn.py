
import os
import shutil

folder_path = input("Enter folder path to organize: ")

if not os.path.exists(folder_path):
    print("Folder does not exist!")

else:
    for file in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):

            extension = os.path.splitext(file)[1].lower()

            if extension in [".jpg", ".jpeg", ".png", ".gif"]:
                folder = "Images"

            elif extension in [".pdf", ".docx", ".txt", ".pptx"]:
                folder = "Documents"

            elif extension in [".mp3", ".wav"]:
                folder = "Audio"

            elif extension in [".mp4", ".mkv"]:
                folder = "Videos"

            elif extension in [".py", ".c", ".cpp", ".java"]:
                folder = "Programming"

            else:
                folder = "Others"

            destination = os.path.join(folder_path, folder)

            os.makedirs(destination, exist_ok=True)

            shutil.move(file_path, os.path.join(destination, file))

    print("Files organized successfully!")
