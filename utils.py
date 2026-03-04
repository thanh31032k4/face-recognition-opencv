import os, sys
import cv2

def resource_path(relative_path):
    """Trả về đường dẫn tuyệt đối, hoạt động cả khi chạy .py lẫn .exe"""
    try:
        base_path = sys._MEIPASS  # Khi chạy bằng PyInstaller
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def get_face_cascade():
    cascade_path = resource_path("haarcascade_frontalface_default.xml")
    if not os.path.exists(cascade_path):
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    return cv2.CascadeClassifier(cascade_path)