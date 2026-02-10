import tkinter as tk
import os
from tkinter import messagebox
from utils import load_image_with_pillow  # Importa la función desde utils
from mostrarComputo import mostrarComputoApp
from supabase import create_client
from dotenv import load_dotenv
load_dotenv()
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)

class ComputoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Computo")
        self.root.configure(bg="white")

        # Guardar las dimensiones de la pantalla como atributos de la clase
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.screen_width}x{self.screen_height}")
        self.root.resizable(True, True)

        # Crear un Frame vacío que actuará como separador
        separator_frame = tk.Frame(self.root, height=200, bg="#e8b05f")
        separator_frame.pack(fill="x", side="top")

        # Crear la etiqueta centrada que dice "Computo"
        label = tk.Label(separator_frame, text="Computo", font=("Helvetica", 18, "bold"), fg="black", bg="#e8b05f")
        label.pack(pady=40)

        # Crear un Frame para los iconos de las computadoras
        icons_frame = tk.Frame(self.root, bg="white")
        icons_frame.pack(expand=True)

        # Cargar las imágenes usando utils
        self.CpIcono_image = load_image_with_pillow("Image/desktop.png", (100, 90))
        self.home_image = load_image_with_pillow("Image/house_icon.png", (80, 80))
        self.perfil_image = load_image_with_pillow("Image/Perfil.PNG", (60, 60))

        # Crear botones para las computadoras
        self.crear_Compu(icons_frame, "1", 0, 0, self.abrir_Cp1)
        self.crear_Compu(icons_frame, "2", 0, 1, self.abrir_Cp2)
        self.crear_Compu(icons_frame, "3", 1, 0, self.abrir_Cp3)
        self.crear_Compu(icons_frame, "4", 1, 1, self.abrir_Cp4)
        self.crear_Compu(icons_frame, "5", 2, 0, self.abrir_Cp5)
        self.crear_Compu(icons_frame, "6", 2, 1, self.abrir_Cp6)

        # Crear los botones de perfil y home
        self._crear_boton_perfil()
        self._crear_boton_home()


    def crear_Compu(self, frame, numero, row, col, command):
        """
        Crea un botón para representar cada computadora con su número.
        """
        Compu_frame = tk.Frame(frame, bg="white")
        Compu_frame.grid(row=row, column=col, padx=80, pady=30)

        label = tk.Label(Compu_frame, text=numero, font=("Helvetica", 12, "bold"), fg="black", bg="white")
        label.pack()

        icon = tk.Button(Compu_frame, image=self.CpIcono_image, command=command, borderwidth=0, bg="white")
        icon.pack()

    def _crear_boton_perfil(self):
        self.perfil_button = tk.Button(
            self.root, image=self.perfil_image, bg="#e8b05f", borderwidth=0, command=self.ver_perfil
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
            bg="#e8b05f",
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

    
    def abrir_Cp1(self):
        self.transition_to_app(lambda root: mostrarComputoApp(root, "1"))

    def abrir_Cp2(self):
        self.transition_to_app(lambda root: mostrarComputoApp(root, "2"))

    def abrir_Cp3(self):
        self.transition_to_app(lambda root: mostrarComputoApp(root, "3"))

    def abrir_Cp4(self):
        self.transition_to_app(lambda root: mostrarComputoApp(root, "4"))

    def abrir_Cp5(self):
        self.transition_to_app(lambda root: mostrarComputoApp(root, "5"))

    def abrir_Cp6(self):
        self.transition_to_app(lambda root: mostrarComputoApp(root, "6"))

    def go_home(self):
        self.root.destroy()
        from menu import MenuApp
        home_root = tk.Tk()
        MenuApp(home_root)
        home_root.mainloop()
    
    def transition_to_app(self, app_class):
        self.root.destroy()
        new_root = tk.Tk()
        app_class(new_root)  # Ejecuta el constructor con parámetros
        new_root.mainloop()

# Para probar la aplicación de forma independiente
if __name__ == "__main__":
    root = tk.Tk()
    app = ComputoApp(root)
    root.mainloop()
