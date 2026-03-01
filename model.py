import cv2
import numpy as np
import os

# Files required
MODEL_PATH = "mobilenetv2-7.onnx"
LABELS_PATH = "imagenet_classes.txt"

net = None
classes = []

# List of animals considered 'wild'
WILD_ANIMALS = {
    'lion', 'tiger', 'cheetah', 'leopard', 'jaguar', 
    'bear', 'sloth_bear', 'brown_bear', 'american_black_bear', 'ice_bear',
    'elephant', 'indian_elephant', 'african_elephant', 'tusker',
    'zebra', 'hyena', 'wolf', 'coyote', 'fox', 'wild_boar', 'warthog',
    'hippopotamus', 'rhinoceros', 'crocodile', 'alligator'
}

def load_resources():
    global net, classes
    
    # Load Labels
    if os.path.exists(LABELS_PATH):
        with open(LABELS_PATH, 'r') as f:
            classes = [line.strip() for line in f.readlines()]
        print(f"[INFO] Loaded {len(classes)} classes.")
    else:
        print(f"[ERROR] {LABELS_PATH} not found. Run download_resources.py")
        return False

    # Load Model
    if os.path.exists(MODEL_PATH):
        try:
            net = cv2.dnn.readNetFromONNX(MODEL_PATH)
            print("[INFO] MobileNetV2 ONNX model loaded successfully.")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to load ONNX model: {e}")
            return False
    else:
        print(f"[ERROR] {MODEL_PATH} not found. Run download_resources.py")
        return False

# Initialize on import
load_resources()

def detect_animal(frame):
    """
    Predicts the content of the frame using OpenCV DNN.
    Returns: (label, confidence) if a wild animal is detected, else None.
    """
    if net is None or not classes:
        return None

    # Preprocess image for MobileNetV2 ONNX
    # Typically: resize to 224x224, mean subtraction, scaling
    # ImageNet Mean: [0.485, 0.456, 0.406] * 255 = [123.675, 116.28, 103.53]
    # Std: [0.229, 0.224, 0.225] * 255 = ~[58.395, 57.12, 57.375]
    # Scale factor = 1/std
    
    # However, different ONNX exports have different requirements.
    # The standard PyTorch MobileNetV2 export usually expects:
    # (image - mean) / std
    
    blob = cv2.dnn.blobFromImage(frame, 
                                 scalefactor=1/58.395, 
                                 size=(224, 224), 
                                 mean=(123.675, 116.28, 103.53), 
                                 swapRB=True, 
                                 crop=True)
    
    net.setInput(blob)
    preds = net.forward()
    
    # preds is result of Softmax or raw scores? 
    # Usually raw logits if not specified, but let's assume we need to softmax or just find max.
    # We'll normalize to get "confidence" as standard probability.
    
    preds = preds.flatten()
    class_id = np.argmax(preds)
    
    # Simple Softmax implementation to get percentage
    e_x = np.exp(preds - np.max(preds))
    softmax_probs = e_x / e_x.sum()
    confidence = softmax_probs[class_id] * 100
    
    if class_id < len(classes):
        label = classes[class_id].lower()
        
        # Check against wild animal list
        detected = False
        if label in WILD_ANIMALS:
            detected = True
        else:
            # Substring matching (e.g. 'african elephant' -> contains 'elephant')
            for wild in WILD_ANIMALS:
                if wild in label:
                    detected = True
                    break
        
        if detected:
            return label, confidence
            
    return None
