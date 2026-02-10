import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from utils import load_image_with_pillow
from datetime import datetime
import os
from supabase import create_client
from dotenv import load_dotenv


load_dotenv()
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)

from datetime import datetime

class mostrarComputoApp:
    def __init__(self, root, numero_computo):
        self.root = root
        self.numero_computo = numero_computo
        self.root.title(f"Computadora {numero_computo}")
        self.root.configure(bg="#f4ca8c")
        
        # Guardar dimensiones de pantalla
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        self.window_width = self.screen_width
        self.window_height = self.screen_height
        self.root.geometry(f"{self.window_width}x{self.window_height}")
        self.root.resizable(True, True)
        
        # Cargar imágenes
        self.computo_image = load_image_with_pillow(f"Image/desktop.png", (200, 200))  # Cambia el tamaño según lo deseado.
        self.home_image = load_image_with_pillow("Image/house_icon.png", (80, 80))
        self.perfil_image = load_image_with_pillow("Image/Perfil.PNG", (60, 60))
        self.arrow_back_image = load_image_with_pillow("Image/arrow_back.png", (40, 40))
        
        # Inicializar componentes
        self._crear_separador(numero_computo)
        self._mostrar_imagen_compu()
        self._mostrar_informacion_compu(numero_computo)  # Mostrar los datos de la mesa
        self._crear_boton_perfil()
        self._crear_boton_home()
        self._crear_boton_regresar()  # Llamada al nuevo botón "Regresar"
        
        
    def _crear_separador(self, numero_computo):
        separator_frame = tk.Frame(self.root, height=200, bg="white")
        separator_frame.pack(fill="x", side="top")
        label = tk.Label(
            separator_frame,
            text=f"Computadora {numero_computo}",
            font=("Helvetica", 18, "bold"),
            fg="black",
            bg="White"
        )
        label.pack(pady=40)
        
    def _mostrar_imagen_compu(self):
        if self.computo_image:
            mesa_label = tk.Label(self.root, image=self.computo_image, bg="#f4ca8c")
            mesa_label.image = self.computo_image  
            mesa_label.pack(pady=20)
    
    def _mostrar_informacion_compu(self, numero_computo):
        
    # Consulta a la base de datos para obtener información de la mesa
        try:
            respuesta = supabase.table("rentacomputo").select("*").eq("id_compu", numero_computo).execute()
            if respuesta.data:
                compu_data = respuesta.data[0]  # Obtener el primer registro
                self._crear_recuadro_compu_info(compu_data)
            else:
                messagebox.showerror("Error", f"No se encontraron datos para el equipo {numero_computo}")
        except Exception as e:
            messagebox.showerror("Error", f"Hubo un problema al obtener los datos: {e}")

    def _crear_recuadro_compu_info(self, compu_data):
        # Crear un recuadro para mostrar la información
        info_frame = tk.Frame(self.root, bg="white", borderwidth=2, relief="solid")
        info_frame.pack(pady=60, padx=40)

        # Títulos de las columnas
        titles_frame = tk.Frame(info_frame, bg="white")
        titles_frame.pack(fill="x", pady=10)

        titles = ["Estado", "Tiempo de Uso", "Orden Activa", "Atiende"]
        for title in titles:
            title_label = tk.Label(
                titles_frame,
                text=title,
                font=("Helvetica", 12, "bold"),
                bg="white",
                fg="black",
                width=15,  # Anchura uniforme
                anchor="center",
                height=2 
            )
            title_label.pack(side="left", padx=5)

        # Valores de la mesa
        values_frame = tk.Frame(info_frame, bg="white")
        values_frame.pack(fill="x", pady=10)

        # Procesar el campo `tiempo_uso` correctamente
        tiempo_uso = compu_data["tiempo_uso"] or "00:00:00"  # Si es NULL o vacío, asignar "00:00:00"
        
        # Formatear el tiempo de uso si es necesario (asegurarnos de que es un valor correcto)
        try:
            tiempo_uso_obj = datetime.strptime(tiempo_uso, "%H:%M:%S")
            tiempo_uso_formateado = tiempo_uso_obj.strftime("%H:%M:%S")  # Mostrarlo como HH:MM:SS
        except Exception as e:
            print(f"Error al formatear el tiempo de uso: {e}")
            tiempo_uso_formateado = tiempo_uso  # Usar el valor tal cual si no puede ser procesado
        
        values = [
            compu_data["estado"], 
            tiempo_uso_formateado,  # Mostrar el tiempo de uso formateado
            compu_data["clave"], 
            compu_data["atiende"]
        ]
        
        for value in values:
            value_label = tk.Label(
                values_frame,
                text=value,
                font=("Helvetica", 12),
                bg="white",
                fg="black",
                width=15,  # Anchura uniforme
                anchor="center",
                height=2  # Añadir altura para centrar verticalmente
            )
            value_label.pack(side="left", padx=5)
        info_frame.pack_configure(anchor="center")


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
     
    def _crear_boton_regresar(self):
        back_button = tk.Button(
            self.root,
            image=self.arrow_back_image,
            bg="#f4ca8c",
            borderwidth=0,
            command=self.go_back  # Llama al método ya definido para "go_back"
        )
        back_button.place(
            x=self.window_width - 130,  # Ajusta la posición según tu diseño
            y=self.window_height - 130,
            anchor="center"
        )
        back_label = tk.Label(
            self.root,
            text="Regresar",
            font=("Helvetica", 12, "bold"),
            fg="black",
            bg="#f4ca8c"
        )
        back_label.place(
            x=self.window_width - 130,
            y=self.window_height - 100,
            anchor="center"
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
    
    def go_back(self):
        self.root.destroy()
        from Computo import ComputoApp
        table_root = tk.Tk()
        ComputoApp(table_root)
        table_root.mainloop()
