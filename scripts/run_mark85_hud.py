import os
import sys

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from ui.stark_mark85_hud import StarkMark85HUDWindow

if __name__ == "__main__":
    app = StarkMark85HUDWindow()
    app.run()
