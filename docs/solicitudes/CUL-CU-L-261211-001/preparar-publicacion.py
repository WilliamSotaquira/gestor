"""
Prepara las 5 páginas de la landing del Observatorio para publicarlas como .aspx en SharePoint.

Entrada : sites/culturas/landings/observatorio/{inicio,mediciones,publicaciones,investigaciones,repositorio}.html
Salida  : .tmp-recursos/CUL-CU-L-261211-001/publicar/*.aspx  (no se versiona)

Qué hace (el HTML de origen NO se modifica):
1. Caracteres no ASCII fuera de <style>/<script> -> entidades numéricas (&#243;), para que las tildes
   no dependan de la codificación con que el servidor lea o guarde el archivo.
2. Rutas de imágenes locales (assets/img/...) -> ruta absoluta del sitio en el servidor, porque las
   páginas viven en /Paginas/ y las imágenes en /assets/img/.
3. Enlaces entre las 5 páginas (.html) -> .aspx con ruta absoluta del sitio (/.../Paginas/x.aspx). Así funcionan igual
   cuando SharePoint muestra inicio.aspx desde la raíz del sitio (sin /Paginas/ ni nombre de archivo en la dirección),
   donde un enlace relativo se resolvería contra la raíz del portal y se rompería.
4. Informa de cualquier carácter no ASCII que quede dentro de <style>/<script>.

Uso: python docs/solicitudes/CUL-CU-L-261211-001/preparar-publicacion.py
"""
import os
import re
import sys
import unicodedata

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
ORIGEN = os.path.join(RAIZ, "sites", "culturas", "landings", "observatorio")
SALIDA = os.path.join(RAIZ, ".tmp-recursos", "CUL-CU-L-261211-001", "publicar")
SITIO = "/observatorio-de-las-economias-en-las-culturas-artes-y-saberes"
# Imágenes publicadas en /assets/img/ (así quedaron las páginas en producción el 2026-12-18; verificado con HTTP 200).
RUTA_IMG = SITIO + "/assets/img/"
RUTA_PAGINAS = SITIO + "/Paginas/"
# Imágenes reemplazadas con el mismo nombre ya publicado: se les agrega ?v=N para evitar la caché del navegador y del portal.
VERSIONES = {"publicaciones-hero-escritorio.webp": "2", "publicaciones-hero-movil.webp": "2"}
PAGINAS = ["inicio", "mediciones", "publicaciones", "investigaciones", "repositorio"]

BLOQUE = re.compile(r"(<(style|script)\b[^>]*>)(.*?)(</\2>)", re.S | re.I)


def a_entidades(texto):
    return "".join(c if ord(c) < 128 else "&#%d;" % ord(c) for c in texto)


def asciar_estilo(css):
    """CSS: comentarios -> sin tildes; fuera de comentarios -> escapes CSS (\\\\hex)."""
    def sin_tildes(m):
        return unicodedata.normalize("NFKD", m.group(0)).encode("ascii", "ignore").decode()
    css = re.sub(r"/\*.*?\*/", sin_tildes, css, flags=re.S)
    return "".join(c if ord(c) < 128 else "\\%x " % ord(c) for c in css)


def asciar_script(js):
    """JS: escapes \\uXXXX (válidos en cadenas, comentarios y expresiones regulares)."""
    return "".join(c if ord(c) < 128 else "\\u%04x" % ord(c) for c in js)


def procesar(html):
    informe = {"entidades": 0, "no_ascii_en_style_script": 0, "imagenes": 0, "enlaces": 0}
    partes, pos = [], 0
    for m in BLOQUE.finditer(html):
        fuera = html[pos:m.start()]
        informe["entidades"] += sum(1 for c in fuera if ord(c) > 127)
        partes.append(a_entidades(fuera))
        interior = m.group(3)
        informe["no_ascii_en_style_script"] += sum(1 for c in interior if ord(c) > 127)
        interior = asciar_estilo(interior) if m.group(2).lower() == "style" else asciar_script(interior)
        partes.append(m.group(1) + interior + m.group(4))
        pos = m.end()
    resto = html[pos:]
    informe["entidades"] += sum(1 for c in resto if ord(c) > 127)
    partes.append(a_entidades(resto))
    salida = "".join(partes)

    # imágenes locales: src, srcset, url() y data-*
    def img(m):
        informe["imagenes"] += 1
        return m.group(1) + RUTA_IMG
    salida = re.sub(r'((?:src|srcset|href|data-src|poster)\s*=\s*"|url\(\s*[\'"]?)assets/img/', img, salida)

    for nombre, v in VERSIONES.items():
        salida = re.sub(re.escape(RUTA_IMG + nombre) + r"(?![?\w])", RUTA_IMG + nombre + "?v=" + v, salida)

    # enlaces entre las cinco páginas
    def enlace(m):
        informe["enlaces"] += 1
        return m.group(1) + RUTA_PAGINAS + m.group(2) + ".aspx"
    salida = re.sub(r'(href\s*=\s*")(' + "|".join(PAGINAS) + r")\.html", enlace, salida)
    return salida, informe


def main():
    os.makedirs(SALIDA, exist_ok=True)
    problemas = 0
    for p in PAGINAS:
        with open(os.path.join(ORIGEN, p + ".html"), encoding="utf-8") as f:
            html = f.read()
        out, inf = procesar(html)
        with open(os.path.join(SALIDA, p + ".aspx"), "w", encoding="utf-8", newline="\n") as f:
            f.write(out)
        resto = [c for c in out if ord(c) > 127]
        print("%-16s entidades %3d | imágenes %2d | enlaces %2d | no ASCII en style/script %d | no ASCII que queda %d"
              % (p + ".aspx", inf["entidades"], inf["imagenes"], inf["enlaces"], inf["no_ascii_en_style_script"], len(resto)))
        problemas += len(resto)
    print("Salida:", SALIDA)
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
