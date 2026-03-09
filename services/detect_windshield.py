from ultralytics import YOLO
import config

model = YOLO(config.WINDSHIELD_MODEL)

def detect_windshield(image):

    results = model(image)

    boxes = []

    for r in results:
        for box in r.boxes.xyxy:
            boxes.append(box.tolist())

    return boxes