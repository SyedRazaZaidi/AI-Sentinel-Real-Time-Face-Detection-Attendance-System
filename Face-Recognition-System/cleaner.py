import cv2
import os

# Path to your photo
old_path = "data/known_faces/raza.jpg"
new_path = "data/known_faces/raza_new.jpg"

# 1. Read the image using OpenCV
img = cv2.imread(old_path)

if img is not None:
    # 2. Force resize to a standard web resolution
    img_resized = cv2.resize(img, (640, 480))
    # 3. Write it back to force 8-bit encoding
    cv2.imwrite(new_path, img_resized)
    # 4. Replace the old file
    os.remove(old_path)
    os.rename(new_path, old_path)
    print("SUCCESS: Your photo is now sanitized.")
else:
    print("ERROR: Could not find data/known_faces/raza.jpg")