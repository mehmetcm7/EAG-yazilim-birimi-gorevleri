import cv2

cap = cv2.VideoCapture(0) 
while True:
    ret, frame = cap.read()
    if not ret:
        print("Kameradan görüntü alınamadı!")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)

    cv2.imshow('Canli Kamera', frame)
    cv2.imshow('Canli Kenarlar', edges)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        cv2.imwrite('canli_kenar_sonuc.jpg', edges)
        break

cap.release()
cv2.destroyAllWindows()