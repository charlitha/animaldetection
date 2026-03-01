import os
import shutil

if os.path.exists("detections"):
    print("[INFO] Cleaning up detections folder...")
    shutil.rmtree("detections")
    os.makedirs("detections")
    print("[INFO] Detections folder reset.")
