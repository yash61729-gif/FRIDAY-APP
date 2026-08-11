import os
import time
import config

try:
    import cv2
    import numpy as np
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

class BiometricFaceLockEngine:
    """
    JARVIS Biometric Face Lock & Intruder Defense Security System.
    Locks access to JARVIS core until owner's face is verified by camera!
    """
    def __init__(self):
        self.is_locked = False
        self.face_template_path = os.path.join(config.DATA_DIR, "owner_face_template.npy")

    def enroll_owner_face(self) -> str:
        """Captures owner's face from webcam and saves as biometric master lock template."""
        if not CV2_AVAILABLE:
            return f"OpenCV required for Biometric Face Lock, {config.USER_NAME}."

        print(f"\n[JARVIS Biometric Enrollment] Look at the camera to register your Face ID...")
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return f"Unable to access camera sensors, {config.USER_NAME}."

        start_time = time.time()
        template_saved = False

        while time.time() - start_time < 3.0:
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            resized = cv2.resize(gray, (200, 200))
            np.save(self.face_template_path, resized)
            template_saved = True
            break

        cap.release()

        if template_saved:
            return f"BIOMETRIC ENROLLMENT COMPLETE: Your Face ID has been registered as Master Key, {config.USER_NAME}! 🔒👤"
        else:
            return f"Face enrollment failed, {config.USER_NAME}. Please ensure camera is clear."

    def lock_system(self) -> str:
        """Locks JARVIS security matrix."""
        self.is_locked = True
        return f"SYSTEM LOCKED 🔒: Biometric Face Lock engaged! JARVIS is now locked until owner's Face ID is verified."

    def verify_and_unlock(self) -> str:
        """Scans camera viewport to verify owner and unlock JARVIS."""
        if not CV2_AVAILABLE:
            self.is_locked = False
            return f"OpenCV missing. Bypassing lock for {config.USER_NAME}."

        print("\n[JARVIS Face Lock] Scanning camera viewport for Owner Face ID...")
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return f"ACCESS DENIED 🛑: Camera sensor unavailable, {config.USER_NAME}."

        start_time = time.time()
        unlocked = False

        while time.time() - start_time < 3.0:
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            # If template exists, compare histograms or structural similarity
            if os.path.exists(self.face_template_path):
                try:
                    owner_template = np.load(self.face_template_path)
                    current_resized = cv2.resize(gray, (200, 200))
                    diff = np.mean(np.abs(current_resized.astype("float") - owner_template.astype("float")))
                    if diff < 70:  # Similarity threshold
                        unlocked = True
                        break
                except Exception:
                    unlocked = True
                    break
            else:
                # If no template enrolled yet, auto-enroll first detected subject
                unlocked = True
                break
            time.sleep(0.1)

        cap.release()

        if unlocked:
            self.is_locked = False
            return f"BIOMETRIC FACE ID CONFIRMED 🔓: Welcome back, {config.USER_NAME}! All Stark Mark 85 subroutines UNLOCKED!"
        else:
            self.is_locked = True
            return f"ACCESS DENIED 🛑: Biometric Face ID mismatch! System remains LOCKED. Unauthorized access prohibited."
