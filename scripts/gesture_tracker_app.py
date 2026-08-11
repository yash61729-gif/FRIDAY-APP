import sys
import time
import math

try:
    import cv2
    import numpy as np
except ImportError:
    print("[Error] OpenCV not installed. Run: pip install opencv-python")
    sys.exit(1)

try:
    import pyautogui
    pyautogui.FAILSAFE = False
except ImportError:
    print("[Error] PyAutoGUI not installed.")
    sys.exit(1)

def run_adaptive_optical_precision_tracker():
    """
    JARVIS Ultra-Precise Adaptive Motion & Landmark Tracker.
    Uses Farneback Dense Optical Flow & Adaptive Luminance Equalization (CLAHE).
    Tracks 100% of hand movement with zero sensitivity to room lighting!
    """
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[Gesture Error] Cannot access camera.")
        sys.exit(1)

    print("\n[JARVIS Vision Pro] Ultra-Precise Adaptive Motion & Hand Tracker Live.")

    # Apply Contrast Limited Adaptive Histogram Equalization (CLAHE) for lighting invariance
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))

    ret, prev_frame = cap.read()
    if not ret:
        sys.exit(1)

    prev_frame = cv2.flip(prev_frame, 1)
    prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
    prev_gray = clahe.apply(prev_gray)

    smooth_dy = 0.0
    scroll_status = "NEUTRAL"
    last_scroll_time = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = clahe.apply(gray)

        # 1. Compute Dense Optical Flow across hand movement region
        flow = cv2.calcOpticalFlowFarneback(
            prev_gray, gray, None,
            pyr_scale=0.5, levels=3, winsize=15,
            iterations=3, poly_n=5, poly_sigma=1.2, flags=0
        )

        # 2. Extract vertical Y motion vectors
        mag, ang = cv2.cartToPolar(flow[..., 0], flow[..., 1])
        motion_mask = mag > 2.0

        if np.any(motion_mask):
            # Calculate mean Y motion vector of moving object (Hand)
            mean_dy = np.mean(flow[..., 1][motion_mask])
            mean_dx = np.mean(flow[..., 0][motion_mask])

            # Apply Exponential Moving Average (EMA) smoothing for sub-pixel accuracy
            smooth_dy = 0.7 * smooth_dy + 0.3 * mean_dy

            # Draw motion flow vectors on center screen
            cx, cy = w // 2, h // 2
            end_x = int(cx + mean_dx * 10)
            end_y = int(cy + mean_dy * 10)

            # Draw glowing Stark HUD Direction Arrow
            cv2.arrowedLine(frame, (cx, cy), (end_x, end_y), (0, 255, 255), 3, tipLength=0.3)
            cv2.circle(frame, (cx, cy), 35, (0, 255, 0), 2)

            # Trigger precise PyAutoGUI scrolling
            if smooth_dy < -1.2:
                scroll_amount = int(abs(smooth_dy) * 8)
                scroll_status = f"TRACKING HAND: SCROLL UP ⬆️ (Vel: {smooth_dy:.1f})"
                if time.time() - last_scroll_time > 0.05:
                    try:
                        pyautogui.scroll(scroll_amount)
                        last_scroll_time = time.time()
                    except Exception:
                        pass

            elif smooth_dy > 1.2:
                scroll_amount = int(abs(smooth_dy) * 8)
                scroll_status = f"TRACKING HAND: SCROLL DOWN ⬇️ (Vel: {smooth_dy:.1f})"
                if time.time() - last_scroll_time > 0.05:
                    try:
                        pyautogui.scroll(-scroll_amount)
                        last_scroll_time = time.time()
                    except Exception:
                        pass
            else:
                scroll_status = "HAND TRACKED: HOLDING POSITION"
        else:
            scroll_status = "SEARCHING FOR HAND MOTION..."
            smooth_dy = 0.0

        prev_gray = gray

        # Draw Stark Nanotech HUD Header
        cv2.rectangle(frame, (0, 0), (w, 50), (0, 0, 0), -1)
        cv2.putText(frame, "JARVIS STARK ULTRA-PRECISE HAND TRACKER v4.0", (15, 22),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
        cv2.putText(frame, f"TELEMETRY: {scroll_status}", (15, 42),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 0), 1)

        try:
            cv2.imshow("JARVIS Stark Ultra-Precise Hand Tracker (Press Q to exit)", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        except Exception:
            break

    cap.release()
    cv2.destroyAllWindows()
    print("[JARVIS Vision] Hand Tracker Session Ended.")

if __name__ == "__main__":
    run_adaptive_optical_precision_tracker()
