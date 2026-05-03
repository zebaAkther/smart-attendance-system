import cv2
from recognize import recognize_face
from database import mark_attendance

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Mac camera fix
cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

seen_names = set()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera not working")
        break

    frame = cv2.resize(frame, (640, 480))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:

        face = frame[y:y+h, x:x+w]

        if face.size == 0:
            continue

        name = recognize_face(face)

        if name != "Unknown" and name not in seen_names:
            mark_attendance(name)
            print(f"{name} marked present")
            seen_names.add(name)

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, name, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("Smart Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        print("Exiting...")
        break

cap.release()
cv2.destroyAllWindows()