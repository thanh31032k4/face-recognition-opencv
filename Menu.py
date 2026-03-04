import tkinter as tk
from tkinter import ttk, messagebox
import collect_images
import train_model
import recognize
import shutil
import os

# --- Hộp thoại nhập ID + Họ tên ---
def get_person_info(title="Nhập thông tin"):
    dialog = tk.Toplevel(root)
    dialog.title(title)
    dialog.geometry("320x200")
    dialog.configure(bg="#f8f9fa")
    dialog.grab_set()

    ttk.Label(dialog, text="ID:", font=("Arial", 12)).pack(pady=5)
    entry_id = ttk.Entry(dialog, width=30)
    entry_id.pack(pady=5)

    ttk.Label(dialog, text="Họ tên:", font=("Arial", 12)).pack(pady=5)
    entry_name = ttk.Entry(dialog, width=30)
    entry_name.pack(pady=5)

    result = {"id": None, "name": None}

    def on_ok():
        result["id"] = entry_id.get().strip()
        result["name"] = entry_name.get().strip()
        dialog.destroy()

    ttk.Button(dialog, text="Xác nhận", command=on_ok).pack(pady=10)

    dialog.wait_window()
    return result["id"], result["name"]

# --- Chức năng chính ---
def collect_auto():
    person_id, person_name = get_person_info("Thu thập tự động")
    if not person_id or not person_name:
        return
    label = f"{person_id}_{person_name}"
    collect_images.collect_images_auto(label, 50)
    messagebox.showinfo("Hoàn tất", f"✅ Đã chụp 50 ảnh tự động cho {label}")

def train():
    train_model.train()
    messagebox.showinfo("Huấn luyện", "✅ Đã huấn luyện xong mô hình!")

def recognize_face():
    recognize.recognize()

def delete_one():
    person_id, person_name = get_person_info("Xóa dữ liệu 1 người")
    if not person_id or not person_name:
        return
    label = f"{person_id}_{person_name}"
    deleted = False
    if not os.path.exists("data"):
        os.makedirs("data")
    for file in os.listdir("data"):
        if file.startswith(label + "_"):
            os.remove(os.path.join("data", file))
            deleted = True
    if deleted:
        messagebox.showinfo("Xóa dữ liệu", f"✅ Đã xóa toàn bộ ảnh của {label}")
    else:
        messagebox.showwarning("Xóa dữ liệu", "❌ Không tìm thấy ảnh của người này!")

def delete_all():
    if not os.path.exists("data"):
        os.makedirs("data")
    if messagebox.askyesno("Xóa toàn bộ", "⚠️ Bạn có chắc muốn xóa toàn bộ dữ liệu?"):
        shutil.rmtree("data")
        os.makedirs("data")
        messagebox.showinfo("Xóa dữ liệu", "✅ Đã xóa toàn bộ ảnh khuôn mặt!")

# --- Giao diện chính ---
root = tk.Tk()
root.title("📸 FaceApp - Nhận diện khuôn mặt")
root.geometry("500x500")
root.configure(bg="#f0f2f5")

# Style
style = ttk.Style()
style.configure("TButton", font=("Arial", 12), padding=10)
style.configure("Danger.TButton", font=("Arial", 12), padding=10, foreground="red")
style.configure("TLabel", font=("Arial", 12))

# Tiêu đề
title = tk.Label(root, text="📸 FaceApp-Menu", font=("Arial", 22, "bold"), bg="#f0f2f5", fg="#007bff")
title.pack(pady=20)
# Khung chứa nút
frame = ttk.Frame(root, padding=20)
frame.pack(pady=10)

# Helper để tạo nút có viền đậm
def make_button(master, text, cmd, danger=False):
    return tk.Button(
        master,
        text=text,
        command=cmd,
        font=("Arial", 12),
        relief="raised",
        borderwidth=3,
        fg="red" if danger else "black",
        bg="#e9ecef",
        activebackground="#ced4da",
        width=30,
        padx=5,
        pady=5
    )

# Nút chức năng
make_button(frame, "🤖 Thu thập ảnh (Tự động - 50 ảnh)", collect_auto).pack(fill="x", pady=5)
make_button(frame, "🧠 Huấn luyện mô hình", train).pack(fill="x", pady=5)
make_button(frame, "👤 Nhận diện khuôn mặt", recognize_face).pack(fill="x", pady=5)
make_button(frame, "🗑️ Xóa dữ liệu 1 người", delete_one).pack(fill="x", pady=5)
make_button(frame, "⚠️ Xóa toàn bộ dữ liệu", delete_all, danger=True).pack(fill="x", pady=5)

# Nút thoát
make_button(root, "❌ Thoát", root.quit).pack(pady=15)

root.mainloop()
