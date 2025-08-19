import tkinter as tk
from tkinter import font as tkfont
import requests

# Dirección IP de la ESP32
esp32_ip = "172.26.166.48"  # Asegúrate de que esté en la misma red

# Paleta de colores moderna
COLORES = {
    "fondo": "#2E3440",        # Azul oscuro
    "sidebar": "#3B4252",      # Azul grisáceo
    "texto": "#E5E9F0",        # Blanco azulado
    "verde": "#A3BE8C",        # Verde suave
    "verde_oscuro": "#5b6f49", # Azul verdoso
    "amarillo": "#EBCB8B",     # Amarillo mostaza
    "amarillo_oscuro": "#dea97e", # Naranja suave
    "rojo": "#BF616A",         # Rojo suave
    "rojo_oscuro": "#a64358",  # Rojo
    "boton_cerrar": "#5E81AC", # Azul
    "sombra": "#4C566A"        # Gris azulado
}

# Función para cerrar la ventana
def Close_Window():
    cuadro.destroy()

# Funciones para controlar los LEDs
def control_led(color, accion):
    try:
        response = requests.get(f"http://{esp32_ip}/led/{color}/{accion}")
        print(response.text)
        actualizar_estado(color, accion)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

def actualizar_estado(color, accion):
    estado = "ENCENDIDO" if accion == "on" else "APAGADO"
    color_texto = COLORES["verde"] if accion == "on" else COLORES["rojo"]
    
    if color == "verde":
        estado_verde.config(text=estado, fg=color_texto)
    elif color == "amarillo":
        estado_amarillo.config(text=estado, fg=color_texto)
    elif color == "rojo":
        estado_rojo.config(text=estado, fg=color_texto)

# Crear la ventana principal
cuadro = tk.Tk()
cuadro.title("Control de Semáforo Inteligente")
cuadro.configure(bg="black")  
cuadro.state("zoomed")   # Pantalla completa en Windows

# Configurar fuente personalizada
fuente_titulo = tkfont.Font(family="Helvetica", size=16, weight="bold")
fuente_botones = tkfont.Font(family="Helvetica", size=12)
fuente_estado = tkfont.Font(family="Helvetica", size=14, weight="bold")

# Frame sidebar
sidebar = tk.Frame(cuadro, bg=COLORES["sidebar"], width=250)
sidebar.pack(side="left", fill="y")

# Frame principal
main_frame = tk.Frame(cuadro, bg=COLORES["fondo"])
main_frame.pack(side="right", expand=True, fill="both")

# Título
titulo = tk.Label(sidebar, text="Control de Semáforo🚦", 
                 bg=COLORES["sidebar"], fg=COLORES["texto"], font=fuente_titulo)
titulo.pack(pady=30)

# Sección Verde
frame_verde = tk.Frame(sidebar, bg=COLORES["sidebar"])
frame_verde.pack(pady=10)

tk.Label(frame_verde, text="LED Verde", bg=COLORES["sidebar"], 
        fg=COLORES["texto"], font=fuente_botones).pack()

boton_verde_on = tk.Button(frame_verde, text="Encender", bg=COLORES["verde"], 
                          fg="white", font=fuente_botones, relief="flat",
                          command=lambda: control_led("verde", "on"))
boton_verde_on.pack(pady=5, fill="x")

boton_verde_off = tk.Button(frame_verde, text="Apagar", bg=COLORES["verde_oscuro"], 
                           fg="white", font=fuente_botones, relief="flat",
                           command=lambda: control_led("verde", "off"))
boton_verde_off.pack(pady=5, fill="x")

# Sección Amarillo
frame_amarillo = tk.Frame(sidebar, bg=COLORES["sidebar"])
frame_amarillo.pack(pady=10)

tk.Label(frame_amarillo, text="LED Amarillo", bg=COLORES["sidebar"], 
        fg=COLORES["texto"], font=fuente_botones).pack()

boton_amarillo_on = tk.Button(frame_amarillo, text="Encender", bg=COLORES["amarillo"], 
                             fg="black", font=fuente_botones, relief="flat",
                             command=lambda: control_led("amarillo", "on"))
boton_amarillo_on.pack(pady=5, fill="x")

boton_amarillo_off = tk.Button(frame_amarillo, text="Apagar", bg=COLORES["amarillo_oscuro"], 
                              fg="white", font=fuente_botones, relief="flat",
                              command=lambda: control_led("amarillo", "off"))
boton_amarillo_off.pack(pady=5, fill="x")

# Sección Rojo
frame_rojo = tk.Frame(sidebar, bg=COLORES["sidebar"])
frame_rojo.pack(pady=10)

tk.Label(frame_rojo, text="LED Rojo", bg=COLORES["sidebar"], 
        fg=COLORES["texto"], font=fuente_botones).pack()

boton_rojo_on = tk.Button(frame_rojo, text="Encender", bg=COLORES["rojo"], 
                         fg="white", font=fuente_botones, relief="flat",
                         command=lambda: control_led("rojo", "on"))
boton_rojo_on.pack(pady=5, fill="x")

boton_rojo_off = tk.Button(frame_rojo, text="Apagar", bg=COLORES["rojo_oscuro"], 
                          fg="white", font=fuente_botones, relief="flat",
                          command=lambda: control_led("rojo", "off"))
boton_rojo_off.pack(pady=5, fill="x")

# Botón para cerrar
boton_cerrar = tk.Button(sidebar, text="Cerrar", bg=COLORES["boton_cerrar"], 
                        fg="white", font=fuente_botones, relief="flat",
                        command=Close_Window)
boton_cerrar.pack(side="bottom", pady=20)

# Panel de estado en el frame principal (columna izquierda)
estado_frame = tk.Frame(main_frame, bg=COLORES["fondo"])
estado_frame.grid(row=0, column=0, padx=50, pady=200, sticky="n")

tk.Label(estado_frame, text="Estado Actual", bg=COLORES["fondo"], 
        fg=COLORES["texto"], font=fuente_titulo).pack()

# Estado Verde
tk.Label(estado_frame, text="Verde:", bg=COLORES["fondo"], 
        fg=COLORES["texto"], font=fuente_estado).pack(pady=10)
estado_verde = tk.Label(estado_frame, text="DESCONOCIDO", bg=COLORES["fondo"], 
                       fg=COLORES["sombra"], font=fuente_estado)
estado_verde.pack()

# Estado Amarillo
tk.Label(estado_frame, text="Amarillo:", bg=COLORES["fondo"], 
        fg=COLORES["texto"], font=fuente_estado).pack(pady=10)
estado_amarillo = tk.Label(estado_frame, text="DESCONOCIDO", bg=COLORES["fondo"], 
                          fg=COLORES["sombra"], font=fuente_estado)
estado_amarillo.pack()

# Estado Rojo
tk.Label(estado_frame, text="Rojo:", bg=COLORES["fondo"], 
        fg=COLORES["texto"], font=fuente_estado).pack(pady=10)
estado_rojo = tk.Label(estado_frame, text="DESCONOCIDO", bg=COLORES["fondo"], 
                      fg=COLORES["sombra"], font=fuente_estado)
estado_rojo.pack()

# Representación visual del semáforo (columna derecha)
semaforo_frame = tk.Frame(main_frame, bg=COLORES["fondo"])
semaforo_frame.grid(row=0, column=1, padx=50, pady=100, sticky="n")

canvas = tk.Canvas(semaforo_frame, width=150, height=400, bg=COLORES["fondo"], highlightthickness=0)
canvas.pack()

# Marco del semáforo
canvas.create_rectangle(30, 20, 120, 380, fill="#4C566A", outline="")

# Luces del semáforo (inicialmente apagadas)
luz_roja = canvas.create_oval(40, 40, 110, 110, fill="#5E81AC", outline="")  
luz_amarilla = canvas.create_oval(40, 150, 110, 220, fill="#5E81AC", outline="")  
luz_verde = canvas.create_oval(40, 260, 110, 330, fill="#5E81AC", outline="")  

# Configurar `main_frame` con columnas responsivas
main_frame.grid_rowconfigure(0, weight=1)
main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_columnconfigure(1, weight=1)

# Función para actualizar la representación visual
def actualizar_semaforo(color, accion):
    color_luz = {
        "verde": (luz_verde, "#5b6f49" if accion == "on" else "#5E81AC"),
        "amarillo": (luz_amarilla, "#dea97e" if accion == "on" else "#5E81AC"),
        "rojo": (luz_roja, "#a64358" if accion == "on" else "#5E81AC")
    }
    canvas.itemconfig(color_luz[color][0], fill=color_luz[color][1])

# Modificar la función control_led para actualizar el semáforo visual
def control_led(color, accion):
    try:
        response = requests.get(f"http://{esp32_ip}/led/{color}/{accion}")
        print(response.text)
        actualizar_estado(color, accion)
        actualizar_semaforo(color, accion)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

# Iniciar la interfaz gráfica
cuadro.mainloop()