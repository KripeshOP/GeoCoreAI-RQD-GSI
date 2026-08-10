import cv2
import numpy as np

img = cv2.imread("images/test.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

blur = cv2.GaussianBlur(gray, (5,5), 0)

edges = cv2.Canny(blur, 50, 150)

lines = cv2.HoughLinesP(
    edges,
    1,
    np.pi/180,
    threshold=120,
    minLineLength=250,
    maxLineGap=20
)

output = img.copy()

if lines is not None:

    print("Number of lines:", len(lines))

    for line in lines:

        line = line.flatten()

        if len(line) != 4:
            continue

        x1, y1, x2, y2 = line

        angle = abs(np.degrees(np.arctan2(y2-y1, x2-x1)))

        if angle > 80:

            cv2.line(
                output,
                (x1, y1),
                (x2, y2),
                (0, 0, 255),
                2
            )

cv2.imshow("Tray Lines", output)
cv2.waitKey(0)
cv2.destroyAllWindows()