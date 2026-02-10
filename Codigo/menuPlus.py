import tkinter as tk
from tkinter import messagebox
from utils import load_image_with_pillow  # Importar la función de carga de imágenes
from empleados import EmpleadoApp  # Modificar según los módulos que tengas
from gatos import GatosApp


class MenuPlusApp:
    def __init__(self, root, previous_root=None):
        self.root = root
        self.previous_root = previous_root
        self.root.title("Menú")
        self.root.configure(bg="#d6f2f9")

        # Dimensionar la pantalla
        ## Conseguir tamaño de la pantalla del equipo
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        ## Colocar dimensiones fijas para la pantalla
        window_width = int(screen_width * .6)
        window_height = int(screen_height * .8)

        ## Conseguir el centro de la pantalla
        center_width = (screen_width // 2) - (window_width // 2)
        center_height = (screen_height // 2) - (window_height // 2)

        ## Colocar la geometría a la pantalla
        self.root.geometry(f"{window_width}x{window_height}+{center_width}+{center_height}")
        self.create_separator()

        # Cargar las imágenes
        self.empleados_image = load_image_with_pillow("Image/Empleados.png", (100, 110))
        self.gatos_image = load_image_with_pillow("Image/Gatos.png", (120, 110))
        self.ventas_image = load_image_with_pillow("Image/Ventas.png", (100, 100))
        self.arrow_back_image = load_image_with_pillow("Image/arrow_back.png", (40, 40))
        self.perfil_image = load_image_with_pillow("Image/Perfil.PNG", (60, 60))

        # Verificar que las imágenes se hayan cargado correctamente
        if not all([self.empleados_image, self.gatos_image, self.ventas_image, self.arrow_back_image]):
            return

        # Crear los botones con iconos
        
        self.create_icons()
        self._crear_boton_perfil()

        # Botón "Regresar"
        back_button = tk.Button(self.root, image=self.arrow_back_image, bg="#d6f2f9", borderwidth=0, command=self.go_back)
        back_button.place(x=window_width - 130, y=window_height - 130, anchor="center")
        back_label = tk.Label(self.root, text="Regresar", font=("Helvetica", 12, "bold"), fg="black", bg="#d6f2f9")
        back_label.place(x=window_width - 130, y=window_height - 100, anchor="center")

    def create_separator(self):
        """
        Crea un separador con una etiqueta centrada.
        """
        separator_frame = tk.Frame(self.root, height=200, bg="#d6f2f9")
        separator_frame.pack(fill="x", side="top")
        label = tk.Label(separator_frame, text="Menú", font=("Helvetica", 18, "bold"), fg="black", bg="#d6f2f9")
        label.pack(pady=40)

    def create_icons(self):
        """
        Crea los botones con iconos y etiquetas.
        """
        icons_frame = tk.Frame(self.root, bg="#d6f2f9")
        icons_frame.pack(expand=True)

        # Empleados
        self.create_button_with_label(
            icons_frame, 
            self.empleados_image, 
            "Empleados", 
            self.gestionar_empleados, 
            0, 
            0
        )

        # Gatos
        self.create_button_with_label(
            icons_frame, 
            self.gatos_image, 
            "Gatos", 
            self.gestionar_gatos, 
            0, 
            1
        )

        # Ventas
        self.create_button_with_label(
            icons_frame, 
            self.ventas_image, 
            "Ventas", 
            self.gestionar_venta, 
            2, 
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

    def gestionar_empleados(self):
        self.transition_to_app(EmpleadoApp)

    def gestionar_gatos(self):
        self.transition_to_app(GatosApp)

    def gestionar_venta(self):
        messagebox.showinfo("Ventas", "Función en desarrollo")

    def transition_to_app(self, app_class):
        self.root.destroy()
        new_root = tk.Tk()
        app = app_class(new_root)
        new_root.mainloop()
    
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

    def go_back(self):
        self.root.destroy()
        from menu import MenuApp
        home_root = tk.Tk()
        MenuApp(home_root)
        home_root.mainloop()




# Crear la ventana de la aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = MenuPlusApp(root)
    root.mainloop()
