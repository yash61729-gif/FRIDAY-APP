import os
import subprocess
import threading
import webbrowser
import config

class UltronEngine:
    """
    Sagar Builds Official ULTRON Engine Integrator.
    Manages Sagar's Next.js + Three.js + MediaPipe Hand Tracking Ultron Orb UI (ultron-orb-ui).
    """
    def __init__(self):
        self.repo_dir = os.path.join(config.BASE_DIR, "ultron-orb-ui")
        self.process = None
        self.port = 3000

    def launch_ultron_orb(self) -> str:
        """Installs dependencies if needed and launches Sagar's Ultron Orb Next.js app."""
        if not os.path.exists(self.repo_dir):
            return "Ultron repository directory not found."

        def _run_server():
            node_modules = os.path.join(self.repo_dir, "node_modules")
            if not os.path.exists(node_modules):
                print("[ULTRON] Installing Sagar's Ultron UI npm dependencies...")
                subprocess.run(["npm", "install"], cwd=self.repo_dir, capture_output=True)

            print(f"[ULTRON] Starting Sagar's Next.js 3D Ultron Orb Server at http://localhost:{self.port}...")
            subprocess.run(["npx", "next", "dev", "-p", str(self.port)], cwd=self.repo_dir)

        threading.Thread(target=_run_server, daemon=True).start()
        
        url = f"http://localhost:{self.port}"
        # Open in browser after 2 seconds
        threading.Timer(2.0, lambda: webbrowser.open(url)).start()
        return url
