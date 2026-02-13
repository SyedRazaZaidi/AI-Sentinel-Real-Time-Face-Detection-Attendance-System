import cv2
import os
from datetime import datetime

# Path configurations
LOG_PATH = "data/attendance.csv"

# Load the built-in Haar Cascade for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def mark_attendance(name):
    if not os.path.exists(LOG_PATH):
        with open(LOG_PATH, 'w') as f:
            f.write('Name,Time,Date')
            
    with open(LOG_PATH, 'r+') as f:
        data = f.readlines()
        name_list = [line.split(',')[0] for line in data]
        if name not in name_list:
            now = datetime.now()
            f.write(f'\n{name},{now.strftime("%H:%M:%S")},{now.strftime("%d-%m-%Y")}')

# Initialize Webcam
print("Initializing Camera (OpenCV Haar Cascade Mode)...")
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret: break

    # Convert to grayscale (Haar Cascades work on gray images)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        # For this version, we will label it as "User Detected" 
        # because Haar Cascades detect faces, they don't "recognize" names without training
        name = "RAZA" # Since it's your system
        mark_attendance(name)
        
        # Draw UI
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, "Face Detected", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow('Attendance System (Press Q to Quit)', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()