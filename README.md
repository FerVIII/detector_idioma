# Detector de Idioma

Este proyecto es un **detector de idioma de texto** construido en Python utilizando Tkinter para la interfaz gráfica. Permite al usuario introducir cualquier texto y obtener de manera rápida el idioma detectado.

---

## Características

- Interfaz gráfica sencilla con Tkinter.
- Permite introducir texto manualmente.
- Muestra el idioma detectado en pantalla.
- Fácil de ejecutar y probar con cualquier tipo de texto.

---

## Captura de pantalla

![Detector de Idioma](images/imagen_1.png)

---

## Requisitos

- Python 3.8 o superior
- Bibliotecas de Python:

```bash
pip install langdetect tkinter

Nota: Tkinter suele venir preinstalado con Python. Si no lo tienes, instálalo con tu gestor de paquetes.
La librería langdetect se usa para identificar automáticamente el idioma del texto ingresado.

## Estructura del proyecto
detector_idioma/
│
├── detector_idioma.py    # Script principal en Python
├── README.md             # Este archivo
└── images/
    └── imagen_1.png      # Captura de pantalla del proyecto

1. Cómo ejecutar

Clona el repositorio:

git clone git@github.com:TU_USUARIO/detector_idioma.git
cd detector_idioma


2. Instala las dependencias:

pip install langdetect


3. Ejecuta el script:

python detector_idioma.py


4. Introduce el texto que quieras analizar y haz clic en Detectar idioma.
El idioma se mostrará en la interfaz gráfica.

Personalización

Puedes cambiar el tamaño de la ventana, fuentes o colores modificando las propiedades de Tkinter.

Puedes expandir la funcionalidad para soportar más análisis de texto o estadísticas.

Licencia

Este proyecto es open-source y puede ser usado, modificado o redistribuido libremente.
```
