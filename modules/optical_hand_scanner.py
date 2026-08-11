import os
import sys
import subprocess
import config

class OpticalHandScannerEngine:
    """
    JARVIS Optical Biometric Hand Scanner Engine.
    Exposes hand scan calibration and multi-sensor auto-probing.
    """
    def __init__(self):
        pass

    def scan_and_calibrate_hand(self) -> str:
        """Launches optical hand scan calibration script in subprocess."""
        script_path = os.path.join(config.BASE_DIR, "scripts", "scan_hand_biometrics.py")
        if os.path.exists(script_path):
            try:
                res = subprocess.check_output([sys.executable, script_path], text=True, timeout=12)
                return res.strip()
            except Exception as e:
                return f"[Hand Scanner Warning] {e}"
        return "Optical Hand Scanner script not found."
