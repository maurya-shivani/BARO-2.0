import cv2
import os
import json

# ================= PATH SETUP =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
samples_path = os.path.join(BASE_DIR,  "samples")
cascade_path = os.path.join(BASE_DIR, "haarcascade_frontalface_default.xml")
labels_path = os.path.join(BASE_DIR,"labels.json")

os.makedirs(samples_path, exist_ok=True)

# ================= LOAD CASCADE =================
detector = cv2.CascadeClassifier(cascade_path)

# ================= LOAD EXISTING LABELS =================
if os.path.exists(labels_path):
    with open(labels_path, "r") as f:
        labels = json.load(f)
else:
    labels = {}

# ================= USER INPUT =================
while True:
    face_id = input("Enter Numeric User ID: ")
    if face_id.isdigit():
        face_id = int(face_id)
        break
    print("❌ Please enter numbers only!")

user_name = input("Enter User Name: ").strip()

# save/update label
labels[str(face_id)] = user_name
with open(labels_path, "w") as f:
    json.dump(labels, f, indent=4)

print("✅ User saved:", user_name)

# ================= CAMERA =================
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(3, 640)
cam.set(4, 480)

print("📸 Taking samples, look at camera...")
count = 0

while True:
    ret, img = cam.read()
    if not ret:
        print("❌ Camera error")
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = detector.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=6,
        minSize=(30, 30)
    )

    for (x, y, w, h) in faces:
        count += 1

        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

        file_name = f"face.{face_id}.{count}.jpg"
        cv2.imwrite(os.path.join(samples_path, file_name),
                    img[y:y+h, x:x+w])

    cv2.imshow("Sample Capture", img)

    if cv2.waitKey(100) & 0xff == 27:
        break
    elif count >= 20:
        break

print("✅ Samples collected.")
cam.release()
cv2.destroyAllWindows()