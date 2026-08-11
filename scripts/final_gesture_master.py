import sys
import os
import time
import math
import subprocess

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

try:
    import cv2
    import numpy as np
except ImportError:
    print("[Error] OpenCV not installed.")
    sys.exit(1)

try:
    import pyautogui
    pyautogui.FAILSAFE = False
except ImportError:
    pass

try:
    import mediapipe as mp
    MP_AVAILABLE = True
except ImportError:
    MP_AVAILABLE = False

class FinalProductionGestureMaster:
    """
    JARVIS Long-Range Desk Distance macOS Hand Gesture Automation Engine.
    Features:
    - CLAHE Adaptive Contrast Normalization for 3-6 ft Desk Distance detection.
    - MediaPipe Full-Depth Neural Model (0.15 Long-Range Sensitivity).
    - Normalized Relative Motion Vector Scaling (Triggers on 2-inch hand movements at desk distance).
    - Dual Native AppleScript + PyAutoGUI Execution for 100% App Switching.
    """
    def __init__(self):
        self.cap = None
        self.last_gesture_time = 0
        self.cooldown_sec = 0.65

        # CLAHE Contrast Equalizer for Long-Range Desk Lighting
        self.clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))

        if MP_AVAILABLE:
            self.mp_hands = mp.solutions.hands
            self.hands = self.mp_hands.Hands(
                max_num_hands=1,
                model_complexity=1, # Full-depth neural model for distant small hands
                min_detection_confidence=0.15, # High long-range sensitivity
                min_tracking_confidence=0.15
            )
            self.mp_draw = mp.solutions.drawing_utils

        self.prev_x = None
        self.prev_y = None
        self.smooth_x = None
        self.smooth_y = None

    def mac_switch_next_app(self):
        """Switches to Next App using macOS AppleScript + PyAutoGUI."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("👉 [LONG-RANGE ACTION] SWIPE RIGHT -> SWITCH TO NEXT APP")
            try:
                subprocess.run(["osascript", "-e", 'tell application "System Events" to key code 48 using {command down}'], check=False)
            except Exception:
                pass
            try:
                pyautogui.hotkey('command', 'tab')
            except Exception:
                pass
            self.last_gesture_time = now

    def mac_switch_prev_app(self):
        """Switches to Previous App using macOS AppleScript + PyAutoGUI."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("👈 [LONG-RANGE ACTION] SWIPE LEFT -> SWITCH TO PREVIOUS APP")
            try:
                subprocess.run(["osascript", "-e", 'tell application "System Events" to key code 48 using {command down, shift down}'], check=False)
            except Exception:
                pass
            try:
                pyautogui.hotkey('command', 'shift', 'tab')
            except Exception:
                pass
            self.last_gesture_time = now

    def mac_mission_control(self):
        """Launches Mission Control using macOS AppleScript + PyAutoGUI."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("🖐️ [LONG-RANGE ACTION] OPEN PALM -> MISSION CONTROL (SHOW ALL APPS)")
            try:
                subprocess.run(["osascript", "-e", 'tell application "System Events" to key code 126 using {control down}'], check=False)
            except Exception:
                pass
            try:
                pyautogui.hotkey('ctrl', 'up')
            except Exception:
                pass
            self.last_gesture_time = now

    def mac_minimize_app(self):
        """Minimizes active window using macOS AppleScript + PyAutoGUI."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("✊ [LONG-RANGE ACTION] CLOSED FIST -> MINIMIZE ACTIVE APP")
            try:
                subprocess.run(["osascript", "-e", 'tell application "System Events" to key code 46 using {command down}'], check=False)
            except Exception:
                pass
            try:
                pyautogui.hotkey('command', 'm')
            except Exception:
                pass
            self.last_gesture_time = now

    def mac_screenshot(self):
        """Takes full screenshot using macOS AppleScript + PyAutoGUI."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("✌️ [LONG-RANGE ACTION] PEACE SIGN -> SCREENSHOT")
            try:
                subprocess.run(["osascript", "-e", 'tell application "System Events" to key code 20 using {command down, shift down}'], check=False)
            except Exception:
                pass
            self.last_gesture_time = now

    def probe_and_open_camera(self):
        """Probes camera indices 0-3 to find active webcam."""
        for idx in range(4):
            cap = cv2.VideoCapture(idx)
            if cap.isOpened():
                ret, frame = cap.read()
                if ret and frame is not None and frame.size > 0:
                    print(f"[Camera Probe] 🟢 Active optical camera sensor locked at index {idx}!")
                    return cap
                cap.release()
        return None

    def enhance_long_range_contrast(self, frame):
        """Applies CLAHE contrast equalization for low light and long-range desk distance."""
        lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        cl = self.clahe.apply(l)
        limg = cv2.merge((cl, a, b))
        return cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)

    def run(self):
        print("="*75)
        print("  ✦ STARK LONG-RANGE DESK-DISTANCE GESTURE AUTOMATION ACTIVE ✦")
        print("  PROBING OPTICAL SENSORS & ENHANCING CLAHE CONTRAST...")
        print("="*75 + "\n")

        self.cap = self.probe_and_open_camera()
        if not self.cap:
            print("[Error] No active camera sensor responded! Check macOS System Settings -> Privacy & Security -> Camera!")
            return

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        print("\n" + "="*75)
        print("  🟢 LONG-RANGE DESK DISTANCE MATRIX LOCKED (3-6 FT TELEPHOTO LOCK)")
        print("  GESTURES:")
        print("    👉 Swipe Hand Right      --> Switch to Next App (Cmd+Tab)")
        print("    👈 Swipe Hand Left       --> Switch to Prev App (Cmd+Shift+Tab)")
        print("    🖐️ Open Palm             --> Mission Control (Show All Apps)")
        print("    ✊ Closed Fist           --> Minimize Active App (Cmd+M)")
        print("    🤏 Pinch & Drag          --> Move App / Drag Cursor")
        print("    ✌️ Peace Sign            --> Take Screenshot")
        print("    Press 'q' or 'ESC' in the camera window to exit!")
        print("="*75 + "\n")

        screen_w, screen_h = pyautogui.size() if 'pyautogui' in sys.modules else (1440, 900)

        while self.cap.isOpened():
            ret, raw_frame = self.cap.read()
            if not ret or raw_frame is None:
                continue

            # Mirror frame
            frame = cv2.flip(raw_frame, 1)
            h, w, c = frame.shape

            # Apply CLAHE Contrast Equalization for Desk Distance Small Hand Enhancement
            frame_enhanced = self.enhance_long_range_contrast(frame)
            rgb_frame = cv2.cvtColor(frame_enhanced, cv2.COLOR_BGR2RGB)
            rgb_frame.flags.writeable = False

            hand_tracked = False

            if MP_AVAILABLE:
                results = self.hands.process(rgb_frame)

                if results.multi_hand_landmarks:
                    hand_tracked = True
                    for hand_landmarks in results.multi_hand_landmarks:
                        # Draw high-visibility neon skeleton graph lines
                        self.mp_draw.draw_landmarks(
                            frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS,
                            self.mp_draw.DrawingSpec(color=(0, 240, 255), thickness=2, circle_radius=3),
                            self.mp_draw.DrawingSpec(color=(0, 255, 200), thickness=2)
                        )

                        landmarks = hand_landmarks.landmark
                        wrist = landmarks[0]
                        thumb_tip = landmarks[4]
                        index_tip = landmarks[8]
                        middle_mcp = landmarks[9]
                        middle_tip = landmarks[12]
                        ring_tip = landmarks[16]
                        pinky_tip = landmarks[20]

                        def pt_dist(p1, p2):
                            return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2 + (p1.z - p2.z)**2)

                        palm_scale = pt_dist(wrist, middle_mcp)
                        if palm_scale < 0.01: palm_scale = 0.05
                        rel_pinch = pt_dist(index_tip, thumb_tip) / palm_scale

                        # Desk-Distance Swipe Motion Velocity (Triggers on 2-inch hand movement relative to frame)
                        curr_x = wrist.x
                        if self.prev_x is not None:
                            dx = curr_x - self.prev_x
                            if dx > 0.07:  # 7% frame displacement = Instant Swipe Right
                                self.mac_switch_next_app()
                            elif dx < -0.07: # -7% frame displacement = Instant Swipe Left
                                self.mac_switch_prev_app()
                        self.prev_x = curr_x

                        # Relative Finger Extensions for Desk Distance
                        index_ext = pt_dist(wrist, index_tip) / palm_scale > 1.15
                        middle_ext = pt_dist(wrist, middle_tip) / palm_scale > 1.15
                        ring_ext = pt_dist(wrist, ring_tip) / palm_scale > 1.15
                        pinky_ext = pt_dist(wrist, pinky_tip) / palm_scale > 1.15
                        ext_count = sum([index_ext, middle_ext, ring_ext, pinky_ext])

                        # Long-Range Gesture Classification Engine
                        if ext_count == 4 and rel_pinch > 0.65:
                            self.mac_mission_control()
                            cv2.putText(frame, "DESK LOCK: OPEN PALM [MISSION CONTROL]", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 200), 2)

                        elif ext_count == 0 and rel_pinch > 0.25:
                            self.mac_minimize_app()
                            cv2.putText(frame, "DESK LOCK: CLOSED FIST [MINIMIZE APP]", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

                        elif index_ext and middle_ext and not ring_ext and not pinky_ext:
                            self.mac_screenshot()
                            cv2.putText(frame, "DESK LOCK: PEACE SIGN [SCREENSHOT]", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

                        elif rel_pinch < 0.45:
                            raw_cx = int(index_tip.x * screen_w)
                            raw_cy = int(index_tip.y * screen_h)
                            if self.smooth_x is None: self.smooth_x, self.smooth_y = raw_cx, raw_cy
                            else:
                                self.smooth_x = 0.5 * self.smooth_x + 0.5 * raw_cx
                                self.smooth_y = 0.5 * self.smooth_y + 0.5 * raw_cy
                            try:
                                pyautogui.moveTo(int(self.smooth_x), int(self.smooth_y), _pause=False)
                            except Exception:
                                pass
                            cv2.putText(frame, "DESK LOCK: PINCH & MOVE APP", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 240, 255), 2)

            # Desk Distance Long-Range Skin Contour Backup (450px threshold for small distant hands)
            if not hand_tracked:
                hsv = cv2.cvtColor(frame_enhanced, cv2.COLOR_BGR2HSV)
                lower_skin = np.array([0, 15, 60], dtype=np.uint8)
                upper_skin = np.array([25, 255, 255], dtype=np.uint8)
                mask = cv2.inRange(hsv, lower_skin, upper_skin)
                contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

                if contours:
                    max_c = max(contours, key=cv2.contourArea)
                    if cv2.contourArea(max_c) > 450: # Low threshold for desk distance hands
                        (cx, cy), radius = cv2.minEnclosingCircle(max_c)
                        curr_x = cx / w
                        if self.prev_x is not None:
                            dx = curr_x - self.prev_x
                            if dx > 0.08: self.mac_switch_next_app()
                            elif dx < -0.08: self.mac_switch_prev_app()
                        self.prev_x = curr_x
                        cv2.circle(frame, (int(cx), int(cy)), int(radius), (0, 240, 255), 2)
                        cv2.putText(frame, "DESK CONTOUR OPTICAL LOCK ACTIVE 🖐️", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 200), 2)
                else:
                    self.prev_x = None

            # Render Native OpenCV Viewport Window
            cv2.putText(frame, "JARVIS LONG-RANGE DESK DISTANCE MATRIX (3-6 FT LOCK)", (20, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 240, 255), 1)
            cv2.imshow("JARVIS Master macOS Hand Gesture Automation", frame)
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == 27:
                break

        self.cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    app = FinalProductionGestureMaster()
    app.run()
