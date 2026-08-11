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
    print("[Error] PyAutoGUI not installed.")
    sys.exit(1)

try:
    import mediapipe as mp
    MP_AVAILABLE = True
except ImportError:
    MP_AVAILABLE = False

class MacHandGestureControlApp:
    """
    JARVIS Pro macOS System-Wide Hand Gesture Automation Engine (Dual Optical Engine).
    Features:
    - 👈 / 👉 Swipe Left/Right: Switch Apps / Windows (Cmd+Tab / Cmd+Shift+Tab)
    - 🤏 Pinch & Drag: Move active application window / cursor
    - 🖐️ Open Palm: Mission Control (Show All Apps)
    - ✊ Closed Fist: Minimize current active window (Cmd+M)
    - ✌️ Peace Sign: Screenshot
    - 👆 Index Finger UP: Proportional smooth page scrolling
    """
    def __init__(self):
        self.cap = None
        self.is_running = False
        self.last_gesture_time = 0
        self.cooldown_sec = 0.65  # Debounce gesture triggers

        if MP_AVAILABLE:
            self.mp_hands = mp.solutions.hands
            self.hands = self.mp_hands.Hands(
                max_num_hands=1,
                model_complexity=0, # Lightweight instant model for Python
                min_detection_confidence=0.25,
                min_tracking_confidence=0.25
            )
            self.mp_draw = mp.solutions.drawing_utils

        self.prev_x = None
        self.prev_y = None
        self.smooth_cursor_x = None
        self.smooth_cursor_y = None

    def auto_probe_cameras(self):
        """Auto-probes camera indices 0-3 for active sensor."""
        for idx in range(4):
            temp_cap = cv2.VideoCapture(idx)
            if temp_cap.isOpened():
                ret, frame = temp_cap.read()
                temp_cap.release()
                if ret and frame is not None and frame.size > 0:
                    return idx
        return 0

    def trigger_app_switch_next(self):
        """Switches to Next App (Cmd+Tab)."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("[Gesture Action] ➔ SWIPE RIGHT: Switching to Next Application (Cmd+Tab)")
            pyautogui.hotkey('command', 'tab')
            self.last_gesture_time = now

    def trigger_app_switch_prev(self):
        """Switches to Previous App (Cmd+Shift+Tab)."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("[Gesture Action] ⬅ SWIPE LEFT: Switching to Previous Application (Cmd+Shift+Tab)")
            pyautogui.hotkey('command', 'shift', 'tab')
            self.last_gesture_time = now

    def trigger_mission_control(self):
        """Triggers Mission Control / Show All Apps (Ctrl+Up)."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("[Gesture Action] 🖐️ OPEN PALM: Launching Mission Control (Ctrl+Up)")
            pyautogui.hotkey('ctrl', 'up')
            self.last_gesture_time = now

    def trigger_minimize_window(self):
        """Minimizes current window (Cmd+M)."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("[Gesture Action] ✊ CLOSED FIST: Minimizing Active Window (Cmd+M)")
            pyautogui.hotkey('command', 'm')
            self.last_gesture_time = now

    def trigger_screenshot(self):
        """Takes screenshot (Cmd+Shift+3)."""
        now = time.time()
        if now - self.last_gesture_time > self.cooldown_sec:
            print("[Gesture Action] ✌️ PEACE SIGN: Taking Screenshot")
            pyautogui.hotkey('command', 'shift', '3')
            self.last_gesture_time = now

    def run(self):
        cam_idx = self.auto_probe_cameras()
        self.cap = cv2.VideoCapture(cam_idx)

        if not self.cap.isOpened():
            print("[Error] Could not open camera.")
            return

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        self.is_running = True
        print("\n" + "="*75)
        print("  ✦ STARK PRO macOS HAND GESTURE CONTROL (DUAL OPTICAL ENGINE ACTIVE) ✦")
        print("  GESTURES:")
        print("    👉 Swipe Right       --> Switch to Next App (Cmd+Tab)")
        print("    👈 Swipe Left        --> Switch to Previous App (Cmd+Shift+Tab)")
        print("    🖐️ Open Palm         --> Mission Control / Show All Apps")
        print("    ✊ Closed Fist       --> Minimize Active Window (Cmd+M)")
        print("    🤏 Pinch & Drag      --> Move App Window / Cursor")
        print("    ✌️ Peace Sign        --> Screenshot")
        print("    Press 'q' in camera window to exit gesture control")
        print("="*75 + "\n")

        screen_w, screen_h = pyautogui.size()

        while self.is_running and self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret or frame is None:
                continue

            frame = cv2.flip(frame, 1)
            h, w, c = frame.shape

            frame_enhanced = cv2.convertScaleAbs(frame, alpha=1.2, beta=15)
            rgb_frame = cv2.cvtColor(frame_enhanced, cv2.COLOR_BGR2RGB)
            rgb_frame.flags.writeable = False

            hand_tracked = False

            if MP_AVAILABLE:
                results = self.hands.process(rgb_frame)

                if results.multi_hand_landmarks:
                    hand_tracked = True
                    for hand_landmarks in results.multi_hand_landmarks:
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
                        if palm_scale < 0.01:
                            palm_scale = 0.1

                        rel_pinch = pt_dist(index_tip, thumb_tip) / palm_scale

                        # Swipe Velocity Tracking
                        curr_x = wrist.x
                        if self.prev_x is not None:
                            dx = (curr_x - self.prev_x) / palm_scale
                            if dx > 0.8:
                                self.trigger_app_switch_next()
                            elif dx < -0.8:
                                self.trigger_app_switch_prev()

                        self.prev_x = curr_x

                        # Relative Finger Extension States
                        index_ext = pt_dist(wrist, index_tip) / palm_scale > 1.25
                        middle_ext = pt_dist(wrist, middle_tip) / palm_scale > 1.25
                        ring_ext = pt_dist(wrist, ring_tip) / palm_scale > 1.25
                        pinky_ext = pt_dist(wrist, pinky_tip) / palm_scale > 1.25

                        ext_count = sum([index_ext, middle_ext, ring_ext, pinky_ext])

                        # Gesture Classification Engine
                        if ext_count == 4 and rel_pinch > 0.75:
                            self.trigger_mission_control()
                            cv2.putText(frame, "GESTURE: OPEN PALM [MISSION CONTROL]", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 200), 2)

                        elif ext_count == 0 and rel_pinch > 0.35:
                            self.trigger_minimize_window()
                            cv2.putText(frame, "GESTURE: CLOSED FIST [MINIMIZE APP]", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

                        elif index_ext and middle_ext and not ring_ext and not pinky_ext:
                            self.trigger_screenshot()
                            cv2.putText(frame, "GESTURE: PEACE SIGN [SCREENSHOT]", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

                        elif rel_pinch < 0.45:
                            raw_cx = int(index_tip.x * screen_w)
                            raw_cy = int(index_tip.y * screen_h)

                            if self.smooth_cursor_x is None:
                                self.smooth_cursor_x, self.smooth_cursor_y = raw_cx, raw_cy
                            else:
                                self.smooth_cursor_x = 0.5 * self.smooth_cursor_x + 0.5 * raw_cx
                                self.smooth_cursor_y = 0.5 * self.smooth_cursor_y + 0.5 * raw_cy

                            pyautogui.moveTo(int(self.smooth_cursor_x), int(self.smooth_cursor_y), _pause=False)
                            cv2.putText(frame, "GESTURE: PINCH & MOVE APP", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 240, 255), 2)

                        elif index_ext and not middle_ext and not ring_ext and not pinky_ext:
                            scroll_val = int((0.5 - index_tip.y) * 45)
                            pyautogui.scroll(scroll_val)
                            cv2.putText(frame, f"GESTURE: SCROLL ({scroll_val})", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 170, 0), 2)

            # Fallback Optical Contour Centroid Tracking if MediaPipe is initializing
            if not hand_tracked:
                hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
                lower_skin = np.array([0, 20, 70], dtype=np.uint8)
                upper_skin = np.array([20, 255, 255], dtype=np.uint8)
                mask = cv2.inRange(hsv, lower_skin, upper_skin)
                contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

                if contours:
                    max_c = max(contours, key=cv2.contourArea)
                    if cv2.contourArea(max_c) > 2500:
                        (cx, cy), radius = cv2.minEnclosingCircle(max_c)
                        curr_x = cx / w
                        if self.prev_x is not None:
                            dx = curr_x - self.prev_x
                            if dx > 0.18:
                                self.trigger_app_switch_next()
                            elif dx < -0.18:
                                self.trigger_app_switch_prev()
                        self.prev_x = curr_x

                        center = (int(cx), int(cy))
                        cv2.circle(frame, center, int(radius), (0, 240, 255), 2)
                        cv2.putText(frame, "OPTICAL SKIN CONTOUR LOCK ACTIVE", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 200), 2)
                else:
                    self.prev_x = None

            cv2.putText(frame, "JARVIS PRO HAND GESTURE CONTROL (DUAL OPTICAL ENGINE)", (20, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 240, 255), 1)
            cv2.imshow("JARVIS Pro macOS Hand Gesture Automation", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    app = MacHandGestureControlApp()
    app.run()
