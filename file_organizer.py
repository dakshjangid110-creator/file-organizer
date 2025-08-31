import os
import shutil

TARGET_DIR = os.path.expanduser("~/Downloads")

# File type to folder mapping
FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".flv"],
    "Music": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Scripts": [".py", ".js", ".html", ".css", ".php", ".sh", ".bat"],
}

def get_folder(extension):
    for folder, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return folder
    return "Others"

def organize(directory):
    files = os.listdir(directory)
    for file in files:
        file_path = os.path.join(directory, file)

        if os.path.isfile(file_path):
            _, ext = os.path.splitext(file)
            folder_name = get_folder(ext)

            folder_path = os.path.join(directory, folder_name)
            os.makedirs(folder_path, exist_ok=True)

            try:
                shutil.move(file_path, os.path.join(folder_path, file))
                print(f"Moved: {file} → {folder_name}/")
            except Exception as e:
                print(f"Error moving {file}: {e}")

if __name__ == "__main__":
    print(f"Organizing files in: {TARGET_DIR}")
    organize(TARGET_DIR)
    print("Done.")
