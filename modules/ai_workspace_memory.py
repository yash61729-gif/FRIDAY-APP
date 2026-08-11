import os
import json
import time
import config

class AIWorkspaceMemoryEngine:
    """
    JARVIS / F.R.I.D.A.Y. Intelligent Workspace & Context Recall Vault.
    Saves snapshots of open files, active tasks, project directories,
    and user session notes so you can resume work effortlessly.
    """
    def __init__(self):
        self.memory_file = os.path.join(config.DATA_DIR, "workspace_memory.json")
        self.load_memory()

    def load_memory(self):
        if not os.path.exists(self.memory_file):
            self.memory = {"last_session": None, "projects": [], "active_task": "Building F.R.I.D.A.Y. AI Assistant"}
            self.save_memory()
        else:
            try:
                with open(self.memory_file, "r") as f:
                    self.memory = json.load(f)
            except Exception:
                self.memory = {"last_session": None, "projects": [], "active_task": None}

    def save_memory(self):
        try:
            with open(self.memory_file, "w") as f:
                json.dump(self.memory, f, indent=4)
        except Exception as e:
            print(f"[Workspace Memory Warning] {e}")

    def save_session_snapshot(self, task_name: str, notes: str = "") -> str:
        """Saves current coding/work session snapshot."""
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        self.memory["last_session"] = {
            "timestamp": timestamp,
            "task": task_name,
            "notes": notes,
            "workspace_dir": config.BASE_DIR
        }
        self.memory["active_task"] = task_name
        self.save_memory()
        return f"Workspace snapshot saved for '{task_name}', {config.USER_NAME}! 💾"

    def recall_last_session(self) -> str:
        """Recalls what the user was working on in their last session."""
        last = self.memory.get("last_session")
        if not last:
            return f"No previous workspace snapshot found, {config.USER_NAME}."
        
        return (
            f"Here is your last saved session, {config.USER_NAME}:\n"
            f"📅 Date: {last.get('timestamp')}\n"
            f"📌 Active Task: {last.get('task')}\n"
            f"📂 Directory: {last.get('workspace_dir')}\n"
            f"📝 Notes: {last.get('notes', 'None')}"
        )
