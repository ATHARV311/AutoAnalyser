# AutoAnalyser

AutoAnalyser is a lightweight, automated Python utility designed to help you maintain your computer's health, keep your folders organized, and ensure your important files are backed up safely. 

## 🚀 Features

- **🩺 System Health Monitor:** Quickly checks and prints your current CPU usage, RAM utilization, and free disk space.
- **📁 Smart File Organizer:** Automatically scans your Windows `Downloads` folder and cleanly sorts loose files into dedicated subfolders based on their extensions (e.g., `PDF`, `JPG`, `DOCX`).
- **💾 Auto-Backup:** Safely copies an entire directory (`important_data`) into a backup folder (`backup_data`) to prevent data loss.
- **🔔 Desktop Notifications:** Sends a native, built-in Windows 10/11 toast notification to your screen when all tasks are successfully completed.

## 🛠️ Requirements

The script relies on a standard Python 3 installation and the `psutil` library. You do not need any 3rd-party notification libraries, as the script uses native PowerShell integrations.

To install the required dependencies, run:
```cmd
pip install psutil
```

## ⚙️ How to Run

You can run the script manually at any time by opening your Command Prompt (`cmd`) and executing:

```cmd
python automator.py
```

### 🕒 Automated Scheduling

If you want AutoAnalyser to run silently in the background every day:
1. Open **Windows Task Scheduler**.
2. Create a "Basic Task" (e.g., Daily at 10:00 AM).
3. Set the Action to "Start a program".
4. Browse and select the provided `run_automator.bat` script located in this folder.
5. Finish the setup. AutoAnalyser will now run automatically on your chosen schedule!
