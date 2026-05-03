import cv2
import numpy as np
import os

# ================= PATH SETUP =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
samples_path = os.path.join(BASE_DIR, "samples")
trainer_path = os.path.join(BASE_DIR, "trainer", "trainer.yml")
cascade_path = os.path.join(BASE_DIR, "haarcascade_frontalface_default.xml")

os.makedirs(os.path.dirname(trainer_path), exist_ok=True)

# ================= INIT =================
recognizer = cv2.face.LBPHFaceRecognizer_create()
detector = cv2.CascadeClassifier(cascade_path)


# ================= LOAD IMAGES =================
def Images_And_Labels(path):
    imagePaths = [os.path.join(path, f) for f in os.listdir(path)]

    faceSamples = []
    ids = []

    for imagePath in imagePaths:
        if not imagePath.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        try:
            # ✅ read color image
            img = cv2.imread(imagePath)

            if img is None:
                continue

            # ✅ convert to grayscale for LBPH
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            # ✅ resize for better accuracy
            gray = cv2.resize(gray, (200, 200))

            # ✅ extract ID from filename: face.<id>.<count>.jpg
            id = int(os.path.split(imagePath)[-1].split(".")[1])

            faceSamples.append(gray)
            ids.append(id)

        except Exception as e:
            print(f"⚠️ Skipping {imagePath}: {e}")

    return faceSamples, ids


# ================= TRAIN =================
print("🔄 Training faces...")

faces, ids = Images_And_Labels(samples_path)

if len(faces) == 0:
    print("❌ No training data found!")
    exit()

recognizer.train(faces, np.array(ids))
recognizer.write(trainer_path)

print("✅ Model trained successfully.")