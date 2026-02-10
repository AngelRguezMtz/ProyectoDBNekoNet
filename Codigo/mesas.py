import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from utils import load_image_with_pillow
from mostrarMesa import mostrarMesaApp
import os
from supabase import create_client
from dotenv import load_dotenv
load_dotenv()
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)

class MesasApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mesas")
        self.root.configure(bg="#f4ca8c")

        # Guardar dimensiones de pantalla
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.screen_width}x{self.screen_height}")
        self.root.resizable(True, True)

        # Cargar imágenes
        self.mesaIcono_image = load_image_with_pillow("Image/mesa_icono.PNG", (100, 90))
        self.home_image = load_image_with_pillow("Image/house_icon.png", (80, 80))
        self.perfil_image = load_image_with_pillow("Image/Perfil.PNG", (60, 60))

        # Inicializar componentes
        self._crear_separador()
        self._crear_iconos_mesas()
        self._crear_boton_perfil()
        self._crear_boton_home()

    def _crear_separador(self):
        separator_frame = tk.Frame(self.root, height=200, bg="#fdf3e5")
        separator_frame.pack(fill="x", side="top")
        label = tk.Label(
            separator_frame,
            text="Mesas",
            font=("Helvetica", 18, "bold"),
            fg="black",
            bg="#fdf3e5"
        )
        label.pack(pady=40)

    def _crear_iconos_mesas(self):
        icons_frame = tk.Frame(self.root, bg="#f4ca8c")
        icons_frame.pack(expand=True)

        mesas_data = [
            ("1", 0, 0, self.abrir_mesa_1),
            ("2", 0, 1, self.abrir_mesa_2),
            ("3", 1, 0, self.abrir_mesa_3),
            ("4", 1, 1, self.abrir_mesa_4),
            ("5", 2, 0, self.abrir_mesa_5),
            ("6", 2, 1, self.abrir_mesa_6),
        ]

        for numero, row, col, command in mesas_data:
            self._crear_mesa(icons_frame, numero, row, col, command)

    def _crear_mesa(self, frame, numero, row, col, command):
        mesa_frame = tk.Frame(frame, bg="#f4ca8c")
        mesa_frame.grid(row=row, column=col, padx=80, pady=30)

        label = tk.Label(mesa_frame, text=numero, font=("Helvetica", 12, "bold"), fg="black", bg="#f4ca8c")
        label.pack()

        icon = tk.Button(mesa_frame, image=self.mesaIcono_image, command=command, borderwidth=0, bg="#f4ca8c")
        icon.pack()

        
    def _crear_boton_perfil(self):
        self.perfil_button = tk.Button(
            self.root, image=self.perfil_image, bg="#fdf3e5", borderwidth=0, command=self.ver_perfil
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
            bg="#fdf3e5",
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
        
    def cargar_mesa(self, idmesa):
        respuesta = supabase.table("mesas").select("*").eq("id_mesa", idmesa).execute()
        mesa = respuesta.data[0]
        id_mesa, sector, nsillas = mesa["id_mesa"], mesa["sector"], mesa["nsillas"]
        print(f"Id Mesa: {id_mesa}, Sector: {sector}, Numero de Sillas: {nsillas}")

    def abrir_mesa_1(self):
        self.transition_to_app(lambda root: mostrarMesaApp(root, "1"))

    def abrir_mesa_2(self):
        self.transition_to_app(lambda root: mostrarMesaApp(root, "2"))

    def abrir_mesa_3(self):
        self.transition_to_app(lambda root: mostrarMesaApp(root, "3"))

    def abrir_mesa_4(self):
        self.transition_to_app(lambda root: mostrarMesaApp(root, "4"))

    def abrir_mesa_5(self):
        self.transition_to_app(lambda root: mostrarMesaApp(root, "5"))

    def abrir_mesa_6(self):
        self.transition_to_app(lambda root: mostrarMesaApp(root, "6"))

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


if __name__ == "__main__":
    root = tk.Tk()
    app = MesasApp(root)
    root.mainloop()
