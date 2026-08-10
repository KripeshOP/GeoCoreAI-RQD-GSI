import os
import csv
import cv2
import numpy as np


def measure(folder="output/pieces"):

    NX_DIAMETER_CM = 5.47

    length_data = []
    total_detected_length = 0
    total_valid_length = 0

    print("\nMeasuring Core Pieces...\n")

    # -----------------------------
    # Process each cropped core piece
    # -----------------------------
    for file in sorted(os.listdir(folder)):

        if not file.endswith(".png"):
            continue

        path = os.path.join(folder, file)

        img = cv2.imread(path)

        if img is None:
            continue

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        blur = cv2.GaussianBlur(gray, (5, 5), 0)

        _, thresh = cv2.threshold(
            blur,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )

        contours, _ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        if len(contours) == 0:
            continue

        cnt = max(contours, key=cv2.contourArea)

        rect = cv2.minAreaRect(cnt)

        width, height = rect[1]

        if width == 0 or height == 0:
            continue

        # Long side = length
        length_px = max(width, height)

        # Short side = diameter
        diameter_px = min(width, height)

        pixels_per_cm = diameter_px / NX_DIAMETER_CM

        length_cm = length_px / pixels_per_cm

        total_detected_length += length_cm

        if length_cm >= 10:
            total_valid_length += length_cm

        length_data.append([
            file,
            round(length_cm, 2)
        ])

        print(f"{file:12s} : {length_cm:.2f} cm")

    # -----------------------------
    # Save CSV
    # -----------------------------
    os.makedirs("output", exist_ok=True)

    with open("output/lengths.csv", "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(["Piece", "Length_cm"])

        writer.writerows(length_data)

    print("\n------------------------------")
    print(f"Total Detected Length : {total_detected_length:.2f} cm")
    print(f"Total Valid Length    : {total_valid_length:.2f} cm")
    print("------------------------------")
    print("\nLengths saved to output/lengths.csv")

    return {
        "pieces": len(length_data),
        "total_detected_length": round(total_detected_length, 2),
        "total_valid_length": round(total_valid_length, 2)
    }


if __name__ == "__main__":

    result = measure()

    print("\nReturned Dictionary:")
    print(result)