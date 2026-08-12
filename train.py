from ultralytics import YOLO

model = YOLO("runs/detect/runs/core_detection_v2/weights/best.pt")

model.train(
    data="dataset final/data.yaml",
    epochs=150,
    imgsz=640,
    batch=2,
    workers=0,
    patience=20,
    project="runs/detect",
    name="core_detection_v3",
    pretrained=True,
    cache=False,
    device="cpu",
    exist_ok=True
)