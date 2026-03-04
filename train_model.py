import cv2
import os
import numpy as np
import pickle
from utils import get_face_cascade

def train():
    data_dir = "data"
    faces = []
    labels = []
    label_ids = {}
    current_id = 0

    face_cascade = get_face_cascade()

    for file in os.listdir(data_dir):
        if file.endswith(".jpg"):
            path = os.path.join(data_dir, file)

            parts = file.split("_")
            if len(parts) < 3:
                continue
            person_id, person_name = parts[0], parts[1]
            label = f"{person_id}_{person_name}"

            if label not in label_ids:
                label_ids[label] = current_id
                current_id += 1
            id_ = label_ids[label]

            img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue

            faces_rects = face_cascade.detectMultiScale(img, scaleFactor=1.2, minNeighbors=5)
            for (x, y, w, h) in faces_rects:
                roi = img[y:y+h, x:x+w]
                faces.append(roi)
                labels.append(id_)

    if len(faces) == 0:
        print("❌ Không tìm thấy khuôn mặt nào trong thư mục data/. Hãy chụp ảnh trước!")
        return

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels))

    recognizer.save("trainer.yml")
    with open("labels.pickle", "wb") as f:
        pickle.dump(label_ids, f)

    print("✅ Đã huấn luyện xong và lưu model cho nhiều người.")

if __name__ == "__main__":
    train()
