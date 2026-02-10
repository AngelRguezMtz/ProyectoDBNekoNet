import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from utils import load_image_with_pillow

class AñadeOrdenApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Añadir Orden")
        self.root.configure(bg="#d6f2f9")
        
        # Guardar dimensiones de pantalla
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.screen_width}x{self.screen_height}")
        self.root.resizable(True, True)
        
        # Cargar imágenes
        self.home_image = load_image_with_pillow("Image/house_icon.png", (80, 80))
        self.perfil_image = load_image_with_pillow("Image/Perfil.PNG", (60, 60))
        
        # Inicializar componentes
        self._crear_separador()
        self._crear_boton_perfil()
        self._crear_boton_home()
        
    def _crear_separador(self):
        separator_frame = tk.Frame(self.root, height=200, bg="#d6f2f9")
        separator_frame.pack(fill="x", side="top")
        label = tk.Label(
            separator_frame,
            text="Añadir Orden",
            font=("Helvetica", 18, "bold"),
            fg="black",
            bg="#d6f2f9"
        )
        label.pack(pady=40) 
        
    
    
    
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
            
    def go_home(self):
        self.root.destroy()
        from menu import MenuApp
        home_root = tk.Tk()
        MenuApp(home_root)
        home_root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = AñadeOrdenApp(root)
    root.mainloop()