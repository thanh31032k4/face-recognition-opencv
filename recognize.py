import cv2
import pickle
from utils import get_face_cascade

def recognize():
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read("trainer.yml")

    with open("labels.pickle", "rb") as f:
        labels = pickle.load(f)
        labels = {v: k for k, v in labels.items()}

    face_cascade = get_face_cascade()
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5)

        for (x, y, w, h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            id_, conf = recognizer.predict(roi_gray)

            confidence_percent = max(0, min(100, 100 - conf))

            if conf <= 80:
                label = labels.get(id_, "Unknown")
                if "_" in label:
                    person_id, person_name = label.split("_", 1)
                    text = f"{person_id} - {person_name} ({confidence_percent:.2f}%)"
                else:
                    text = f"{label} ({confidence_percent:.2f}%)"
                color = (0, 255, 0)
            else:
                text = f"Unknown ({confidence_percent:.2f}%)"
                color = (0, 0, 255)

            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            cv2.putText(frame, text, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

        # 🟢 Thêm chú thích "Nhấn 'q' để thoát"
        cv2.imshow("FACEAPP - Recognition (Nhan 'q' De Thoat)", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    recognize()
