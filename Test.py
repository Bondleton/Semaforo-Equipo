import tkinter as tk
from PIL import ImageTk, Image

# Estados iniciales de los focos
estado_focos = {
    "verde": False,
    "amarillo": False,
    "rojo": False
}

# Paleta de colores personalizada
COLORES = {
    "fondo": "#2E3440",
    "texto": "#E5E9F0",
    "boton_encender": "#A3BE8C",
    "boton_apagar": "#BF616A",
    "estado_encendido": "#8FBCBB",
    "estado_apagado": "#D8DEE9"
}

# Función genérica para encender/apagar un foco
def toggle_foco(color):
    global img_verde, img_amarillo, img_rojo

    # Cambiar estado
    estado_focos[color] = not estado_focos[color]

    # Cargar imágenes según estado
    if estado_focos[color]:
        nueva_img = ImageTk.PhotoImage(Image.open(f"{color}_on.png").resize((100, 100)))
        botones[color].config(
            text=f"APAGAR {color.upper()}",
            bg=COLORES["boton_apagar"],
            activebackground="#d08770"
        )
    else:
        nueva_img = ImageTk.PhotoImage(Image.open(f"{color}_off.png").resize((100, 100)))
        botones[color].config(
            text=f"ENCENDER {color.upper()}",
            bg=COLORES["boton_encender"],
            activebackground="#a3be8c"
        )

    # Actualizar label correspondiente
    labels[color].config(image=nueva_img)
    imagenes[color] = nueva_img  # Para evitar que el recolector de basura elimine la referencia

    # Actualizar etiqueta general de estado
    if any(estado_focos.values()):
        etiqueta_estado.config(text="Estado: ALGUNOS ENCENDIDOS", fg=COLORES["estado_encendido"])
    else:
        etiqueta_estado.config(text="Estado: TODOS APAGADOS", fg=COLORES["estado_apagado"])


# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Control de Focos")
ventana.geometry("600x300")
ventana.configure(bg=COLORES["fondo"])

# Cargar imágenes iniciales
imagenes = {
    "verde": ImageTk.PhotoImage(Image.open("verde_off.png").resize((100, 100))),
    "amarillo": ImageTk.PhotoImage(Image.open("amarillo_off.png").resize((100, 100))),
    "rojo": ImageTk.PhotoImage(Image.open("rojo_off.png").resize((100, 100)))
}

# Frame para contener las imágenes
frame_imagenes = tk.Frame(ventana, bg=COLORES["fondo"])
frame_imagenes.pack(pady=20)

# Diccionarios para labels y botones
labels = {}
botones = {}

# Crear labels y botones por cada foco
colores = ["verde", "amarillo", "rojo"]
for i, color in enumerate(colores):
    # Label con la imagen
    labels[color] = tk.Label(frame_imagenes, image=imagenes[color], bg=COLORES["fondo"])
    labels[color].grid(row=0, column=i, padx=20)

    # Botón individual
    botones[color] = tk.Button(
        ventana,
        text=f"ENCENDER {color.upper()}",
        font=("Arial", 10, "bold"),
        bg=COLORES["boton_encender"],
        fg=COLORES["texto"],
        activebackground="#a3be8c",
        activeforeground=COLORES["texto"],
        command=lambda c=color: toggle_foco(c),
        width=20,
        relief="flat",
        borderwidth=0
    )
    botones[color].pack(pady=5)

# Etiqueta de estado general
etiqueta_estado = tk.Label(
    ventana,
    text="Estado: TODOS APAGADOS",
    font=("Arial", 12, "bold"),
    bg=COLORES["fondo"],
    fg=COLORES["estado_apagado"]
)
etiqueta_estado.pack(pady=10)

# Ejecutar la aplicación
ventana.mainloop()
