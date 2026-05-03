import cv2
from deepface import DeepFace
import random
import time


def emotion_detection():
    from backend.command import speak

    cap = cv2.VideoCapture(0)

    # Load face cascade
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    last_emotion = None
    last_speak_time = 0
    emotion_start_time = 0

    min_hold_time = 1.5   # emotion must stay for 1.5 sec
    cooldown = 6          # delay between speaking same emotion

    while True:
        success, img = cap.read()
        if not success:
            break

        imgOutput = img.copy()
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)

        for (x, y, w, h) in faces:
            cv2.rectangle(imgOutput, (x, y), (x + w, y + h), (0, 255, 0), 2)

            try:
                face_roi = img[y:y + h, x:x + w]

                # Emotion detection
                result = DeepFace.analyze(
                    face_roi,
                    actions=['emotion'],
                    enforce_detection=False
                )

                dominant_emotion = result[0]['dominant_emotion']

                print(f"Emotion: {dominant_emotion}")

                # 👉 ONLY SHOW EMOTION WORD (Clean UI)
                label = dominant_emotion.upper()

                # Background box
                cv2.rectangle(imgOutput, (x, y - 40), (x + w, y), (0, 255, 0), cv2.FILLED)

                # Text
                cv2.putText(imgOutput, label, (x + 10, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)

                # ---------------- SMART SPEAKING ----------------
                current_time = time.time()

                # Detect emotion change
                if dominant_emotion != last_emotion:
                    emotion_start_time = current_time
                    last_emotion = dominant_emotion

                hold_duration = current_time - emotion_start_time

                if hold_duration >= min_hold_time:
                    if dominant_emotion != getattr(emotion_detection, 'last_spoken_emotion', None) or (current_time - last_speak_time) > cooldown:

                        responses = {
                            "happy": [
                                "You look happy! That's wonderful!",
                                "I can see your smile!",
                            ],
                            "sad": [
                                "You look sad, don't worry. I'm here if you need anything."
                            ],
                            "angry": [
                                "You look upset.",
                                "Take a deep breath."
                            ],
                            "surprise": [
                                "You look surprised!",
                                "What happened?"
                            ],
                            "fear": [
                                "You look worried.",
                                "Don't worry, you're safe."
                            ],
                            "disgust": [
                                "You don't look pleased.",
                                "That didn't feel good, right?"
                            ],
                            "neutral": [
                                "You look calm. what can i help you."
                            ]
                        }

                        response = random.choice(
                            responses.get(dominant_emotion, [f"You appear {dominant_emotion}"])
                        )

                        speak(response)

                        emotion_detection.last_spoken_emotion = dominant_emotion
                        last_speak_time = current_time

            except Exception as e:
                print(f"Error: {e}")
                continue

        cv2.imshow("Emotion Detection", imgOutput)

        # Press 'q' to exit
        if cv2.waitKey(1) == ord('q'):
            print("👋 Exiting...")
            break

    cap.release()
    cv2.destroyAllWindows()