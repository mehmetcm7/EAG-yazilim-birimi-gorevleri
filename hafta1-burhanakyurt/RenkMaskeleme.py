import cv2
import numpy as np

img = cv2.imread("MaviMaske.jpg")

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

lower_blue = np.array([100,100,100])
upper_blue = np.array([130,255,255])

mask = cv2.inRange(hsv, lower_blue, upper_blue)

cv2.imwrite("mavi_maske.jpg", mask)

cv2.imshow("Orijinal", img)
cv2.imshow("Maske", mask)

cv2.waitKey(0)
cv2.destroyAllWindows()