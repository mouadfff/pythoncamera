

import cv2
import threading
import winsound  # مدمجة في ويندوز

def play_alarm():
    winsound.PlaySound("alarm.wav", winsound.SND_FILENAME)

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(0)
alarm_playing = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)

    if len(faces) > 0:
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)
        if not alarm_playing:
            alarm_playing = True
            threading.Thread(target=play_alarm, daemon=True).start()
    else:
        alarm_playing = False

    cv2.imshow("Face Alarm", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
