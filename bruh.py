import os
import shutil
import argparse

parser = argparse.ArgumentParser(description="Dr. Sort Organize files by extension.")

parser.add_argument("source", help="The complete path of the folder to clean")
parser.add_argument("--dest", "-d", help="The complete path to move the sorted files")

args = parser.parse_args()
source_folder = args.source
if not os.path.exists(source_folder):
    print(f"❌ Error: The source path '{source_folder}' does not exist.")
    exit()

if args.dest:
    dest_folder = args.dest
else:
    dest_folder = os.path.join(source_folder, "Sorted Files")


os.makedirs(dest_folder, exist_ok=True)

print(f"\n✅ Ready to Clean!")
print(f"Source: {source_folder}")
print(f"Destination: {dest_folder}")
print("-" * 30)

print(f"Scanning folder: {source_folder}...")

# 1. Get a list of all files in the source folder
files = os.listdir(source_folder)

def organize_files(file_path, filename):
        
        extension = os.path.splitext(filename)[1].lower()
        target_folder_name = ""
        if extension in ['.jpg', '.jpeg', '.png']:
            target_folder_name = "Images"
        elif extension in ['.pdf', '.docx', '.txt']:
            target_folder_name = "Documents"
        elif extension in ['.bak']:
            target_folder_name = "BakFiles"
        elif extension in ['.dwg']:
            target_folder_name = "DwgFiles"
            
        if target_folder_name != "":
            
            # Create the full path for the destination folder (e.g., .../Destination/Images)
            final_dest_path = os.path.join(dest_folder, target_folder_name)

            # A. Create the folder if it doesn't exist yet
            os.makedirs(final_dest_path, exist_ok=True)

            # B. Create the final path for the file
            final_file_path = os.path.join(final_dest_path, filename)

            # C. Move the file
            print(f"Moving {filename} -> {target_folder_name}")
            shutil.move(file_path, final_file_path)
            
        else:
            print(f"Skipping {filename} (Unknown extension)")

def scan_folder(current_folder_path):
    print(f"Scanning: {current_folder_path}")

    try:
        items = os.listdir(current_folder_path)
    
    except PermissionError:
        print(f"Access Denied: {current_folder_path}")
        return
    
    for item in items:
        item_path = os.path.join(current_folder_path, item)

        if os.path.isfile(item_path):
            organize_files(item_path, item)

        elif os.path.isdir(item_path):
            if os.path.abspath(item_path) != os.path.abspath(dest_folder):
                scan_folder(item_path)
            else:
                print(f"⛔ Skipping Destination Folder: {item}")

if __name__ == "__main__":
    scan_folder(source_folder)
    print("Done")