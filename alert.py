import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import datetime
import os
import cv2

def save_screenshot(frame, animal_name):
    """
    Saves the frame to a 'detections' folder with a timestamp.
    """
    if not os.path.exists("detections"):
        os.makedirs("detections")
    
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    # Clean animal name for filename
    safe_name = "".join([c for c in animal_name if c.isalpha() or c.isdigit() or c==' ']).strip().replace(' ', '_')
    filename = f"detections/{safe_name}_{timestamp}.jpg"
    
    # Add timestamp text to the image before saving
    saved_frame = frame.copy()
    overlay_text = f"{animal_name.upper()} - {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    cv2.putText(saved_frame, overlay_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    
    cv2.imwrite(filename, saved_frame)
    print(f"[INFO] Screenshot saved: {filename}")


def send_console_alert(animal_name, confidence):
    """
    Sends an alert to the console.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[ALERT] {timestamp} - Detected {animal_name} with {confidence:.2f}% confidence!")
    print("WARNING: Wild Animal Detected!\n")

def send_email_alert(animal_name, confidence, receiver_email, sender_email, sender_password):
    """
    Sends an alert via email.
    Note: Requires a valid sender_email and App Password (if using Gmail).
    """
    subject = f"Wild Animal Alert: {animal_name} Detected!"
    body = f"A {animal_name} was detected with {confidence:.2f}% confidence at {datetime.datetime.now()}."
    
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        # Connect to the server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, receiver_email, text)
        server.quit()
        print(f"[INFO] Email alert sent to {receiver_email}")
    except Exception as e:
        print(f"[ERROR] Failed to send email: {e}")

if __name__ == "__main__":
    # Test alert
    send_console_alert("Test Lion", 99.9)
