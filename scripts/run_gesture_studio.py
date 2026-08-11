import os
import sys

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from ui.pro_gesture_studio import ProGestureStudioApp

if __name__ == "__main__":
    app = ProGestureStudioApp()
    app.run()
