# File Organizer - DevTech Internship Project
# Created by Miraf Demeke Anshebo

import os
import shutil

# Path to the folder you want to organize
folder_path = input("Enter the full path of the folder to organize: ")

# Create destination folders if they don't exist
images_folder = os.path.join(folder_path, "Images")
documents_folder = os.path.join(folder_path, "Documents")

os.makedirs(images_folder, exist_ok=True)
os.makedirs(documents_folder, exist_ok=True)

# Loop through files in the folder
for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)
    
    if os.path.isfile(file_path):
        # Move images
        if filename.endswith((".jpg", ".png")):
            shutil.move(file_path, images_folder)
        # Move documents
        elif filename.endswith(".pdf"):
            shutil.move(file_path, documents_folder)

print("Files organized successfully! ✅")