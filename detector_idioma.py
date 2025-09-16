import tkinter as tk
from langdetect import detect, LangDetectException

def detectar_idioma():
    texto = entrada_texto.get("1.0", tk.END).strip()
    if not texto:
        resultado.set("Por favor, ingresa algún texto.")
        return
    try:
        codigo = detect(texto)
        resultado.set(f"Código de idioma detectado: {codigo}")
    except LangDetectException:
        resultado.set("No se pudo detectar el idioma. Ingresa más texto.")

# Interfaz gráfica
ventana = tk.Tk()
ventana.title("Detector de Idioma")
ventana.geometry("400x250")

tk.Label(ventana, text="Introduce el texto a analizar:", font=("Arial", 12)).pack(pady=10)
entrada_texto = tk.Text(ventana, width=40, height=5, font=("Arial", 12))
entrada_texto.pack(pady=5)

tk.Button(ventana, text="Detectar idioma", command=detectar_idioma, font=("Arial", 12)).pack(pady=10)

resultado = tk.StringVar()
tk.Label(ventana, textvariable=resultado, font=("Arial", 12), fg="green").pack(pady=10)

ventana.mainloop()