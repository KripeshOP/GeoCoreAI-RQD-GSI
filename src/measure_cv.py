import os
import csv

import cv2
import numpy as np


def measure(
    folder="output/pieces",
    core_diameter=5.47
):
    """
    Measure detected drill-core pieces using computer vision.

    Parameters
    ----------
    folder : str
        Folder containing cropped core-piece images.

    core_diameter : float
        Actual core diameter in cm.

    Returns
    -------
    dict
        Core measurements and fragmentation statistics.
    """

    # =====================================================
    # INITIALIZATION
    # =====================================================

    length_data = []

    total_detected_length = 0.0
    total_valid_length = 0.0

    print("\nMeasuring Core Pieces...\n")

    # =====================================================
    # CHECK INPUT FOLDER
    # =====================================================

    if not os.path.exists(folder):

        print(
            f"Warning: folder '{folder}' does not exist."
        )

        return {
            "pieces": 0,
            "total_detected_length": 0.0,
            "total_valid_length": 0.0,
            "average_piece_length": 0.0,
            "maximum_piece_length": 0.0,
            "minimum_piece_length": 0.0,
            "pieces_over_10cm": 0,
            "fracture_count": 0,
            "fracture_density": 0.0
        }

    # =====================================================
    # PROCESS EACH CORE PIECE
    # =====================================================

    for file in sorted(os.listdir(folder)):

        if not file.lower().endswith(".png"):
            continue

        path = os.path.join(
            folder,
            file
        )

        img = cv2.imread(path)

        if img is None:
            continue

        # -------------------------------------------------
        # Convert to grayscale
        # -------------------------------------------------

        gray = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2GRAY
        )

        # -------------------------------------------------
        # Gaussian blur
        # -------------------------------------------------

        blur = cv2.GaussianBlur(
            gray,
            (5, 5),
            0
        )

        # -------------------------------------------------
        # Otsu thresholding
        # -------------------------------------------------

        _, thresh = cv2.threshold(
            blur,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )

        # -------------------------------------------------
        # Find contours
        # -------------------------------------------------

        contours, _ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        if len(contours) == 0:
            continue

        # -------------------------------------------------
        # Select largest contour
        # -------------------------------------------------

        cnt = max(
            contours,
            key=cv2.contourArea
        )

        # -------------------------------------------------
        # Minimum-area bounding rectangle
        # -------------------------------------------------

        rect = cv2.minAreaRect(cnt)

        width, height = rect[1]

        if width <= 0 or height <= 0:
            continue

        # -------------------------------------------------
        # Determine apparent dimensions
        # -------------------------------------------------

        length_px = max(
            width,
            height
        )

        diameter_px = min(
            width,
            height
        )

        if diameter_px <= 0:
            continue

        # -------------------------------------------------
        # Pixel-to-centimetre conversion
        # -------------------------------------------------

        pixels_per_cm = (
            diameter_px /
            core_diameter
        )

        if pixels_per_cm <= 0:
            continue

        # -------------------------------------------------
        # Estimate core-piece length
        # -------------------------------------------------

        length_cm = (
            length_px /
            pixels_per_cm
        )

        # -------------------------------------------------
        # Accumulate lengths
        # -------------------------------------------------

        total_detected_length += length_cm

        # RQD convention:
        # pieces >= 10 cm are considered valid
        # for the RQD numerator.

        if length_cm >= 10:

            total_valid_length += length_cm

        length_data.append(
            [
                file,
                round(length_cm, 2)
            ]
        )

        print(
            f"{file:20s} : "
            f"{length_cm:.2f} cm"
        )

    # =====================================================
    # SAVE LENGTH DATA
    # =====================================================

    os.makedirs(
        "output",
        exist_ok=True
    )

    with open(
        "output/lengths.csv",
        "w",
        newline=""
    ) as f:

        writer = csv.writer(f)

        writer.writerow(
            [
                "Piece",
                "Length_cm"
            ]
        )

        writer.writerows(
            length_data
        )

    # =====================================================
    # BASIC STATISTICS
    # =====================================================

    lengths = [
        item[1]
        for item in length_data
    ]

    pieces = len(lengths)

    if lengths:

        average_piece_length = (
            sum(lengths) /
            len(lengths)
        )

        maximum_piece_length = max(
            lengths
        )

        minimum_piece_length = min(
            lengths
        )

    else:

        average_piece_length = 0.0
        maximum_piece_length = 0.0
        minimum_piece_length = 0.0

    # =====================================================
    # FRAGMENTATION STATISTICS
    # =====================================================

    pieces_over_10cm = sum(
        1
        for length in lengths
        if length >= 10
    )

    # Approximate number of fractures
    # between detected pieces.

    fracture_count = max(
        pieces - 1,
        0
    )

    # Fractures per metre of detected core.

    detected_length_m = (
        total_detected_length /
        100.0
    )

    if detected_length_m > 0:

        fracture_density = (
            fracture_count /
            detected_length_m
        )

    else:

        fracture_density = 0.0

    # =====================================================
    # CONSOLE OUTPUT
    # =====================================================

    print("\n----------------------------------------")

    print(
        f"Detected Pieces       : {pieces}"
    )

    print(
        f"Total Detected Length : "
        f"{total_detected_length:.2f} cm"
    )

    print(
        f"Total Valid Length    : "
        f"{total_valid_length:.2f} cm"
    )

    print(
        f"Average Piece Length  : "
        f"{average_piece_length:.2f} cm"
    )

    print(
        f"Maximum Piece Length  : "
        f"{maximum_piece_length:.2f} cm"
    )

    print(
        f"Minimum Piece Length  : "
        f"{minimum_piece_length:.2f} cm"
    )

    print(
        f"Pieces >= 10 cm       : "
        f"{pieces_over_10cm}"
    )

    print(
        f"Fracture Count        : "
        f"{fracture_count}"
    )

    print(
        f"Fracture Density      : "
        f"{fracture_density:.2f} fractures/m"
    )

    print("----------------------------------------")

    print(
        "\nLengths saved to "
        "output/lengths.csv"
    )

    # =====================================================
    # RETURN RESULTS
    # =====================================================

    return {

        "pieces":
            pieces,

        "total_detected_length":
            round(
                total_detected_length,
                2
            ),

        "total_valid_length":
            round(
                total_valid_length,
                2
            ),

        "average_piece_length":
            round(
                average_piece_length,
                2
            ),

        "maximum_piece_length":
            round(
                maximum_piece_length,
                2
            ),

        "minimum_piece_length":
            round(
                minimum_piece_length,
                2
            ),

        "pieces_over_10cm":
            pieces_over_10cm,

        "fracture_count":
            fracture_count,

        "fracture_density":
            round(
                fracture_density,
                2
            )
    }


# =====================================================
# DIRECT TEST
# =====================================================

if __name__ == "__main__":

    result = measure()

    print(
        "\n========== RETURNED DICTIONARY ==========\n"
    )

    for key, value in result.items():

        print(
            f"{key} : {value}"
        )