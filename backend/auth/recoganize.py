import time
import cv2
import os
import json
from backend.command import speak


def AuthenticateFace():
    flag = 0
    already_spoken_unknown = False
    already_spoken_success = False

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    trainer_path = os.path.join(BASE_DIR, "trainer", "trainer.yml")
    cascade_path = os.path.join(BASE_DIR, "haarcascade_frontalface_default.xml")
    labels_path = os.path.join(BASE_DIR, "labels.json")

    # ================= LOAD LABELS =================
    if os.path.exists(labels_path):
        with open(labels_path, "r") as f:
            names = json.load(f)
    else:
        names = {}

    # ================= LOAD MODEL =================
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(trainer_path)

    faceCascade = cv2.CascadeClassifier(cascade_path)

    speak("Please look into the camera.")
    time.sleep(1)

    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    cam.set(3, 640)
    cam.set(4, 480)

    minW = 0.1 * cam.get(3)
    minH = 0.1 * cam.get(4)

    start_time = time.time()
    timeout = 15  # seconds

    while True:
        if time.time() - start_time > timeout:
            speak("Authentication timeout.")
            break

        ret, img = cam.read()
        if not ret:
            break

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)

        faces = faceCascade.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(int(minW), int(minH)),
        )

        # ================= FACE COUNT DISPLAY =================
        face_count = len(faces)

        cv2.putText(
            img,
            f"Faces Detected: {face_count}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (255, 255, 0),
            2,
        )

        # ================= PROCESS EACH FACE =================
        for (x, y, w, h) in faces:
            face_roi = gray[y:y+h, x:x+w]
            face_roi = cv2.resize(face_roi, (200, 200))

            id, conf = recognizer.predict(face_roi)

            if conf < 55:
                user_name = names.get(str(id), "User")
                flag = 1

                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(
                    img,
                    f"{user_name} ({round(conf,1)})",
                    (x, y-5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2,
                )

                if not already_spoken_success:
                    speak(f"Access granted. Welcome {user_name}.")
                    already_spoken_success = True

            else:
                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 2)
                cv2.putText(
                    img,
                    f"Unknown ({round(conf,1)})",
                    (x, y-5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2,
                )

                if not already_spoken_unknown:
                    speak("Access denied. Unknown person detected.")
                    already_spoken_unknown = True

        cv2.imshow("Face Authentication", img)

        # ✅ exit if any known face found
        if flag == 1:
            cv2.waitKey(1000)
            break

        if cv2.waitKey(10) & 0xFF == 27:
            break

    cam.release()
    cv2.destroyAllWindows()
    return flag