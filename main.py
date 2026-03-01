import sys
import time
import threading

# Robust import handling
try:
    import cv2
    import numpy
except ImportError as e:
    print(f"\n[CRITICAL ERROR] Missing dependencies: {e}")
    print("Please run: pip install opencv-python numpy tensorflow pillow")
    input("Press Enter to exit...")
    sys.exit(1)

try:
    import model
    import alert
except ImportError as e:
    print(f"\n[CRITICAL ERROR] Missing local modules: {e}")
    print("Ensure model.py and alert.py are in the same directory.")
    input("Press Enter to exit...")
    sys.exit(1)

# Configuration
CHECK_EVERY_N_FRAMES = 5
ALERT_COOLDOWN_SECONDS = 60
CONFIDENCE_THRESHOLD = 50.0

def main():
    print("[INFO] Starting Wild Animal Detection System...")
    print("[INFO] Loading Camera (this might take a moment)...")

    # Initialize Camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("[ERROR] Could not open webcam. Check if another app is using it.")
        print("[INFO] Attempting to open default camera (index 1)...")
        cap = cv2.VideoCapture(1)
        if not cap.isOpened():
            print("[FATAL] No camera found.")
            input("Press Enter to exit...")
            return

    # Check if model loaded
    if model.net is None:
        print("[WARNING] ONNX model failed to load in model.py.")
        print("[WARNING] Running in CAMERA ONLY mode (No Detection).")

    frame_count = 0
    last_alert_time = 0
    current_animal = None
    current_confidence = 0.0

    print("[INFO] System Ready. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Failed to read frame from camera.")
            break

        frame_count += 1
        
        # Run detection only if model exists
        if model.net and frame_count % CHECK_EVERY_N_FRAMES == 0:
            try:
                result = model.detect_animal(frame)
                
                if result:
                    label, confidence = result
                    if confidence >= CONFIDENCE_THRESHOLD:
                        current_animal = label
                        current_confidence = confidence
                        
                        # ALERT LOGIC
                        current_time = time.time()
                        if current_time - last_alert_time > ALERT_COOLDOWN_SECONDS:
                            t = threading.Thread(target=alert.send_console_alert, args=(label, confidence))
                            t.start()
                            
                            # Save Screenshot (run in main thread to avoid race conditions on frame or copy it)
                            # We pass a copy to be safe if we moved it to a thread, but here it's fast enough.
                            alert.save_screenshot(frame, label)
                            
                            last_alert_time = current_time
                    else:
                        current_animal = None
                else:
                    current_animal = None
            except Exception as e:
                print(f"[ERROR] Detection failed: {e}")

        # Draw UI
        if current_animal:
            label_text = f"WARNING: {current_animal.upper()} ({current_confidence:.1f}%)"
            color = (0, 0, 255) # Red
            cv2.putText(frame, label_text, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
            cv2.rectangle(frame, (0, 0), (frame.shape[1], frame.shape[0]), color, 10)
        else:
            status_text = "Safe: No Wild Animals Detected" if model.net else "Mode: Camera View Only (Model Failed)"
            cv2.putText(frame, status_text, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        cv2.imshow('Wild Animal Detection', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n[CRITICAL ERROR] Application crashed: {e}")
        input("Press Enter to exit...")
