import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'  # suppress TF info message

import cv2
import mediapipe as mp

print("Initializing MediaPipe Face Detection and Face Mesh...")

mp_face_detection = mp.solutions.face_detection
mp_face_mesh = mp.solutions.face_mesh

face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.5)
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Cannot open webcam")
    exit()

print("Starting camera capture loop. Press ESC to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Face detection
    face_results = face_detection.process(rgb)
    if face_results.detections:
        for detection in face_results.detections:
            bboxC = detection.location_data.relative_bounding_box
            h, w, _ = frame.shape
            x, y, bw, bh = int(bboxC.xmin * w), int(bboxC.ymin * h), int(bboxC.width * w), int(bboxC.height * h)
            cv2.rectangle(frame, (x, y), (x + bw, y + bh), (255, 255, 255), 2)

    # Face mesh detection
    mesh_results = face_mesh.process(rgb)
    if mesh_results.multi_face_landmarks:
        for landmarks in mesh_results.multi_face_landmarks:
            h, w, _ = frame.shape

            # Nose tip
            nose = landmarks.landmark[1]
            cv2.circle(frame, (int(nose.x * w), int(nose.y * h)), 6, (0, 255, 0), -1)

            # Left and right eyes
            left_eye = landmarks.landmark[33]
            right_eye = landmarks.landmark[263]
            cv2.circle(frame, (int(left_eye.x * w), int(left_eye.y * h)), 6, (255, 0, 0), -1)
            cv2.circle(frame, (int(right_eye.x * w), int(right_eye.y * h)), 6, (255, 0, 0), -1)

    cv2.imshow("Face + Features", frame)
    key = cv2.waitKey(1)
    if key == 27:  # ESC
        print("ESC pressed. Exiting.")
        break

cap.release()
cv2.destroyAllWindows()
print("Program ended.")
