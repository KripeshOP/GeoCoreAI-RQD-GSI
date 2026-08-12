import cv2


def box_area(box):
    """
    Calculate bounding-box area.
    """

    x1, y1, x2, y2 = box

    return max(0, x2 - x1) * max(0, y2 - y1)


def filter_boxes(
    boxes,
    confidence_threshold=0.25,
    nms_threshold=0.40,
    min_area=300
):
    """
    Clean YOLO detections without aggressively removing
    valid drill-core pieces.

    Parameters
    ----------
    boxes:
        YOLO detection boxes.

    confidence_threshold:
        Minimum confidence accepted.

    nms_threshold:
        IoU threshold used for duplicate suppression.

    min_area:
        Minimum bounding-box area in pixels.

    Returns
    -------
    list
        Filtered YOLO boxes.
    """

    candidate_boxes = []
    scores = []

    # =====================================================
    # STEP 1 - BASIC FILTERING
    # =====================================================

    for box in boxes:

        x1, y1, x2, y2 = box.xyxy[0].tolist()

        confidence = float(
            box.conf[0]
        )

        width = x2 - x1
        height = y2 - y1

        area = width * height

        # -------------------------------------------------
        # Confidence filter
        # -------------------------------------------------

        if confidence < confidence_threshold:
            continue

        # -------------------------------------------------
        # Very tiny detection filter
        # -------------------------------------------------

        if area < min_area:
            continue

        # -------------------------------------------------
        # Invalid geometry
        # -------------------------------------------------

        if width <= 0 or height <= 0:
            continue

        candidate_boxes.append(box)

        scores.append(confidence)

    # =====================================================
    # STEP 2 - NMS
    # =====================================================

    if not candidate_boxes:

        return []

    bboxes = []

    for box in candidate_boxes:

        x1, y1, x2, y2 = box.xyxy[0].tolist()

        bboxes.append(
            [
                int(x1),
                int(y1),
                int(x2 - x1),
                int(y2 - y1)
            ]
        )

    indices = cv2.dnn.NMSBoxes(
        bboxes,
        scores,
        score_threshold=confidence_threshold,
        nms_threshold=nms_threshold
    )

    # =====================================================
    # STEP 3 - RETURN FINAL BOXES
    # =====================================================

    if len(indices) == 0:

        return []

    final_boxes = []

    for index in indices.flatten():

        final_boxes.append(
            candidate_boxes[index]
        )

    # =====================================================
    # SORT TOP-TO-BOTTOM / LEFT-TO-RIGHT
    # =====================================================

    final_boxes.sort(
        key=lambda box: (
            float(box.xyxy[0][1]),
            float(box.xyxy[0][0])
        )
    )

    return final_boxes