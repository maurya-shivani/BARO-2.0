import cv2
from cvzone.HandTrackingModule import HandDetector
from cvzone.ClassificationModule import Classifier
import numpy as np
import math
import time
import random


def sign_language():
    from backend.command import speak

    cap = cv2.VideoCapture(0)
    detector = HandDetector(maxHands=2)

    # Track last spoken sign and timing
    last_sign = None
    last_speak_time = 0
    sign_start_time = 0
    min_hold_time = 1.0  # Must hold sign for 1 second before speaking
    cooldown = 4  # Seconds between speaking same sign

    classifier = Classifier("E:\\Sign Language\\Model\\keras_model.h5", "E:\\Sign Language\\Model\\labels.txt")

    offset = 20
    imgSize = 300

    labels = ["Hello", "Help", "I Love You", "No", "Okey", "Thank You"]

    while True:
        success, img = cap.read()
        if not success:
            break

        imgOutput = img.copy()
        hands, img = detector.findHands(img)

        if hands:
            hand = hands[0]
            x, y, w, h = hand['bbox']

            # Safe crop (prevents crash)
            y1 = max(0, y - offset)
            y2 = min(img.shape[0], y + h + offset)
            x1 = max(0, x - offset)
            x2 = min(img.shape[1], x + w + offset)

            imgCrop = img[y1:y2, x1:x2]

            # White background
            imgWhite = np.ones((imgSize, imgSize, 3), np.uint8) * 255

            aspectRatio = h / w

            if aspectRatio > 1:
                k = imgSize / h
                wCal = math.ceil(k * w)
                imgResize = cv2.resize(imgCrop, (wCal, imgSize))
                wGap = math.ceil((imgSize - wCal) / 2)
                imgWhite[:, wGap:wCal + wGap] = imgResize
            else:
                k = imgSize / w
                hCal = math.ceil(k * h)
                imgResize = cv2.resize(imgCrop, (imgSize, hCal))
                hGap = math.ceil((imgSize - hCal) // 2)
                imgWhite[hGap:hCal + hGap, :] = imgResize

            # Prediction
            prediction, index = classifier.getPrediction(imgWhite, draw=False)
            print(prediction, index)

            # Smart speaking - only when sign changes and held steady
            detected_label = labels[index]
            current_time = time.time()

            # If this is a new sign, start timing
            if detected_label != last_sign:
                sign_start_time = current_time
                last_sign = detected_label

            # Speak only if: held for min time AND (different sign OR cooldown passed)
            hold_duration = current_time - sign_start_time

            if hold_duration >= min_hold_time:
                if detected_label != getattr(sign_language, 'last_spoken_label', None) or (current_time - last_speak_time) > cooldown:
                    # Natural responses based on sign
                    responses = {
                        "Hello": ["Hello! Nice to see you.", "Hi, How are you?"],
                        "Help": ["I'm here to help you.", "What do you need help with?"],
                        "I Love You": ["Aww, I love you too!", "That's so sweet!"],
                        "No": ["No, I said no , no problem.", "Never"],
                        "Okey": ["Great!", "Alright!", "Okay!"],
                        "Thank You": ["You're welcome!", "Thank You"]
                    }
                    response = random.choice(responses.get(detected_label, [f"I see {detected_label}"]))
                    speak(response)
                    sign_language.last_spoken_label = detected_label
                    last_speak_time = current_time

            # UI Box
            cv2.rectangle(imgOutput, (x - offset, y - offset - 70),
                          (x - offset + 400, y - offset - 10),
                          (0, 255, 0), cv2.FILLED)

            cv2.putText(imgOutput, labels[index], (x, y - 30),
                        cv2.FONT_HERSHEY_COMPLEX, 2, (0, 0, 0), 2)

            cv2.rectangle(imgOutput, (x - offset, y - offset),
                          (x + w + offset, y + h + offset),
                          (0, 255, 0), 4)

            cv2.imshow("ImageCrop", imgCrop)
            cv2.imshow("ImageWhite", imgWhite)

        cv2.imshow("Image", imgOutput)

        # Press 'q' to quit
        key = cv2.waitKey(1)
        if key == ord('q'):
            print(" Exiting...")
            break

    # Cleanup
    cap.release()
    cv2.destroyAllWindows()

