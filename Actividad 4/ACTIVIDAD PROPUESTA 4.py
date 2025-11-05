import tkinter as tk

USUARIO_CORRECTO = "Pamela_Olivo"
PASSWORD_CORRECTO = "09011960"

class AppLogin:
    def __init__(self, master):
        self.master = master
        self.master.geometry("500x500")
        self.master.config(bg="orchid1")
        self.master.title("Mi primera app con Tkinter")

        icon = tk.PhotoImage(file="pudin.png")
        self.master.iconphoto(True, icon)
        
        
        self.etiqueta_usuario = tk.Label(master, text="Usuario")
        self.etiqueta_usuario.pack()

        self.input_usuario = tk.Entry(master)
        self.input_usuario.pack()

        self.etiqueta_password = tk.Label(master, text="Password")
        self.etiqueta_password.pack()

        self.input_password = tk.Entry(master, show="*") # show="*" para ocultar la contraseña
        self.input_password.pack()

        self.mensaje = tk.Label(master)
        self.mensaje.pack()

        self.boton = tk.Button(master, text="Haz click aquí", command=self.validar_credenciales)
        self.boton.pack()

        self.etiqueta_autor = tk.Label(master, text="Por: Olkys Pamela Olivo Garrido")
        self.etiqueta_autor.pack()
        self.master.config(bg="thistle1")


        self.etiqueta_matricula = tk.Label(master, text="Matricula: LR-2024-02080")
        self.etiqueta_matricula.pack()
        self.master.config(bg="thistle1")


    def validar_credenciales(self):
        usuario = self.input_usuario.get()
        password = self.input_password.get()

        if usuario == USUARIO_CORRECTO and password == PASSWORD_CORRECTO:
            self._mostrar_mensaje("Acceso correcto", "green")
        else:
            self._mostrar_mensaje("Usuario o contraseña incorrectos", "red") 

    def _mostrar_mensaje(self, texto, color):
        self.mensaje.config(text=texto, foreground=color)


if __name__ == "__main__":
    ventana_principal = tk.Tk()
    app = AppLogin(ventana_principal)
    ventana_principal.mainloop()