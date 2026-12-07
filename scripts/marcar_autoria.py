"""Marca de autoría INVISIBLE en los HTML del catálogo. Determinístico, sin Claude.

Incrusta "Juan Secode 2027" como caracteres de ancho cero (U+200B = 0,
U+200C = 1, delimitados por U+2060) en el título y en varios textos del cuerpo,
más <meta author> y un comentario. No toca scripts ni estilos y es idempotente.
Quita además la insignia visible de la versión anterior.

Uso:
    python scripts/marcar_autoria.py            # marca todos los HTML de fuente/
    python scripts/marcar_autoria.py --verificar  # lista cuántas marcas tiene cada uno
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
AUTOR = "Juan Secode 2027"
CERO, UNO, DELIM = "\u200b", "\u200c", "\u2060"
INVISIBLES = re.compile(f"{DELIM}[{CERO}{UNO}]+{DELIM}")
BLOQUES = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>)", re.S | re.I)
TEXTO = re.compile(r">([^<>]{25,})<")
N_MARCAS = 6


def codificar(texto):
    bits = "".join(f"{b:08b}" for b in texto.encode("utf-8"))
    return DELIM + "".join(UNO if x == "1" else CERO for x in bits) + DELIM


def decodificar(marca):
    bits = "".join("1" if c == UNO else "0" for c in marca.strip(DELIM))
    return bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)).decode("utf-8")


def limpiar(s):
    s = INVISIBLES.sub("", s)
    s = re.sub(r"<style>#marca-autor\{.*?</style>\s*", "", s, flags=re.S)
    s = re.sub(r'<div id="marca-autor".*?</div>\s*', "", s, flags=re.S)
    s = re.sub(r'<meta name="author"[^>]*>\s*', "", s)
    s = re.sub(r"<!-- Autoría:[^>]*-->\s*", "", s)
    return s


def marcar(s):
    s = limpiar(s)
    marca = codificar(AUTOR)
    # título
    s = re.sub(r"(<title>)(.*?)(</title>)", lambda m: m.group(1) + m.group(2) + marca + m.group(3), s, count=1, flags=re.S)
    # meta + comentario (no visibles al abrir la página)
    meta = f'<meta name="author" content="{AUTOR}">\n<!-- Autoría: {AUTOR} -->\n'
    if "</head>" in s:
        s = s.replace("</head>", meta + "</head>", 1)
    else:  # HTML sin <head> explícito: van justo antes del título
        s = s.replace("<title>", meta + "<title>", 1)
    # textos del cuerpo, fuera de scripts y estilos
    partes = BLOQUES.split(s)
    candidatos = [(i, m) for i, p in enumerate(partes) if i % 2 == 0
                  for m in TEXTO.finditer(p) if re.search(r"[A-Za-zÁ-ú]{4}", m.group(1))]
    if candidatos:
        paso = max(1, len(candidatos) // N_MARCAS)
        elegidos = candidatos[::paso][:N_MARCAS]
        por_parte = {}
        for i, m in elegidos:
            por_parte.setdefault(i, []).append(m.end(1))
        for i, posiciones in por_parte.items():
            p = partes[i]
            for pos in sorted(posiciones, reverse=True):
                p = p[:pos] + marca + p[pos:]
            partes[i] = p
    return "".join(partes)


def archivos():
    return sorted((RAIZ / "modulos").glob("*/*/fuente/*.html"))


def main():
    verificar = "--verificar" in sys.argv
    for f in archivos():
        s = f.read_bytes().decode("utf-8")
        if verificar:
            marcas = INVISIBLES.findall(s)
            ok = marcas and all(decodificar(m) == AUTOR for m in marcas)
            print(f"{f.relative_to(RAIZ)}: {len(marcas)} marcas, {'OK' if ok else 'SIN MARCA'}")
        else:
            nuevo = marcar(s)
            f.write_bytes(nuevo.encode("utf-8"))
            print(f"{f.relative_to(RAIZ)}: marcado")


if __name__ == "__main__":
    main()
