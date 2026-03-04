import cv2
import os
import time

def collect_images_auto(label, num_photos=50, delay=0.2):
    """
    Tự động chụp ảnh từ webcam
    :param label: mã số_tên người (ví dụ: 001_Alice)
    :param num_photos: số ảnh muốn chụp
    :param delay: thời gian nghỉ giữa mỗi lần chụp (giây)
    """
    if not os.path.exists("data"):
        os.makedirs("data")

    cap = cv2.VideoCapture(0)
    count = 0
    print(f"📸 Đang chụp {num_photos} ảnh cho {label}...")

    while count < num_photos:
        ret, frame = cap.read()
        if not ret:
            break

        file_path = f"data/{label}_{count}.jpg"
        cv2.imwrite(file_path, frame)
        print(f"✅ Đã lưu: {file_path}")

        cv2.putText(frame, f"Ảnh {count+1}/{num_photos}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow("Chụp tự động - Nhấn 'q' để dừng", frame)

        count += 1
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        time.sleep(delay)

    cap.release()
    cv2.destroyAllWindows()
    print(f"🎉 Hoàn tất chụp {count} ảnh cho {label}")

if __name__ == "__main__":
    ten = input("👉 Nhập mã số_tên người: ")
    collect_images_auto(ten)
