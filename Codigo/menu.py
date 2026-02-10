import tkinter as tk
from tkinter import messagebox
from utils import load_image_with_pillow
from mesas import MesasApp
from Computo import ComputoApp
from menuOrden import menuOrdenApp
from Cuenta import CuentaAPP
from menuPlus import MenuPlusApp

class MenuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Menú")
        self.root.configure(bg="#d6f2f9")

        # Dimensiones de la pantalla
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}")
        self.root.resizable(True, True)

        self.setup_header()
        self.setup_icons(screen_width, screen_height)
        self._crear_boton_perfil()
        
    def setup_header(self):
        """Configura el encabezado del menú."""
        # Encabezado del menú
        separator_frame = tk.Frame(self.root, height=300, bg="#d6f2f9")  # Cambia el alto si es necesario
        separator_frame.pack(fill="x", side="top")

        label = tk.Label(separator_frame, text="Menú", font=("Helvetica", 18, "bold"), fg="black", bg="#d6f2f9")
        label.pack(pady=(100, 0))  # Ajusta el padding superior para mover el título hacia abajo


    def setup_icons(self, screen_width, screen_height):
        """Configura los íconos principales del menú."""
        # Cargar imágenes
        self.mesa_image = load_image_with_pillow("Image/mesa_icono.PNG", (100, 70))
        self.Orden_image = load_image_with_pillow("Image/Ordenes.png", (110, 100))
        self.CP_image = load_image_with_pillow("Image/desktop.png", (100, 100))
        self.Cuenta_image = load_image_with_pillow("Image/Cuenta.png", (100, 100))
        self.three_dots_image = load_image_with_pillow("Image/3puntos.jpg", (40, 40))
        self.perfil_image = load_image_with_pillow("Image/Perfil.PNG", (60, 60))
        
        
        self._crear_boton_perfil()

        # Crear contenedor para los íconos
        icons_frame = tk.Frame(self.root, bg="#d6f2f9")
        icons_frame.pack(expand=True)

        # Crear botones e íconos
        self.create_icon(icons_frame, self.mesa_image, "Mesas", self.gestionar_mesas, 0, 0)
        self.create_icon(icons_frame, self.Orden_image, "Órdenes", self.gestionar_ordenes, 0, 1)
        self.create_icon(icons_frame, self.CP_image, "Cómputo", self.gestionar_computo, 2, 0)
        self.create_icon(icons_frame, self.Cuenta_image, "Cuenta", self.gestionar_cuenta, 2, 1)

        # Botón adicional "Más"
        more_button = tk.Button(self.root, image=self.three_dots_image, bg="#d6f2f9", borderwidth=0, command=self.mostrar_mas)
        more_button.place(x=screen_width - 130, y=screen_height - 130, anchor="center")
        more_label = tk.Label(self.root, text="Más", font=("Helvetica", 12, "bold"), fg="black", bg="#d6f2f9")
        more_label.place(x=screen_width - 130, y=screen_height - 100, anchor="center")

    def create_icon(self, frame, image, text, command, row, col):
        """Crea un ícono con una etiqueta."""
        icon = tk.Button(frame, image=image, width=120, height=120, command=command, bg="#d6f2f9", borderwidth=0)
        icon.grid(row=row, column=col, padx=90, pady=10)

        label = tk.Label(frame, text=text, font=("Helvetica", 12, "bold"), fg="black", bg="#d6f2f9")
        label.grid(row=row + 1, column=col, padx=50, pady=(5, 20))

    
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
    
    
    def gestionar_mesas(self):
        self.transition_to_app(MesasApp)

    def gestionar_ordenes(self):
        self.transition_to_app(menuOrdenApp)

    def gestionar_computo(self):
        self.transition_to_app(ComputoApp)

    def gestionar_cuenta(self):
        self.transition_to_app(CuentaAPP)

    def mostrar_mas(self):
        self.transition_to_app(MenuPlusApp)


    def transition_to_app(self, app_class):
        self.root.destroy()
        new_root = tk.Tk()
        app = app_class(new_root)
        new_root.mainloop()


# Crear la ventana de la aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = MenuApp(root)
    root.mainloop()
