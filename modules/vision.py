import os
import base64
import datetime
import requests
import config

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False

class VisionSystem:
    """
    AI-Powered Computer Vision Module for F.R.I.D.A.Y.
    Uses LLaVA (Large Language and Vision Assistant) via Ollama for real screen/camera analysis.
    Can see screenshots and camera frames, then describe what's happening using AI.
    """
    VISION_MODEL = "llava"
    OLLAMA_API = "http://localhost:11434/api/generate"

    def __init__(self):
        pass

    def _image_to_base64(self, filepath: str) -> str:
        """Converts an image file to base64 string for LLaVA."""
        with open(filepath, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")

    def _ask_llava(self, image_path: str, prompt: str) -> str:
        """
        Sends an image + prompt to LLaVA via Ollama and returns the AI's description.
        """
        try:
            img_b64 = self._image_to_base64(image_path)
            payload = {
                "model": self.VISION_MODEL,
                "prompt": prompt,
                "images": [img_b64],
                "stream": False,
                "options": {
                    "temperature": 0.5,
                    "num_predict": 300
                }
            }
            res = requests.post(self.OLLAMA_API, json=payload, timeout=30)
            if res.status_code == 200:
                data = res.json()
                return data.get("response", "").strip()
            else:
                return f"LLaVA returned status {res.status_code}"
        except requests.exceptions.ConnectionError:
            return "Ollama is not running. Start it with: ollama serve"
        except Exception as e:
            return f"Vision AI error: {e}"

    def capture_photo(self) -> str:
        """Captures snapshot from camera and saves to data/camera/."""
        if not OPENCV_AVAILABLE:
            return "OpenCV library package (opencv-python) is required for computer vision features."

        try:
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                return f"Optical camera device unavailable or blocked, {config.USER_NAME}."

            # Allow camera sensor to auto-expose
            for _ in range(5):
                ret, frame = cap.read()

            if ret:
                filename = f"camera_snap_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                filepath = os.path.join(config.CAMERA_DIR, filename)
                cv2.imwrite(filepath, frame)
                cap.release()
                return f"Optical image captured and stored at: {filename}, {config.USER_NAME}."
            else:
                cap.release()
                return f"Failed to acquire image frame from optical sensor."
        except Exception as e:
            return f"Vision system error: {e}"

    def detect_faces_in_frame(self) -> str:
        """Runs Haar Cascade face detection on live optical sensor feed."""
        if not OPENCV_AVAILABLE:
            return "OpenCV library package required for face detection."

        try:
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                return f"Optical camera device unavailable, {config.USER_NAME}."

            ret, frame = cap.read()
            cap.release()

            if not ret:
                return "Optical sensor frame capture failed."

            # Load default OpenCV Haar cascade for face detection
            cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            face_cascade = cv2.CascadeClassifier(cascade_path)

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

            count = len(faces)
            if count > 0:
                return f"Optical Visual Scan Complete: Detected {count} human subject(s) in visual frame, {config.USER_NAME}."
            else:
                return f"Optical Visual Scan Complete: Zero human subjects detected in visual frame, {config.USER_NAME}."

        except Exception as e:
            return f"Face detection algorithm error: {e}"

    def analyze_screen(self) -> str:
        """
        AI-POWERED SCREEN ANALYSIS:
        1. Takes a silent screenshot
        2. Sends it to LLaVA vision AI
        3. Returns AI's description of what's happening on screen
        """
        try:
            filename = f"screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            filepath = os.path.join(config.SCREENSHOTS_DIR, filename)

            # Step 1: Take silent screenshot using macOS native tool
            os.system(f"screencapture -x '{filepath}'")

            if not os.path.exists(filepath):
                return f"Screenshot capture failed, {config.USER_NAME}."

            # Step 2: Get active window info via AppleScript
            as_cmd = (
                'tell application "System Events"\n'
                '    set frontApp to name of first application process whose frontmost is true\n'
                '    set windowTitle to "Unknown Window"\n'
                '    try\n'
                '        tell process frontApp\n'
                '            set windowTitle to name of window 1\n'
                '        end tell\n'
                '    end try\n'
                '    return frontApp & " | " & windowTitle\n'
                'end tell'
            )
            res = os.popen(f"osascript -e '{as_cmd}'").read().strip()
            parts = res.split(" | ") if res else ["Unknown", ""]
            app_name = parts[0] if len(parts) > 0 else "Unknown"
            win_title = parts[1] if len(parts) > 1 else ""

            # Step 3: Send screenshot to LLaVA for AI analysis
            print(f"[🧠 VISION AI]: Analyzing screen with LLaVA... (this takes a few seconds)")
            ai_prompt = (
                "You are F.R.I.D.A.Y., an AI assistant. Look at this screenshot of a computer screen. "
                "Describe what you see in 3-4 sentences: what application is open, what the user is doing, "
                "and any important text or content visible. Be concise and helpful."
            )
            ai_description = self._ask_llava(filepath, ai_prompt)

            # Step 4: Build final response
            analysis = (
                f"🖥️ **STARK VISUAL INTELLIGENCE SCAN** — {config.USER_NAME}\n\n"
                f"  📱 **Active App**: {app_name}\n"
                f"  🪟 **Window**: {win_title if win_title else 'Desktop'}\n"
                f"  📸 **Screenshot**: {filename}\n\n"
                f"  🧠 **AI Analysis**:\n"
                f"  {ai_description}"
            )
            return analysis

        except Exception as e:
            return f"Screen vision analysis error: {e}"

    def analyze_camera(self) -> str:
        """
        AI-POWERED CAMERA ANALYSIS:
        1. Captures a frame from the webcam
        2. Sends it to LLaVA vision AI
        3. Returns AI's description of what it sees
        """
        if not OPENCV_AVAILABLE:
            return "OpenCV (opencv-python) is required for camera analysis."

        try:
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                return f"Camera unavailable, {config.USER_NAME}."

            # Allow auto-exposure
            for _ in range(5):
                ret, frame = cap.read()
            cap.release()

            if not ret:
                return "Failed to capture camera frame."

            filename = f"camera_ai_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
            filepath = os.path.join(config.CAMERA_DIR, filename)
            cv2.imwrite(filepath, frame)

            print(f"[🧠 VISION AI]: Analyzing camera feed with LLaVA...")
            ai_prompt = (
                "You are F.R.I.D.A.Y., an AI assistant looking through a webcam. "
                "Describe what you see: how many people, what they look like, what they're doing, "
                "and the environment. Be concise, friendly, and address the user as Adarsh."
            )
            ai_description = self._ask_llava(filepath, ai_prompt)

            return (
                f"📷 **OPTICAL SENSOR AI SCAN** — {config.USER_NAME}\n\n"
                f"  🧠 **AI sees**: {ai_description}"
            )

        except Exception as e:
            return f"Camera AI analysis error: {e}"
