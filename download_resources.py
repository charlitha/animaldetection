import urllib.request
import os

LABELS_URL = "https://raw.githubusercontent.com/pytorch/hub/master/imagenet_classes.txt"
MODEL_URL = "https://github.com/onnx/models/raw/main/validated/vision/classification/mobilenet/model/mobilenetv2-7.onnx"

def download_file(url, filename):
    if os.path.exists(filename):
        print(f"[INFO] {filename} already exists. Skipping download.")
        return
    
    print(f"[INFO] Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, filename)
        print(f"[SUCCESS] Downloaded {filename}")
    except Exception as e:
        print(f"[ERROR] Failed to download {filename}: {e}")

if __name__ == "__main__":
    print("Downloading lightweight model resources...")
    download_file(LABELS_URL, "imagenet_classes.txt")
    download_file(MODEL_URL, "mobilenetv2-7.onnx")
