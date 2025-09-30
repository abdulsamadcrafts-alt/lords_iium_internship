print("Test started")

import cv2

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Cannot open camera")
else:
    print("Camera opened successfully")

ret, frame = cap.read()
if not ret:
    print("Failed to grab frame")
else:
    print("Frame grabbed")

cap.release()
print("Test ended")
