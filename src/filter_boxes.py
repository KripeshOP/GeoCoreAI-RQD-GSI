import cv2

def box_inside(boxA, boxB, threshold=0.9):
    """
    Returns True if boxA is almost completely inside boxB
    """

    ax1, ay1, ax2, ay2 = boxA
    bx1, by1, bx2, by2 = boxB

    inter_x1 = max(ax1, bx1)
    inter_y1 = max(ay1, by1)
    inter_x2 = min(ax2, bx2)
    inter_y2 = min(ay2, by2)

    inter_area = max(0, inter_x2 - inter_x1) * max(0, inter_y2 - inter_y1)

    areaA = (ax2 - ax1) * (ay2 - ay1)

    if areaA == 0:
        return False

    return inter_area / areaA > threshold


def filter_boxes(boxes):

    bboxes = []
    scores = []

    # -------------------------
    # Step 1: Remove tiny and square boxes
    # -------------------------

    filtered_boxes = []

    for box in boxes:

        x1, y1, x2, y2 = box.xyxy[0].tolist()

        conf = float(box.conf[0])

        w = x2 - x1
        h = y2 - y1

        area = w * h

        if area < 300:
            continue

        aspect = max(w, h) / max(1, min(w, h))

        if aspect < 1.3:
            continue

        filtered_boxes.append(box)

    # -------------------------
    # Step 2: Remove nested boxes
    # -------------------------

    final_boxes = []

    for i, box1 in enumerate(filtered_boxes):

        x1, y1, x2, y2 = box1.xyxy[0].tolist()

        remove = False

        for j, box2 in enumerate(filtered_boxes):

            if i == j:
                continue

            xx1, yy1, xx2, yy2 = box2.xyxy[0].tolist()

            if box_inside(
                (x1, y1, x2, y2),
                (xx1, yy1, xx2, yy2)
            ):
                remove = True
                break

        if not remove:
            final_boxes.append(box1)

    # -------------------------
    # Step 3: OpenCV NMS
    # -------------------------

    bboxes = []
    scores = []

    for box in final_boxes:

        x1, y1, x2, y2 = box.xyxy[0].tolist()

        conf = float(box.conf[0])

        bboxes.append([
            int(x1),
            int(y1),
            int(x2 - x1),
            int(y2 - y1)
        ])

        scores.append(conf)

    indices = cv2.dnn.NMSBoxes(
        bboxes,
        scores,
        score_threshold=0.6,
        nms_threshold=0.5
    )

    output = []

    if len(indices) > 0:

        for i in indices.flatten():

            output.append(final_boxes[i])

    return output