import time
import config

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False

class MotionSensorEngine:
    """
    OpenCV Real-Time Webcam Motion Sensor Engine.
    Detects hand waves & physical motion in front of the Mac camera!
    """
    def __init__(self):
        pass

    def scan_motion(self, scan_duration: float = 3.0) -> tuple[bool, str]:
        """
        Scans webcam for physical motion / hand wave over specified duration.
        Returns (True, status_msg) if motion detected.
        """
        if not OPENCV_AVAILABLE:
            return False, "OpenCV not available for motion sensing."

        try:
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                return False, "Camera unavailable for motion sensing."

            ret, frame1 = cap.read()
            ret, frame2 = cap.read()

            start_time = time.time()
            motion_detected = False
            max_delta = 0

            while time.time() - start_time < scan_duration and cap.isOpened():
                if not ret:
                    break

                diff = cv2.absdiff(frame1, frame2)
                gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
                blur = cv2.GaussianBlur(gray, (5, 5), 0)
                _, thresh = cv2.threshold(blur, 20, 255, cv2.THRESH_BINARY)
                dilated = cv2.dilate(thresh, None, iterations=3)
                contours, _ = cv2.findContours(dilated, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

                for contour in contours:
                    area = cv2.contourArea(contour)
                    if area > 1500:
                        motion_detected = True
                        max_delta = max(max_delta, int(area))

                frame1 = frame2
                ret, frame2 = cap.read()

            cap.release()

            if motion_detected:
                return True, f"🖐️ Hand Wave / Motion Signal Captured! (Amplitude: {max_delta} px)"
            else:
                return False, "No physical motion detected in optical field."

        except Exception as e:
            return False, f"Motion sensor error: {e}"
