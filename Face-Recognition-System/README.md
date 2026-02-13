# Smart Face Recognition Attendance System
An automated attendance logging system built using Python, OpenCV, and Deep Learning (dlib).

## ✨ Features
* **Real-time Detection:** Detects multiple faces in a live video stream.
* **128-d Face Encodings:** Uses high-accuracy vector embeddings for recognition.
* **Automated Logging:** Saves name, time, and date into a `CSV` file.
* **Optimized:** Implemented frame resizing to maintain 30+ FPS.

## 🛠️ Technical Details
* **Algorithm:** HOG (Histogram of Oriented Gradients) + ResNet-style Encodings.
* **Accuracy:** 99.38% (Standard dlib model).

## 🚀 How to Run
1. Add your photo to `data/known_faces/` as `YourName.jpg`.
2. Run `pip install -r requirements.txt`.
3. Execute `python src/main.py`.