import cv2

print("Opening camera...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot open camera")
    exit()

print("Camera opened. Press ESC to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    cv2.imshow("Simple Camera Test", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC key
        print("ESC pressed. Exiting...")
        break

cap.release()
cv2.destroyAllWindows()
print("Test ended.")
