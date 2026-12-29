"""Traduce al inglés los dibujos de popucifras.

Uso: python3 imagenes/traducir.py imagenes/tetrax.svg [otro.svg ...]

Cada dibujo traducido queda junto al original: tetrax.svg -> tetrax-en.svg.
Solo cambia los textos. Si aparece una palabra que no está en el diccionario,
se detiene y avisa, para que no quede nada a medio traducir.
"""

import re
import sys
from pathlib import Path

FRASES = {
    "nombre en fondo oscuro: salida": "name on dark background: output",
    "fuera del dibujo:": "not in the drawing:",
}

# Los números del final se conservan: gesto0 -> gesture0.
PALABRAS = {
    "afinacion": "tuning",
    "alimentacion": "power",
    "altura": "pitch",
    "barra": "bar",
    "bateria": "battery",
    "boton": "button",
    "caos": "chaos",
    "disparo": "trigger",
    "encendido": "switch",
    "estereo": "stereo",
    "fin": "end",
    "fuente": "supply",
    "gesto": "gesture",
    "influencia": "influence",
    "modo": "mode",
    "salida": "output",
    "simetria": "symmetry",
    "subida": "rise",
    "tierra": "ground",
    "triangulo": "triangle",
}
IGUALES = {"audio", "cv", "env", "fm", "glitch", "manual", "osc", "principal"}


def traducir(texto):
    if " · " in texto:  # título: instrumento y fabricante
        return texto
    if texto in FRASES:
        return FRASES[texto]
    for original, traducida in FRASES.items():
        if texto.startswith(original):
            return traducida + traducir(texto[len(original):])
    return re.sub(r"[^\W\d_]+", _palabra, texto)


def _palabra(encontrada):
    palabra = encontrada[0]
    if palabra in IGUALES:
        return palabra
    if palabra not in PALABRAS:
        raise ValueError(f"falta traducir '{palabra}'")
    return PALABRAS[palabra]


def main(rutas):
    if not rutas:
        print(__doc__, file=sys.stderr)
        return 2
    for ruta in map(Path, rutas):
        svg = ruta.read_text(encoding="utf-8")
        try:
            svg = re.sub(r"(<text[^>]*>)([^<]*)", lambda m: m[1] + traducir(m[2]), svg)
        except ValueError as error:
            print(f"{ruta}: {error}", file=sys.stderr)
            return 1
        salida = ruta.with_name(f"{ruta.stem}-en.svg")
        salida.write_text(svg, encoding="utf-8")
        print(salida)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
