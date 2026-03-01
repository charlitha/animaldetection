import sys
print(f"Python Executable: {sys.executable}")
print(f"Python Version: {sys.version}")

try:
    import numpy
    print("numpy: INSTALLED")
except ImportError as e:
    print(f"numpy: MISSING ({e})")

try:
    import cv2
    print("opencv-python: INSTALLED")
except ImportError as e:
    print(f"opencv-python: MISSING ({e})")

try:
    import tensorflow
    print("tensorflow: INSTALLED")
except ImportError as e:
    print(f"tensorflow: MISSING ({e})")
