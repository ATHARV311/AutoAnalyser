import psutil
import subprocess


def check_system_health():
    print("--- System Health Monitor ---")
    
    # 1. Get CPU usage percentage. 
    # interval=1 means it measures over 1 second for accuracy.
    cpu_usage = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu_usage}%")
    
    # 2. Get Memory (RAM) usage.
    memory_info = psutil.virtual_memory()
    # memory_info.percent gives the used percentage of RAM
    print(f"Memory (RAM) Usage: {memory_info.percent}%\n")

    # 3. Get Disk space. 
    # 'C:\\' is the main hard drive on Windows.
    disk_info = psutil.disk_usage('C:\\')
    
    # disk_info.free gives us the free space in bytes. 
    # We divide by (1024 * 1024 * 1024) to convert bytes into Gigabytes (GB).
    free_space_gb = disk_info.free / (1024 * 1024 * 1024)
    print(f"Free Disk Space: {free_space_gb:.2f} GB\n")

import os
import shutil

def organize_files():
    print("--- Smart File Organizer ---")
    
    # We tell Python which folder we want to look at.
    # We are now targeting your actual Downloads folder!
    target_folder = os.path.join(os.path.expanduser('~'), 'Downloads')
    
    # os.listdir() gets a list of everything inside that folder
    files = os.listdir(target_folder)
    print(f"Found {len(files)} files in '{target_folder}'. Let's look at them:")
    
    # This is a 'for loop'. It goes through every single file in the list, one by one.
    for file in files:
        # We need the full path to the file to move it
        file_path = os.path.join(target_folder, file)
        
        # We only want to move actual files, not folders that might be inside
        if os.path.isfile(file_path):
            # os.path.splitext splits the file name from its extension
            # Example: 'vacation.jpg' -> name='vacation', ext='.jpg'
            name, ext = os.path.splitext(file)
            
            # Remove the dot and make it uppercase (e.g. '.jpg' -> 'JPG')
            # This will be the name of our category folder!
            folder_name = ext.replace('.', '').upper()
            
            # Let's skip files that don't have an extension
            if not folder_name:
                continue
                
            print(f"- Moving '{file}' into '{folder_name}' folder...")
            
            # The path to our new category folder
            category_folder_path = os.path.join(target_folder, folder_name)
            
            # Create the folder if it doesn't exist yet!
            if not os.path.exists(category_folder_path):
                os.makedirs(category_folder_path)
                
            # Finally, use shutil.move to move the file into the category folder
            shutil.move(file_path, os.path.join(category_folder_path, file))
            
    print("\nAll files organized successfully!")

def backup_important_files():
    print("--- Folder Backup ---")
    
    source_folder = 'important_data'
    backup_folder = 'backup_data'
    
    # Check if source exists before backing up
    if not os.path.exists(source_folder):
        print(f"Skipping backup: '{source_folder}' does not exist yet.")
        return
        
    # Remove old backup if it exists to replace with a fresh one
    if os.path.exists(backup_folder):
        shutil.rmtree(backup_folder)
        
    # Copy the entire directory tree
    shutil.copytree(source_folder, backup_folder)
    print(f"Successfully backed up '{source_folder}' to '{backup_folder}'!")

if __name__ == "__main__":
    check_system_health()
    organize_files()
    backup_important_files()
    
    # Send a desktop notification using native Windows PowerShell!
    ps_script = """
    [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
    [Windows.UI.Notifications.ToastNotification, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
    $xml = New-Object Windows.Data.Xml.Dom.XmlDocument
    $xml.LoadXml('<toast><visual><binding template="ToastText02"><text id="1">AutoAnalyser Complete</text><text id="2">System health checked and files organized!</text></binding></visual></toast>')
    $toast = New-Object Windows.UI.Notifications.ToastNotification $xml
    [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("AutoAnalyser").Show($toast)
    """
    subprocess.run(["powershell", "-Command", ps_script], capture_output=True)
