import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from utils import load_image_with_pillow
from Ordenes import ordenesApp

#################################
# Instrucciones para crear la conexión a la base de datos
import os
from supabase import create_client
from dotenv import load_dotenv
load_dotenv()

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")

supabase = create_client(url, key)
##################################

class menuOrdenApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ordenes")
        self.root.configure(bg="#d6f2f9")

        # Guardar dimensiones de pantalla
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.screen_width}x{self.screen_height}")
        self.root.resizable(True, True)
        self.create_separator()
    
        # Cargar imágenes
        self.home_image = load_image_with_pillow("Image/house_icon.png", (80, 80))
        self.añadir_image = load_image_with_pillow("Image/añadir.png", (90, 90))
        self.listaOrdenes_image = load_image_with_pillow("Image/lista.png", (100, 100))
        self.perfil_image = load_image_with_pillow("Image/Perfil.PNG", (60, 60))
        
        self.create_icons()
        self._crear_boton_perfil()
        self._crear_boton_home()
        
    def _crear_boton_home(self):
        self.home_button = tk.Button(
            self.root,
            image=self.home_image,
            bg="#d6f2f9",
            borderwidth=0,
            command=self.go_home
        )
        self.home_button.place(
            relx=0.02,  # Posición relativa a la izquierda (0% del ancho)
            rely=0.01,  # Posición relativa al borde superior
            anchor="nw"  # Alineación: esquina superior izquierda
        )
        
    def create_separator(self):
        separator_frame = tk.Frame(self.root, height=200, bg="#d6f2f9")
        separator_frame.pack(fill="x", side="top")
        label = tk.Label(separator_frame, text="Menu Ordenes", font=("Helvetica", 18, "bold"), fg="black", bg="#d6f2f9")
        label.pack(pady=40)
        
    def create_icons(self):
        icons_frame = tk.Frame(self.root, bg="#d6f2f9")
        icons_frame.pack(expand=True)

        # Empleados
        self.create_button_with_label(
            icons_frame, 
            self.añadir_image, 
            "Añadir pedido", 
            self.añadirPedido, 
            0, 
            0
        )

        # Gatos
        self.create_button_with_label(
            icons_frame, 
            self.listaOrdenes_image, 
            "Ordenes Activas", 
            self.gestionarOrdenes, 
            0, 
            1
        )
    
    def create_button_with_label(self, frame, image, text, command, row, column):
        """
        Crea un botón con un icono y una etiqueta.
        """
        button = tk.Button(
            frame, image=image, width=120, height=120,
            command=command, bg="#d6f2f9", borderwidth=0
        )
        button.grid(row=row, column=column, padx=50, pady=10)

        label = tk.Label(
            frame, text=text, font=("Helvetica", 12, "bold"), 
            fg="black", bg="#d6f2f9"
        )
        label.grid(row=row + 1, column=column, padx=50, pady=(5, 20))
        
    def _crear_boton_perfil(self):
        self.perfil_button = tk.Button(
            self.root, image=self.perfil_image, bg="#d6f2f9", borderwidth=0, command=self.ver_perfil
        )
        self.perfil_button.place(
            relx=0.98,  # Posición relativa a la derecha (100% del ancho)
            rely=0.02,  # Posición relativa al borde superior
            anchor="ne"  # Alineación: esquina superior derecha
        )

        self.perfil_menu = tk.Menu(self.root, tearoff=0, bg="white")
        self.perfil_menu.add_command(label="Gestionar Perfil", command=self.gestionar_perfil)
        self.perfil_menu.add_separator()
        self.perfil_menu.add_command(label="Cerrar Sesión", command=self.cerrar_sesion)
        
    def ver_perfil(self):
        try:
            x = self.perfil_button.winfo_rootx() - 50
            y = self.perfil_button.winfo_rooty() + self.perfil_button.winfo_height()
            self.perfil_menu.tk_popup(x, y)
        finally:
            self.perfil_menu.grab_release()

    def gestionar_perfil(self):
        messagebox.showinfo("Perfil", "Gestionar perfil - Función en desarrollo")

    def cerrar_sesion(self):
        if messagebox.askyesno("Cerrar Sesión", "¿Está seguro que desea cerrar sesión?"):
            self.root.destroy()
    
    def añadirPedido(self):
        messagebox.showinfo("Pedidos", "Añadir Pedido - Función en desarrollo")
    
    def gestionarOrdenes(self):
        self.transition_to_app(ordenesApp)
    
    def go_home(self):
        self.root.destroy()
        from menu import MenuApp
        home_root = tk.Tk()
        MenuApp(home_root)
        home_root.mainloop()
        
    def transition_to_app(self, app_class):
        self.root.destroy()
        new_root = tk.Tk()
        app = app_class(new_root)
        new_root.mainloop()
    
# Crear la ventana de la aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = menuOrdenApp(root)
    root.mainloop()
