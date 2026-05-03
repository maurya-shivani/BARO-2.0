import cv2
import time
from ultralytics import YOLO
from backend.command import speak


def object_detection():
    # ================= LOAD MODEL =================
    model = YOLO('backend/models/yolo/yolo26n.pt')

    # ================= CAMERA =================
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("❌ Camera not accessible")
        return

    print("🎯 Object detection started... Press 'q' to exit")

    last_detected_objects = {}
    last_speak_time = 0   # ⏱️ track last speak time
    cooldown = 10         # seconds

    while True:
        ret, frame = camera.read()
        if not ret:
            break

        # ================= YOLO DETECTION =================
        results = model(frame, verbose=False)
        plot_frame = results[0].plot()

        # ================= COUNT OBJECTS =================
        object_counts = {}

        for r in results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                name = model.names[cls_id]

                if name == "cell phone":
                    name = "mobile phone"

                object_counts[name] = object_counts.get(name, 0) + 1

        current_time = time.time()

        # ================= SPEAK WITH 15s DELAY =================
        if object_counts and (current_time - last_speak_time >= cooldown):

            items = []

            for obj, count in object_counts.items():
                if count == 1:
                    items.append(f"1 {obj}")
                else:
                    items.append(f"{count} {obj}s")

            if len(items) > 1:
                sentence = "I detected " + ", ".join(items[:-1]) + " and " + items[-1]
            else:
                sentence = "I detected " + items[0]

            speak(sentence)

            # update both
            last_detected_objects = object_counts.copy()
            last_speak_time = current_time   # ⏱️ reset timer

        # ================= DISPLAY =================
        cv2.imshow("Object Detection", plot_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()