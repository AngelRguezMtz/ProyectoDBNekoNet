from dotenv import load_dotenv
load_dotenv()
import tkinter as tk
from tkinter import messagebox
from menu import MenuApp  # Asegúrate de que menu.py esté en el mismo directorio o ajusta la ruta
import os
from supabase import create_client, Client

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)

class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        
        # Hacer la ventana responsive
        self.root.geometry("400x300")  # Tamaño inicial
        self.root.minsize(300, 200)  # Tamaño mínimo de la ventana
        self.root.maxsize(600, 400)  # Tamaño máximo de la ventana

        # Centrar el contenido
        self.center_window()

        # Frame para los campos de login
        self.frame = tk.Frame(self.root)
        self.frame.pack(expand=True)

        # Etiquetas y campos de entrada
        self.label_username = tk.Label(self.frame, text="Usuario:")
        self.label_username.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.entry_username = tk.Entry(self.frame, width=20)
        self.entry_username.grid(row=0, column=1, padx=10, pady=10)

        self.label_password = tk.Label(self.frame, text="Contraseña:")
        self.label_password.grid(row=1, column=0, padx=10, pady=10, sticky="w")

        self.entry_password = tk.Entry(self.frame, width=20, show="*")
        self.entry_password.grid(row=1, column=1, padx=10, pady=10)

        # Botón de login
        self.login_button = tk.Button(self.frame, text="Iniciar sesión", command=self.login)
        self.login_button.grid(row=2, column=0, columnspan=2, pady=20)

    def center_window(self):
        # Obtiene el tamaño de la pantalla
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Obtiene el tamaño de la ventana
        window_width = 400
        window_height = 300

        # Calcula la posición de la ventana para centrarla
        position_top = int(screen_height / 2 - window_height / 2)
        position_left = int(screen_width / 2 - window_width / 2)

        # Establece la ubicación de la ventana
        self.root.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')

    def login(self):
        # Obtener el nombre de usuario y la contraseña ingresados
        username = self.entry_username.get()
        password = self.entry_password.get()

        # Consultar la tabla 'usuarios' para verificar si el usuario existe
        response = supabase.table('usuarios').select('contraseña').eq('usuario', username).execute()

        # Verificar si la consulta devolvió resultados
        if response.data and len(response.data) > 0:
            # Si encontramos el usuario, verificamos la contraseña
            stored_password = response.data[0]['contraseña']  # Contraseña almacenada en texto claro

            # Comparar la contraseña ingresada con la almacenada
            if password == stored_password:
                # Contraseña correcta, abrir el menú
                self.root.destroy()
                self.open_menu()
            else:
                messagebox.showerror("Error", "Contraseña incorrecta.")
        else:
            messagebox.showerror("Error", "Usuario no encontrado.")



    def open_menu(self):
        # Crear y mostrar la ventana del menú
        menu_root = tk.Tk()  # Crear una nueva ventana para el menú
        menu_root = MenuApp(menu_root)  # Pasar la ventana a la clase MenuApp
        
# Crear la ventana raíz
root = tk.Tk()
app = LoginApp(root)
root.mainloop()