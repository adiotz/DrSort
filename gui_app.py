import os
import shutil
import customtkinter as ctk
from tkinter import filedialog # Used for the "Browse Folder" pop-up

# --- CONFIGURATION ---
ctk.set_appearance_mode("Dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class DrSortApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. WINDOW SETUP
        self.title("Dr. Sort - File Organizer")
        self.geometry("600x500")

        # 2. SOURCE FOLDER UI
        self.label_source = ctk.CTkLabel(self, text="Source Folder:")
        self.label_source.pack(pady=(20, 5), padx=20, anchor="w")

        # Frame to hold input + button side-by-side
        self.source_frame = ctk.CTkFrame(self)
        self.source_frame.pack(fill="x", padx=20)

        self.entry_source = ctk.CTkEntry(self.source_frame, placeholder_text="Select folder to clean...")
        self.entry_source.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.btn_source = ctk.CTkButton(self.source_frame, text="Browse", width=80, command=self.select_source)
        self.btn_source.pack(side="right")

        # 3. DESTINATION FOLDER UI
        self.label_dest = ctk.CTkLabel(self, text="Destination Folder (Optional):")
        self.label_dest.pack(pady=(20, 5), padx=20, anchor="w")

        self.dest_frame = ctk.CTkFrame(self)
        self.dest_frame.pack(fill="x", padx=20)

        self.entry_dest = ctk.CTkEntry(self.dest_frame, placeholder_text="Default: Creates 'Sorted Files' inside Source")
        self.entry_dest.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.btn_dest = ctk.CTkButton(self.dest_frame, text="Browse", width=80, command=self.select_dest)
        self.btn_dest.pack(side="right")

        # 4. ACTION BUTTON
        self.btn_start = ctk.CTkButton(self, text="START SORTING", height=50, fg_color="green", hover_color="darkgreen", command=self.start_sorting)
        self.btn_start.pack(pady=30, padx=20, fill="x")

        # 5. LOG WINDOW (To show progress)
        self.textbox = ctk.CTkTextbox(self, height=150)
        self.textbox.pack(padx=20, pady=(0, 20), fill="both", expand=True)
        self.log_message("Welcome to Dr. Sort! Select a folder to begin.")

    # --- GUI FUNCTIONS ---
    def select_source(self):
        folder = filedialog.askdirectory()
        if folder:
            self.entry_source.delete(0, "end")
            self.entry_source.insert(0, folder)
            self.log_message(f"Selected Source: {folder}")

    def select_dest(self):
        folder = filedialog.askdirectory()
        if folder:
            self.entry_dest.delete(0, "end")
            self.entry_dest.insert(0, folder)
            self.log_message(f"Selected Destination: {folder}")

    def log_message(self, message):
        """Prints text to the GUI text box"""
        self.textbox.insert("end", message + "\n")
        self.textbox.see("end")  # Auto-scroll to bottom

    # --- YOUR LOGIC (Refactored for Class) ---
    def start_sorting(self):
        source = self.entry_source.get()
        dest = self.entry_dest.get()

        # Validation
        if not source or not os.path.exists(source):
            self.log_message("❌ Error: Please select a valid Source folder first!")
            return

        # Handle Default Destination
        if not dest:
            dest = os.path.join(source, "Sorted Files")
        
        self.log_message(f"--- STARTING SCAN ---")
        self.log_message(f"Source: {source}")
        self.log_message(f"Dest: {dest}")
        
        # Start the recursive scan
        self.scan_folder(source, dest)
        self.log_message("✅ DONE! All files sorted.")

    def organize_file(self, file_path, filename, dest_folder):
        name = os.path.splitext(filename)[0].lower()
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
            
        if target_folder_name:
            final_dest_path = os.path.join(dest_folder, target_folder_name)
            os.makedirs(final_dest_path, exist_ok=True)

            final_file_path = os.path.join(final_dest_path, filename)
            
            counter = 1
            
            while os.path.exists(final_file_path):
                new_filename = f"{name}_{counter}{extension}"
                final_file_path = os.path.join(final_dest_path, new_filename)
                counter += 1

            shutil.move(file_path, final_file_path)
            
            if counter > 1:
                self.log_message(f"Renamed & Moved: {filename} -> {os.path.basename(final_file_path)}")
            else:
                self.log_message(f"Moved: {filename} -> {target_folder_name}")

            # try:
            #     shutil.move(file_path, final_file_path)
            #     self.log_message(f"Moved: {filename} -> {target_folder_name}")
        
            # except shutil.Error:
            #     self.log_message(f"⚠️ Skipped: {filename} (Already exists)")
            #     filename = filename + '_1'

    def scan_folder(self, current_folder, dest_root):
        try:
            items = os.listdir(current_folder)
        except PermissionError:
            self.log_message(f"⛔ Access Denied: {current_folder}")
            return

        for item in items:
            item_path = os.path.join(current_folder, item)

            if os.path.isfile(item_path):
                # Pass the destination root to the organizer
                self.organize_file(item_path, item, dest_root)
            
            elif os.path.isdir(item_path):
                # Safety check for destination folder
                if os.path.abspath(item_path) != os.path.abspath(dest_root):
                    self.scan_folder(item_path, dest_root)

if __name__ == "__main__":
    app = DrSortApp()
    app.mainloop()