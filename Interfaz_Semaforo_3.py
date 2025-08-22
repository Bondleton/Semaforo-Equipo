import tkinter as tk
from tkinter import font as tkfont
import requests

# Dirección IP de la ESP32
esp32_ip = "172.26.164.89"  # Asegúrate de que esté en la misma red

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

# Variables de estado
estado_leds = {
    "verde": False,
    "amarillo": False,
    "rojo": False
}

# Función para cerrar la ventana
def Close_Window():
    cuadro.destroy()

# Función para controlar los LEDs (toggle)
def toggle_led(color):
    try:
        response = requests.get(f"http://{esp32_ip}/led/{color}/toggle")
        print(response.text)
        estado_leds[color] = not estado_leds[color]
        actualizar_estado(color)
        actualizar_semaforo(color, "on" if estado_leds[color] else "off")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

def actualizar_estado(color):
    estado = "ENCENDIDO" if estado_leds[color] else "APAGADO"
    color_texto = COLORES["verde"] if estado_leds[color] else COLORES["rojo"]
    
    if color == "verde":
        estado_verde.config(text=estado, fg=color_texto)
        boton_verde.config(bg=COLORES["verde"] if estado_leds[color] else COLORES["verde_oscuro"])
    elif color == "amarillo":
        estado_amarillo.config(text=estado, fg=color_texto)
        boton_amarillo.config(bg=COLORES["amarillo"] if estado_leds[color] else COLORES["amarillo_oscuro"])
    elif color == "rojo":
        estado_rojo.config(text=estado, fg=color_texto)
        boton_rojo.config(bg=COLORES["rojo"] if estado_leds[color] else COLORES["rojo_oscuro"])

# Funciones para inicio de rutina
def iniciar_rutina():
    try:
        response = requests.get(f"http://{esp32_ip}/rutina/semaforo/on")
        print(response.text)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

# Funciones para detener rutina
def apagar_rutina():
    try:
        response = requests.get(f"http://{esp32_ip}/rutina/semaforo/off")
        print(response.text)
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

# Función tiempo del verde
def enviar_tiempo_verde(event):
    valor = slider_tiempo_verde.get()
    try:
        response = requests.get(f"http://{esp32_ip}/tiempo/verde?tiempo={valor}")
        print(response.text)
        # Mostrar confirmación visual
        slider_tiempo_verde.config(fg=COLORES["verde"])
        cuadro.after(1000, lambda: slider_tiempo_verde.config(fg=COLORES["texto"]))
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        slider_tiempo_verde.config(fg=COLORES["rojo"])
        cuadro.after(1000, lambda: slider_tiempo_verde.config(fg=COLORES["texto"]))

# Función tiempo del amarillo
def enviar_tiempo_amarillo(event):
    valor = slider_tiempo_amarillo.get()
    try:
        response = requests.get(f"http://{esp32_ip}/tiempo/amarillo?tiempo={valor}")
        print(response.text)
        # Mostrar confirmación visual
        slider_tiempo_amarillo.config(fg=COLORES["amarillo"])
        cuadro.after(1000, lambda: slider_tiempo_amarillo.config(fg=COLORES["texto"]))
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        slider_tiempo_amarillo.config(fg=COLORES["rojo"])
        cuadro.after(1000, lambda: slider_tiempo_amarillo.config(fg=COLORES["texto"]))

# Función tiempo del rojo
def enviar_tiempo_rojo(event):
    valor = slider_tiempo_rojo.get()
    try:
        response = requests.get(f"http://{esp32_ip}/tiempo/rojo?tiempo={valor}")
        print(response.text)
        # Mostrar confirmación visual
        slider_tiempo_rojo.config(fg=COLORES["rojo"])
        cuadro.after(1000, lambda: slider_tiempo_rojo.config(fg=COLORES["texto"]))
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        slider_tiempo_rojo.config(fg=COLORES["rojo"])
        cuadro.after(1000, lambda: slider_tiempo_rojo.config(fg=COLORES["texto"]))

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

boton_verde = tk.Button(frame_verde, text="Encender/Apagar", bg=COLORES["verde_oscuro"], 
                       fg="white", font=fuente_botones, relief="flat",
                       command=lambda: toggle_led("verde"))
boton_verde.pack(pady=5, fill="x")

# Slider para ajustar tiempo del LED Verde (1 a 10 segundos)
slider_tiempo_verde = tk.Scale(
    frame_verde,
    from_=1, to=10,
    orient="horizontal",
    label="Tiempo Verde (segundos)",
    length=200,
    bg=COLORES["sidebar"],
    fg=COLORES["texto"],
    troughcolor=COLORES["verde_oscuro"],
    highlightthickness=0
)
slider_tiempo_verde.set(3)  # valor inicial 3 segundos
slider_tiempo_verde.pack(pady=10)

# Asociar el evento de soltar el slider al envío del valor
slider_tiempo_verde.bind("<ButtonRelease-1>", enviar_tiempo_verde)

# Sección Amarillo
frame_amarillo = tk.Frame(sidebar, bg=COLORES["sidebar"])
frame_amarillo.pack(pady=10)

tk.Label(frame_amarillo, text="LED Amarillo", bg=COLORES["sidebar"], 
        fg=COLORES["texto"], font=fuente_botones).pack()

boton_amarillo = tk.Button(frame_amarillo, text="Encender/Apagar", bg=COLORES["amarillo_oscuro"], 
                          fg="white", font=fuente_botones, relief="flat",
                          command=lambda: toggle_led("amarillo"))
boton_amarillo.pack(pady=5, fill="x")

# Slider para ajustar tiempo del LED Amarillo (1 a 10 segundos)
slider_tiempo_amarillo = tk.Scale(
    frame_amarillo,
    from_=1, to=10,
    orient="horizontal",
    label="Tiempo Amarillo (segundos)",
    length=200,
    bg=COLORES["sidebar"],
    fg=COLORES["texto"],
    troughcolor=COLORES["amarillo_oscuro"],
    highlightthickness=0
)
slider_tiempo_amarillo.set(1)  # valor inicial 1 segundo
slider_tiempo_amarillo.pack(pady=10)

# Asociar el evento de soltar el slider al envío del valor
slider_tiempo_amarillo.bind("<ButtonRelease-1>", enviar_tiempo_amarillo)

# Sección Rojo
frame_rojo = tk.Frame(sidebar, bg=COLORES["sidebar"])
frame_rojo.pack(pady=10)

tk.Label(frame_rojo, text="LED Rojo", bg=COLORES["sidebar"], 
        fg=COLORES["texto"], font=fuente_botones).pack()

boton_rojo = tk.Button(frame_rojo, text="Encender/Apagar", bg=COLORES["rojo_oscuro"], 
                      fg="white", font=fuente_botones, relief="flat",
                      command=lambda: toggle_led("rojo"))
boton_rojo.pack(pady=5, fill="x")

# Slider para ajustar tiempo del LED Rojo (1 a 10 segundos)
slider_tiempo_rojo = tk.Scale(
    frame_rojo,
    from_=1, to=10,
    orient="horizontal",
    label="Tiempo Rojo (segundos)",
    length=200,
    bg=COLORES["sidebar"],
    fg=COLORES["texto"],
    troughcolor=COLORES["rojo_oscuro"],
    highlightthickness=0
)
slider_tiempo_rojo.set(2)  # valor inicial 2 segundos
slider_tiempo_rojo.pack(pady=10)

# Asociar el evento de soltar el slider al envío del valor
slider_tiempo_rojo.bind("<ButtonRelease-1>", enviar_tiempo_rojo)

# Botones rutina semaforo
frame_rutina = tk.Frame(sidebar, bg=COLORES["sidebar"])
frame_rutina.pack(pady=20)

boton_rutina_on = tk.Button(frame_rutina, text="Iniciar Rutina", bg=COLORES["verde"], 
                                fg="white", font=fuente_botones, relief="flat",
                                command=iniciar_rutina)
boton_rutina_on.pack(pady=5, fill="x")

boton_rutina_off = tk.Button(frame_rutina, text="Apagar Rutina", bg=COLORES["rojo"], 
                                fg="white", font=fuente_botones, relief="flat",
                                command=apagar_rutina)
boton_rutina_off.pack(pady=5, fill="x")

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
estado_verde = tk.Label(estado_frame, text="APAGADO", bg=COLORES["fondo"], 
                       fg=COLORES["rojo"], font=fuente_estado)
estado_verde.pack()

# Estado Amarillo
tk.Label(estado_frame, text="Amarillo:", bg=COLORES["fondo"], 
        fg=COLORES["texto"], font=fuente_estado).pack(pady=10)
estado_amarillo = tk.Label(estado_frame, text="APAGADO", bg=COLORES["fondo"], 
                          fg=COLORES["rojo"], font=fuente_estado)
estado_amarillo.pack()

# Estado Rojo
tk.Label(estado_frame, text="Rojo:", bg=COLORES["fondo"], 
        fg=COLORES["texto"], font=fuente_estado).pack(pady=10)
estado_rojo = tk.Label(estado_frame, text="APAGADO", bg=COLORES["fondo"], 
                      fg=COLORES["rojo"], font=fuente_estado)
estado_rojo.pack()

# Representación visual del semáforo (columna derecha)
semaforo_frame = tk.Frame(main_frame, bg=COLORES["fondo"])
semaforo_frame.grid(row=0, column=1, padx=50, pady=100, sticky="n")

canvas = tk.Canvas(semaforo_frame, width=150, height=400, bg=COLORES["fondo"], highlightthickness=0)
canvas.pack()

# Marco del semáforo
canvas.create_rectangle(30, 20, 120, 380, fill="#4C566A", outline="")

# Luces del semáforo (inicialmente apagadas)
luz_roja = canvas.create_oval(40, 40, 110, 110, fill="#3B4252", outline="")  
luz_amarilla = canvas.create_oval(40, 150, 110, 220, fill="#3B4252", outline="")  
luz_verde = canvas.create_oval(40, 260, 110, 330, fill="#3B4252", outline="")  

# Configurar `main_frame` con columnas responsivas
main_frame.grid_rowconfigure(0, weight=1)
main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_columnconfigure(1, weight=1)

# Función para actualizar la representación visual
def actualizar_semaforo(color, accion):
    color_luz = {
        "verde": (luz_verde, "#A3BE8C" if accion == "on" else "#3B4252"),
        "amarillo": (luz_amarilla, "#EBCB8B" if accion == "on" else "#3B4252"),
        "rojo": (luz_roja, "#BF616A" if accion == "on" else "#3B4252")
    }
    canvas.itemconfig(color_luz[color][0], fill=color_luz[color][1])

# Iniciar la interfaz gráfica
cuadro.mainloop()