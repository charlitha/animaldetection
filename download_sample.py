import urllib.request
import os

def download_image():
    # URL of a sample lion image (public domain or similar)
    url = "https://upload.wikimedia.org/wikipedia/commons/thumb/7/73/Lion_waiting_in_Namibia.jpg/800px-Lion_waiting_in_Namibia.jpg"
    filename = "sample_lion.jpg"
    
    try:
        print(f"Downloading {filename}...")
        urllib.request.urlretrieve(url, filename)
        print("Download complete.")
    except Exception as e:
        print(f"Failed to download image: {e}")

if __name__ == "__main__":
    download_image()
