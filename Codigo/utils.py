# utils.py
from tkinter import messagebox
from PIL import Image, ImageTk

def load_image_with_pillow(path, size):
    """Carga y redimensiona imágenes con Pillow."""
    try:
        img = Image.open(path)
        img = img.resize(size, Image.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo cargar la imagen en {path}. Error: {e}")
        return None
