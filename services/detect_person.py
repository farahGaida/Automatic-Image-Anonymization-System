from ultralytics import YOLO
import config

model = YOLO(config.PERSON_MODEL)

def detect_person(image):

    results = model(image)

    boxes = []

    for r in results:
        for cls, box in zip(r.boxes.cls, r.boxes.xyxy):

            if int(cls) == 0:  # class person
                boxes.append(box.tolist())

    return boxes