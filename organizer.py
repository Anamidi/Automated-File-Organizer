import os
import shutil

# Folder to organize
folder_path = "TestFolder"

# File categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov"],
    "Music": [".mp3", ".wav"],
    "Python Files": [".py"],
    "Archives": [".zip", ".rar", ".7z"]
}

# Read all files in the folder
files = os.listdir(folder_path)

# Organize each file
for file in files:

    source_path = os.path.join(folder_path, file)

    # Skip folders
    if not os.path.isfile(source_path):
        continue

    extension = os.path.splitext(file)[1].lower()

    moved = False

    for folder_name, extensions in file_types.items():

        if extension in extensions:

            destination_folder = os.path.join(folder_path, folder_name)

            if not os.path.exists(destination_folder):
                os.mkdir(destination_folder)

            destination_path = os.path.join(destination_folder, file)

            shutil.move(source_path, destination_path)

            print(f"{file} moved to {folder_name}")

            moved = True
            break

    # Unknown file types
    if not moved:

        other_folder = os.path.join(folder_path, "Others")

        if not os.path.exists(other_folder):
            os.mkdir(other_folder)

        shutil.move(source_path, os.path.join(other_folder, file))

        print(f"{file} moved to Others")

print("\nOrganization Completed Successfully!")