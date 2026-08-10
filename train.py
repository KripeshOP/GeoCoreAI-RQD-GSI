from ultralytics import YOLO

model = YOLO("yolo11n.pt")

model.train(
    data="dataset/data.yaml",
    epochs=100,
    imgsz=640,
    batch=8,
    project="runs",
    name="core_detection_v2",
    exist_ok=True
)