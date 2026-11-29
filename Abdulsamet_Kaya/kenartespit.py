import cv2

img = cv2.imread('test.jpg')
img = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)
print('Boyut (yukseklik, genislik, kanal):', img.shape)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blur, 100, 200)

cv2.imwrite('sonuc.jpg', edges)
cv2.imshow('Kenarlar', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()