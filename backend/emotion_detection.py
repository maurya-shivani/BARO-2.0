import cv2
import numpy as np
import time
from backend.command import speak

# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# -------------------------------
# Emotion Cache (GLOBAL)
# -------------------------------
_last_emotion = "neutral"
_last_check_time = 0
CHECK_INTERVAL = 180   # seconds (3 minutes)

# -------------------------------
# Emotion Detection Function
# -------------------------------
def emotion_detection(force=False):
    global _last_emotion, _last_check_time

    current_time = time.time()

    # Reuse recent emotion
    if not force and (current_time - _last_check_time) < CHECK_INTERVAL:
        return _last_emotion

    cam = cv2.VideoCapture(0)

    if not cam.isOpened():
        return _last_emotion

    cam.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
    cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

    ret, frame = cam.read()
    cam.release()
    cv2.destroyAllWindows()

    if not ret:
        return _last_emotion

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5,
        minSize=(30, 30)
    )

    if len(faces) == 0:
        return _last_emotion

    x, y, w, h = faces[0]
    roi_gray = gray[y:y+h, x:x+w]

    if roi_gray.size == 0:
        return _last_emotion

    brightness = np.mean(roi_gray)
    contrast = np.std(roi_gray)

    # Simple heuristic rules (not real emotion detection)
    if contrast > 55:
        emotion = "You are looking so, happy"
    elif brightness < 95:
        emotion = "you are looking very sad. what's happening with you"
    else:
        emotion = "you look very clam"

    _last_emotion = emotion
    _last_check_time = current_time

    return emotion