import os
import shutil
import cv2
from ultralytics import YOLO
from src.filter_boxes import filter_boxes


def crop_pieces(image_path="temp/input.jpg"):

  
    model = YOLO(
    "runs/detect/runs/detect/core_detection_v3/weights/best.pt"
)

 
    results = model.predict(
        source=image_path,
        conf=0.25,
        iou=0.40,
        save=False,
        verbose=False
    )

    image = cv2.imread(image_path)

  
    annotated = results[0].plot()

    os.makedirs("output", exist_ok=True)

    annotated_path = "output/annotated.jpg"

    cv2.imwrite(annotated_path, annotated)

  
    if os.path.exists("output/pieces"):
        shutil.rmtree("output/pieces")

    os.makedirs("output/pieces", exist_ok=True)

  
    boxes = filter_boxes(results[0].boxes)

    print(f"Original Detections : {len(results[0].boxes)}")
    print(f"Filtered Detections : {len(boxes)}")

  
    count = 0

    for box in boxes:

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        x1 = max(0, x1)
        y1 = max(0, y1)
        x2 = min(image.shape[1], x2)
        y2 = min(image.shape[0], y2)

        crop = image[y1:y2, x1:x2]

        if crop.size == 0:
            continue

        cv2.imwrite(
            f"output/pieces/piece_{count}.png",
            crop
        )

        count += 1

    print("\nCropping Completed Successfully!")
    print(f"Cropped {count} pieces.")

    return {
        "detections": count,
        "annotated_image": annotated_path
    }



if __name__ == "__main__":

    result = crop_pieces()

    print(result)