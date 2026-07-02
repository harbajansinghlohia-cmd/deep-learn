from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8n.pt")

def detect_objects(frame):
    results = model(frame)

    detected_objects = []

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            name = model.names[cls]
            detected_objects.append(name)

    return list(set(detected_objects))