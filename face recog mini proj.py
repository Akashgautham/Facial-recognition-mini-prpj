import cv2
import platform


def beep():
    system = platform.system()
    if system == "Windows":
        import winsound
        winsound.Beep(600, 500)  
def live_face_eye_detector_with_beep():
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Cannot access camera.")
        return

    print("Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
        face_found = False
        for (x, y, w, h) in faces:
            face_found = True
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = frame[y:y+h, x:x+w]
            eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=10)
            if len(eyes) >= 2:
                accuracy = 95
            elif len(eyes) == 1:
                accuracy = 75
            else:
                accuracy = 50
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (255, 0, 0), 2)
            cv2.putText(frame, f"Accuracy: {accuracy}%", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        #print("true")
        if not face_found:
            #print("false")
            beep()
        cv2.imshow("tracker", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()
live_face_eye_detector_with_beep()
