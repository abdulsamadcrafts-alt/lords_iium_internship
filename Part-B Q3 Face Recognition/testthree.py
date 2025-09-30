import cv2

print("Testing camera open for indices 0 to 3")

for i in range(4):
    cap = cv2.VideoCapture(i)
    if cap.isOpened():
        print(f"Camera index {i} opened successfully!")
        cap.release()
    else:
        print(f"Camera index {i} failed to open.")
