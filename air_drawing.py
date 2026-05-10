import cv2
import numpy as np
print("Program started")

cap = cv2.VideoCapture(0)

canvas = None
prev_x, prev_y = 0, 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    if canvas is None:
        canvas = np.zeros_like(frame)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # BLUE color range (you can change later)
    lower_blue = np.array([0, 0, 90])
    upper_blue = np.array([179, 120, 170])



    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        cnt = max(contours, key=cv2.contourArea)

        if cv2.contourArea(cnt) > 150:
            x, y, w, h = cv2.boundingRect(cnt)
            cx, cy = x + w // 2, y + h // 2

            if prev_x == 0 and prev_y == 0:
                prev_x, prev_y = cx, cy

            cv2.line(canvas, (prev_x, prev_y), (cx, cy), (255, 0, 0), 5)

            prev_x, prev_y = cx, cy
            cv2.circle(frame, (cx, cy), 10, (0, 255, 0), -1)

    else:
        prev_x, prev_y = 0, 0

    combined = cv2.add(frame, canvas)

    cv2.imshow("Mask", mask)

    cv2.imshow("Air Drawing", combined)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
