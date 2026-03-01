import cv2
import model
import os

def test_on_image(image_path):
    if not os.path.exists(image_path):
        print(f"[ERROR] Image {image_path} not found. Run download_sample.py first.")
        return

    print(f"Testing model on {image_path}...")
    frame = cv2.imread(image_path)
    
    if frame is None:
        print("[ERROR] Failed to load image.")
        return

    result = model.detect_animal(frame)
    
    if result:
        label, confidence = result
        print(f"[SUCCESS] Detected: {label} with {confidence:.2f}% confidence.")
        if label in model.WILD_ANIMALS:
            print("[ALERT] This is a Wild Animal!")
        else:
            print("[INFO] Not classified as a dangerous wild animal in our list.")
    else:
        print("[INFO] No wild animal detected (or low confidence).")

if __name__ == "__main__":
    test_on_image("sample_lion.jpg")
