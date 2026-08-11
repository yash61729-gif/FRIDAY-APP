import os
import shutil
import config

class ArchiveCompressorTool:
    """
    JARVIS File Archiver & Zipper.
    Compresses directories or extracts zip archives on command.
    """
    def __init__(self):
        pass

    def zip_folder(self, folder_path: str) -> str:
        """Compresses target directory into zip archive."""
        full_path = os.path.abspath(os.path.expanduser(folder_path))
        if not os.path.exists(full_path):
            return f"Directory '{folder_path}' does not exist, {config.USER_NAME}."

        output_filename = full_path + "_archive"
        try:
            archive_path = shutil.make_archive(output_filename, 'zip', full_path)
            return f"Compression Complete! Archive generated at: {archive_path}, {config.USER_NAME}."
        except Exception as e:
            return f"Archive error: {e}"
