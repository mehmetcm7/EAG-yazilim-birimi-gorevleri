import cv2

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        print("Kameradan görüntü alinamadi!")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    edges = cv2.Canny(gray, 100, 200)

    cv2.imshow("Kenarlar", edges)

    tus = cv2.waitKey(1) & 0xFF

    if tus == ord('s'):
        cv2.imwrite("orijinal.jpg", frame)
        cv2.imwrite("kenarlar.jpg", edges)
        print("Goruntuler kaydedildi!")

    
    if tus == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()