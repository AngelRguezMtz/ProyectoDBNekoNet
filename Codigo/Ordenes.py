import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk
from utils import load_image_with_pillow
import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)

class ordenesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ordenes Activas")
        self.root.configure(bg="white")
        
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

        # Crear un Treeview para mostrar las ordenes
        self._crear_treeview()

        # Cargar las ordenes de la base de datos
        self.cargar_ordenes()

    def _crear_separador(self):
        separator_frame = tk.Frame(self.root, height=200, bg="white")
        separator_frame.pack(fill="x", side="top")
        label = tk.Label(
            separator_frame,
            text="Ordenes Activas",
            font=("Helvetica", 18, "bold"),
            fg="black",
            bg="White"
        )
        label.pack(pady=40) 

    def _crear_boton_perfil(self):
        self.perfil_button = tk.Button(
            self.root, image=self.perfil_image, bg="white", borderwidth=0, command=self.ver_perfil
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
            bg="white",
            borderwidth=0,
            command=self.go_home
        )
        self.home_button.place(
            relx=0.02,  # Posición relativa a la izquierda (0% del ancho)
            rely=0.01,  # Posición relativa al borde superior
            anchor="nw"  # Alineación: esquina superior izquierda
        )

    def _crear_treeview(self):
        # Crear el Treeview
        self.tree = ttk.Treeview(self.root, columns=("Clave", "Pedido", "Cantidad", "Mesa", "Atiende", "Hora Pedido", "Computadora"), show="headings")
        
        # Definir las columnas
        self.tree.heading("Clave", text="Clave")
        self.tree.heading("Pedido", text="Pedido")
        self.tree.heading("Cantidad", text="Cantidad")
        self.tree.heading("Mesa", text="Mesa")
        self.tree.heading("Atiende", text="Atiende")
        self.tree.heading("Hora Pedido", text="Hora Pedido")
        self.tree.heading("Computadora", text="Computadora")

        # Centrar el texto en cada columna
        self.tree.column("Clave", anchor="center")
        self.tree.column("Pedido", anchor="center")
        self.tree.column("Cantidad", anchor="center")
        self.tree.column("Mesa", anchor="center")
        self.tree.column("Atiende", anchor="center")
        self.tree.column("Hora Pedido", anchor="center")
        self.tree.column("Computadora", anchor= "center")
        
        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Helvetica", 10, "bold"), background="grey", foreground="black")  # Fondo más oscuro y texto blanco
        style.configure("Treeview", font=("Helvetica", 9))  # Cambiar la fuente del contenido de las filas

        # Ubicación del Treeview
        self.tree.pack(fill="both", expand=True, padx=20, pady=20)

    def cargar_ordenes(self):
        ordenes = self.obtener_ordenes()
        # Limpiar el Treeview antes de agregar nuevos datos
        for item in self.tree.get_children():
            self.tree.delete(item)

        for orden in ordenes:
            # Reemplazar valores None por cadenas vacías
            clave = orden["clave"] or ""
            pedido = orden["pedido"] or ""
            cantidad = orden["cantidad"] or ""
            mesa = orden["mesa"] or ""
            atiende = orden["atiende"] or ""
            hora_pedido = orden["hora_pedido"] or ""
            computadora = orden["computadora"] or ""

            # Insertar los valores en el Treeview
            self.tree.insert("", "end", values=(clave, pedido, cantidad, mesa, atiende, hora_pedido, computadora))

    def obtener_ordenes(self):
        # Obtener las órdenes desde la base de datos
        response = supabase.table('orden').select('*').execute()     
        return response.data  # Regresa los datos de la tabla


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
    app = ordenesApp(root)
    root.mainloop()
