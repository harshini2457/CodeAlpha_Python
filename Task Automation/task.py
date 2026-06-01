import os
import shutil

def organize_jpg_files():
    """Automates the task of moving .jpg files from one folder to another."""
    print("="*40)
    print("      JPG FILE AUTOMATION SCRIPT")
    print("="*40)
    
    source_folder = input("\nEnter the exact path of the SOURCE folder: ").strip()
    dest_folder = input("Enter the exact path of the DESTINATION folder: ").strip()
    
    if not os.path.exists(source_folder):
        print("\n Error: The source folder does not exist. Please check the path and try again.")
        return
        
    if not os.path.exists(dest_folder):
        print(f"\n Destination folder not found. Creating '{dest_folder}' now...")
        try:
            os.makedirs(dest_folder)
        except Exception as e:
            print(f" Error creating destination folder: {e}")
            return

    print("\nScanning for .jpg files...")
    moved_count = 0
    
    for filename in os.listdir(source_folder):
        if filename.lower().endswith(('.jpg', '.jpeg')):
            
            source_path = os.path.join(source_folder, filename)
            dest_path = os.path.join(dest_folder, filename)
            
            try:
                shutil.move(source_path, dest_path)
                print(f"  ➜ Moved: {filename}")
                moved_count += 1
            except Exception as e:
                print(f"   Failed to move {filename}: {e}")
    if moved_count > 0:
        print(f"\n Task Complete! Successfully moved {moved_count} JPG file(s).")
    else:
        print("\n No .jpg files were found in the source folder.")

if __name__ == "__main__":
    organize_jpg_files()