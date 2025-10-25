import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.utils import img_to_array
from PIL import Image, ImageOps, ImageTk

# ----------------------------
# CONFIGURACIÓN DEL MODELO
# ----------------------------
MODEL_PATH = r"C:\Users\ESTUDIANTE\Downloads\converted_keras(1)\keras_model.h5"
LABELS_PATH = r"C:\Users\ESTUDIANTE\Downloads\converted_keras(1)\labels.txt"
IMG_SIZE = (224, 224)

# Cargar modelo
model = load_model(MODEL_PATH, compile=False)

# Cargar etiquetas
class_names = []
with open(LABELS_PATH, "r", encoding="utf-8") as f:
    for line in f.readlines():
        # Separar número y nombre, mantener solo el nombre
        class_names.append(line.strip().split(" ", 1)[1])

print("📄 Etiquetas cargadas:", class_names)

# ----------------------------
# FUNCIONES PRINCIPALES
# ----------------------------
def predict_image(img):
    """Predice la clase y confianza de una imagen (OpenCV frame)"""
    img_pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    img_pil = ImageOps.fit(img_pil, IMG_SIZE, Image.Resampling.LANCZOS)
    img_array = img_to_array(img_pil)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = (img_array.astype(np.float32) / 127.5) - 1
    prediction = model.predict(img_array)
    index = np.argmax(prediction)
    label = class_names[index]
    confidence = prediction[0][index]
    return label, confidence

def resize_image_keep_aspect(img, target_width=640, target_height=480):
    height, width = img.shape[:2]
    scale = min(target_width / width, target_height / height)
    new_width = int(width * scale)
    new_height = int(height * scale)
    resized = cv2.resize(img, (new_width, new_height), interpolation=cv2.INTER_AREA)
    return resized

def display_image_on_canvas(img_array):
    img_pil = Image.fromarray(img_array)
    img_tk = ImageTk.PhotoImage(img_pil)
    canvas.delete("all")
    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()
    x = (canvas_width - img_pil.width) // 2
    y = (canvas_height - img_pil.height) // 2
    canvas.create_image(x, y, anchor=tk.NW, image=img_tk)
    canvas.image = img_tk

# ----------------------------
# FUNCIONES DE TKINTER
# ----------------------------
def upload_image():
    file_path = filedialog.askopenfilename(
        title="Selecciona una imagen",
        filetypes=[("Archivos de imagen", "*.jpg *.jpeg *.png *.bmp")]
    )
    if not file_path:
        return

    img = cv2.imread(file_path)
    if img is None:
        messagebox.showerror("Error", "No se pudo cargar la imagen")
        return

    label, confidence = predict_image(img)
    text = f"{label} ({confidence*100:.2f}%)"
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_resized = resize_image_keep_aspect(img_rgb, 640, 480)
    display_image_on_canvas(img_resized)
    lbl_result.config(text=text, fg="green" if confidence > 0.7 else "red")

def start_camera():
    global cap, camera_active
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        messagebox.showerror("Error", "No se pudo abrir la cámara.")
        return
    camera_active = True
    btn_camera.config(state="disabled")
    btn_stop.config(state="normal")
    update_camera_frame()

def update_camera_frame():
    global camera_active
    if not camera_active:
        return

    ret, frame = cap.read()
    if not ret:
        camera_active = False
        return

    label, confidence = predict_image(frame)
    text = f"{label} ({confidence*100:.2f}%)"
    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img_resized = resize_image_keep_aspect(img_rgb, 640, 480)
    color = (0, 255, 0) if confidence > 0.7 else (255, 0, 0)
    cv2.putText(img_resized, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2, cv2.LINE_AA)
    display_image_on_canvas(img_resized)
    lbl_result.config(text=text, fg="green" if confidence > 0.7 else "red")

    if camera_active:
        root.after(30, update_camera_frame)

def stop_camera():
    global cap, camera_active
    camera_active = False
    try:
        cap.release()
        canvas.delete("all")
        canvas.create_text(320, 240, text="Cámara detenida", font=("Arial", 16), fill="gray")
        lbl_result.config(text="", fg="black")
        btn_camera.config(state="normal")
        btn_stop.config(state="disabled")
    except:
        pass

# ----------------------------
# INTERFAZ TKINTER
# ----------------------------
root = tk.Tk()
root.title("Detector de Aves con Teachable Machine")
root.geometry("700x750")
root.configure(bg="#f0f0f0")
root.resizable(False, False)

camera_active = False

title = tk.Label(root, text="🧠 Detector de Aves", font=("Arial", 16, "bold"), bg="#f0f0f0")
title.pack(pady=15)

canvas_frame = tk.Frame(root, bg="#cccccc", bd=2, relief="sunken")
canvas_frame.pack(pady=10, padx=20)

canvas = tk.Canvas(canvas_frame, width=640, height=480, bg="#dddddd", highlightthickness=0)
canvas.pack()
canvas.create_text(320, 240, text="Sube una imagen o inicia la cámara", font=("Arial", 14), fill="gray")

lbl_result = tk.Label(root, text="", font=("Arial", 16, "bold"), bg="#f0f0f0")
lbl_result.pack(pady=15)

btn_frame = tk.Frame(root, bg="#f0f0f0")
btn_frame.pack(pady=10)

btn_camera = tk.Button(btn_frame, text="📷 Usar Cámara", command=start_camera,
                       width=15, height=2, bg="#4CAF50", fg="white",
                       font=("Arial", 11, "bold"), cursor="hand2")
btn_camera.grid(row=0, column=0, padx=10)

btn_stop = tk.Button(btn_frame, text="🛑 Detener Cámara", command=stop_camera,
                     width=15, height=2, bg="#f44336", fg="white",
                     font=("Arial", 11, "bold"), cursor="hand2", state="disabled")
btn_stop.grid(row=0, column=1, padx=10)

btn_upload = tk.Button(root, text="🖼️ Subir Imagen", command=upload_image,
                       width=20, height=2, bg="#2196F3", fg="white",
                       font=("Arial", 11, "bold"), cursor="hand2")
btn_upload.pack(pady=10)

btn_exit = tk.Button(root, text="Salir", command=root.destroy,
                     width=12, height=2, bg="#555555", fg="white",
                     font=("Arial", 11, "bold"), cursor="hand2")
btn_exit.pack(pady=10)

root.mainloop()