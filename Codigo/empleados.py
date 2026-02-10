import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # Importa Pillow
from utils import load_image_with_pillow
################################
# Intrucciones para crear la conexión con la base de datos
import os
from supabase import create_client
from dotenv import load_dotenv
load_dotenv()

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)
#############################################

class EmpleadoApp:
    def __init__(self, root):
        # Inicializar variable root
        self.codigo_color = "#d0b3e4"
        self.root = root
        self.root.title("Empleados")
        self.root.configure(bg=self.codigo_color)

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

        ## Colocar que no se pueda modificar el tamaño
        self.root.resizable(0, 0)

        self.home_image = load_image_with_pillow("Image/house_icon.png", (80, 80))
        self.perfil_image = load_image_with_pillow("Image/Perfil.png", (60, 60))

        # Inicializar los componentes para el Perfil e Inicio
        self._crear_separador_()
        self._crear_boton_inicio()
        self._crear_boton_perfil()
    
    def _crear_separador_(self):
      frame_separador = tk.Frame(self.root, height=200, bg="white")
      frame_separador.pack(fill="x", side="top")

      label = tk.Label(
            frame_separador,
            text="Empleados",
            font=("Helvetica", 18, "bold"),
            fg="black",
            bg="White"
        )
      label.pack(pady=28) 

    # Crear la función del boton para ver el perfil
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

   # Función para crear la funcionalidad del botón para regresar a inicio
    def _crear_boton_inicio(self):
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

    # Función que permite la funcionalidad de ver el perfil del usuario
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
   
    # Función que permite la funcionalidad de regresar al menú principal
    def go_home(self):
        self.root.destroy()
        from menuPlus import MenuPlusApp
        home_root = tk.Tk()
        MenuPlusApp(home_root)
        home_root.mainloop()

    # Con esta función permite imprimir en pantalla la información con del empleado junto con su nomina
    def cargar_empleados(self, idempleado):
        respuesta = supabase.rpc("mostrar_datos_empleado", {"id_empleado": idempleado}).execute()
        empleado = respuesta.data
        id_empleado, nombre, apellidop, apellidom, area = empleado["idempleado"], empleado["nombre"], empleado["apellidop"], empleado["apellidom"], empleado["area"]
        sueldo, diaslaborales, turno = empleado["sueldo"], empleado["diaslaborales"], empleado["turno"]
        print(f"Id Empleado: {id_empleado}, Nombre: {nombre}, Apellido Paterno: {apellidop}, Apellido Materno: {apellidom}, Area: {area}, Sueldo: {sueldo}, Dias Laborales: {diaslaborales}, Turno: {turno}")
    
    # Con esta función permite imprimir la información de todos los empleados junto con sus nominas
    def cargar_empleados(self):
        respuesta = supabase.rpc("mostrar_datos_empleados").execute()
        for empleados in respuesta.data:
            empleado = empleados["resultado"]
            if (empleado):
                id_empleado, nombre, apellidop, apellidom, area = empleado["idempleado"], empleado["nombre"], empleado["apellidop"], empleado["apellidom"], empleado["area"]
                sueldo, diaslaborales, turno = empleado["sueldo"], empleado["diaslaborales"], empleado["turno"]
                print(f"Id Empleado: {id_empleado}, Nombre: {nombre}, Apellido Paterno: {apellidop}, Apellido Materno: {apellidom}, Area: {area}, Sueldo: {sueldo}, Dias Laborales: {diaslaborales}, Turno: {turno}")

if __name__ == "__main__":
    root = tk.Tk()
    app = EmpleadoApp(root)
    root.mainloop()