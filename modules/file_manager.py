import os
import shutil
import glob
import config

class DesktopFileManager:
    """
    JARVIS File & Desktop Manager:
    - Automatically organizes messy Desktop/Downloads into categorized subfolders.
    - Fast file search across directory tree.
    - System temporary junk cleaner.
    """
    def __init__(self):
        pass

    def organize_desktop(self, target_dir: str = os.path.expanduser("~/Desktop")) -> str:
        """
        Organizes files into Images, Documents, Videos, Audio, Archives, Code, and PDFs.
        """
        if not os.path.exists(target_dir):
            return f"Target directory '{target_dir}' not found, {config.USER_NAME}."

        categories = {
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".bmp", ".webp"],
            "Documents": [".doc", ".docx", ".txt", ".rtf", ".odt", ".pages"],
            "PDFs": [".pdf"],
            "Videos": [".mp4", ".mov", ".avi", ".mkv", ".flv", ".wmv"],
            "Audio": [".mp3", ".wav", ".aac", ".flac", ".m4a"],
            "Archives": [".zip", ".tar", ".gz", ".7z", ".rar"],
            "Code": [".py", ".js", ".html", ".css", ".json", ".sh", ".java", ".cpp"]
        }

        moved_count = 0
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item)
            if os.path.isfile(item_path) and not item.startswith("."):
                ext = os.path.splitext(item)[1].lower()
                for cat, ext_list in categories.items():
                    if ext in ext_list:
                        cat_dir = os.path.join(target_dir, cat)
                        os.makedirs(cat_dir, exist_ok=True)
                        dest_path = os.path.join(cat_dir, item)
                        try:
                            shutil.move(item_path, dest_path)
                            moved_count += 1
                        except Exception:
                            pass
                        break

        return f"Desktop Cleanup Complete! Categorized and organized {moved_count} loose files, {config.USER_NAME}."

    def search_file(self, filename_query: str, search_dir: str = os.path.expanduser("~")) -> str:
        """Searches user home directory for matching files."""
        print(f"\n[JARVIS File Finder] Scanning hard drive for: '{filename_query}'...")
        matches = []
        try:
            for root, dirs, files in os.walk(search_dir):
                # Skip hidden system folders
                dirs[:] = [d for d in dirs if not d.startswith(".")]
                for f in files:
                    if filename_query.lower() in f.lower():
                        matches.append(os.path.join(root, f))
                        if len(matches) >= 5:  # Limit top 5 results
                            break
                if len(matches) >= 5:
                    break
        except Exception as e:
            print(f"[File Search Warning] {e}")

        if matches:
            res_str = "\n  - " + "\n  - ".join(matches)
            return f"Found {len(matches)} file match(es) for '{filename_query}', {config.USER_NAME}:{res_str}"
        return f"No files matching '{filename_query}' found in user directory, {config.USER_NAME}."
