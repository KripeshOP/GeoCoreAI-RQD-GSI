from ultralytics import YOLO

model = YOLO(
    "runs/detect/runs/detect/core_detection_v3/weights/best.pt"
)

results = model.predict(
    source="images/test.jpg",
    conf=0.6,
    iou=0.5
)

boxes = results[0].boxes

print("="*50)

for i, box in enumerate(boxes):

    x1, y1, x2, y2 = box.xyxy[0].tolist()

    width = x2 - x1
    height = y2 - y1

    length_pixels = max(width, height)
    diameter_pixels = min(width, height)

    print(f"Piece {i+1}")
    print(f"Length(px): {length_pixels:.2f}")
    print(f"Diameter(px): {diameter_pixels:.2f}")
    print("-"*30)