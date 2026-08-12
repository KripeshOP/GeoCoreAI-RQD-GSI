from ultralytics import YOLO
model = YOLO(
    "runs/detect/runs/detect/core_detection_v3/weights/best.pt"
)

results = model.predict(
    source="temp/input.jpg",
    conf=0.65,
    iou=0.4,
    save=True,
    show_labels=False,
    show_conf=False
)

result = results[0]

boxes = result.boxes

print(f"Detected {len(boxes)} cores\n")

for i, box in enumerate(boxes):
    x1, y1, x2, y2 = map(float, box.xyxy[0])
    conf = float(box.conf[0])

    print(
        f"Core {i+1}: "
        f"Conf={conf:.2f}, "
        f"x1={x1:.1f}, y1={y1:.1f}, "
        f"x2={x2:.1f}, y2={y2:.1f}"
    )