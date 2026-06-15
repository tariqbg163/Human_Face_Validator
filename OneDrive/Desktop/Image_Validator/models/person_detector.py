from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def is_person(image):

    result = model.predict(
        image,
        verbose=False
    )

    boxes = result[0].boxes

    person_count = 0

    for box in boxes:

        cls = int(box.cls)

        if cls == 0:
            person_count += 1

    return person_count == 1