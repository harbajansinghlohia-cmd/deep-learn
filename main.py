import cv2
from detector import detect_objects
from speech import speak

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    objects = detect_objects(frame)

    for obj in objects:
        speak(obj)

    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()