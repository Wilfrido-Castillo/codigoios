from PIL import features
from PIL import Image

with open("arbol.png", "rb") as f:
    imagen = Image.open(f)
    imagen.load()  # Esto fuerza la carga completa del archivo