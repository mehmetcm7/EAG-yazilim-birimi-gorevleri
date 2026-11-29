import cv2
import numpy as np

cap = cv2.VideoCapture(0)

lower_blue = np.array([100, 120, 70])
upper_blue = np.array([140, 255, 255])

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    cv2.imshow('Orijinal Goruntu', frame)
    cv2.imshow('Mavi Renk Maskesi', mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        cv2.imwrite('orijinal_kare.jpg', frame)
        cv2.imwrite('renk_maskesi_sonuc.jpg', mask)
        break

cap.release()
cv2.destroyAllWindows()