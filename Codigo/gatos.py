import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from utils import load_image_with_pillow
import os
from supabase import create_client
from dotenv import load_dotenv
load_dotenv()
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)

class GatosApp():
   def __init__(self, root):
      # Inicializar variable root
      self.codigo_color = "#fffca3"
      self.root = root
      self.root.title("Gatos")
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

      #Cargar imágenes
      self.home_image = load_image_with_pillow("Image/house_icon.png", (80, 80))
      self.perfil_image = load_image_with_pillow("Image/Perfil.png", (60, 60))
      self.gatos_disponibles = load_image_with_pillow("Image/Gato_Disponibles.png", (100, 100))
      self.gatos_historial = load_image_with_pillow("Image/Gato_Historial.png", (100, 100))

      # Inicializar los componentes para el Perfil e Inicio
      self._crear_separador_()
      self._crear_iconos_()
      self._crear_boton_inicio()
      self._crear_boton_perfil()
     
   # Crear un separador para las opciones superiores y el nombre de la ventana
   def _crear_separador_(self):
      frame_separador = tk.Frame(self.root, height=200, bg="white")
      frame_separador.pack(fill="x", side="top")

      label = tk.Label(
            frame_separador,
            text="Gatos",
            font=("Helvetica", 18, "bold"),
            fg="black",
            bg="White"
        )
      label.pack(pady=40) 

   def _crear_iconos_(self):
      frame_icono = tk.Frame(self.root, bg=self.codigo_color)
      frame_icono.pack(expand=True)

      self.create_button_with_label(
            frame_icono, 
            self.gatos_disponibles, 
            "Gatos Disponibles", 
            self.verGatosDisponibles, 
            0, 
            0
        )
      
      self.create_button_with_label(
            frame_icono, 
            self.gatos_historial, 
            "Historial de Gatos", 
            self.verHistorialGatos, 
            0, 
            1
        )
      
   def create_button_with_label(self, frame, image, text, command, row, column):
      button = tk.Button(
         frame, image=image, width=120, height=120, command=command, bg=self.codigo_color, borderwidth=0
      )
      button.grid(row=row, column=column, padx=50, pady=10)

      label = tk.Label(
         frame, text=text, font=("Helvetica", 12, "bold"), fg="black", bg=self.codigo_color
      )
      label.grid(row=row + 1, column=column, padx=50, pady=(5, 20))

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

   def verGatosDisponibles(self):
      print("Ver Gas")
   
   def verHistorialGatos(self):
      print("Ver Historial")

if __name__ == "__main__":
   root = tk.Tk()
   app = GatosApp(root)
   root.mainloop()