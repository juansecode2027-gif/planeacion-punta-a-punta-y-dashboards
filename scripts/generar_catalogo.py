"""Genera el catálogo de indicadores de un módulo desde su indicadores.json.

Determinístico, sin llamadas a Claude. Uso:
    python scripts/generar_catalogo.py evals
Lee    modulos/<m>/1-teoria/indicadores.json
Escribe modulos/<m>/CATALOGO.md (no editar a mano: se regenera).
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BARRA = chr(124)
ESCAPADA = chr(92) + chr(124)


def celda(texto):
    return str(texto).replace(BARRA, ESCAPADA).replace(chr(10), " ")


def docs_html(modulo):
    filas = ["| Documento | Archivo |", "|---|---|"]
    for carpeta, nombre in (("1-teoria", "Teoría"), ("2-dashboard", "Dashboard")):
        for f in sorted((RAIZ / "modulos" / modulo / carpeta / "fuente").glob("*.html")):
            ruta = f.relative_to(RAIZ / "modulos" / modulo).as_posix()
            filas.append(f"| {nombre} | [{f.name}]({ruta}) |")
    return filas


def generar(modulo):
    ruta = RAIZ / "modulos" / modulo / "1-teoria" / "indicadores.json"
    d = json.loads(ruta.read_text(encoding="utf-8"))
    principal = d.get("principal")
    tipos = d["tipos"]
    total = sum(len(f["indicadores"]) for t in tipos for f in t["familias"])
    n_fam = sum(len(t["familias"]) for t in tipos)
    L = [
        f"# Catálogo de indicadores — {d['titulo']}",
        "",
        f"> Generado desde `1-teoria/indicadores.json` (teoría v{d['version']}). "
        f"No se edita a mano: corre `python scripts/generar_catalogo.py {modulo}`.",
        "",
        *([f"> {d['nota']}", ""] if d.get("nota") else []),
        f"**{len(tipos)} tipos · {n_fam} familias · {total} indicadores.** "
        "Jerarquía: Tipo > Familia > Indicador. ★ = indicador principal.",
        "",
        "## Objetivo",
        "",
        "Que cualquier proyecto que requiera este módulo **solo tenga que "
        "adaptarlo**, y no diseñarlo desde cero. **Adaptar** es ajustar lo "
        "flexible según el perfil del proyecto (qué tipos aplican, metas, "
        "rutas, prompts); lo fijo se cumple siempre. **Construir** es llevar "
        "esa estructura adaptada al proyecto real. La construcción la lleva a "
        "cabo una **oficina de inteligencia artificial** mediante una "
        "**orquestación de agentes**, planeada desde el repo de quien aplica "
        "(no desde este): acá solo está la información que esa oficina "
        "necesita.",
        "",
        "## Documentos HTML del módulo",
        "",
        "Los dos documentos originales, completos y navegables. Incluyen un "
        "ejemplo de CRM de ventas (y de call center) a modo ilustrativo; "
        "GitHub no los renderiza: se abren descargando el archivo.",
        "",
        *docs_html(modulo),
        "",
        "## Índice",
        "",
    ]
    for ti, t in enumerate(tipos, 1):
        n = sum(len(f["indicadores"]) for f in t["familias"])
        L.append(f"{ti}. [{t['n']}](#tipo-{ti}) ({n} indicadores)")
    L.append("")
    for ti, t in enumerate(tipos, 1):
        L += [f'<a id="tipo-{ti}"></a>', "",
              f"## Tipo {ti} · {t['n']}", "", t["intro"], ""]
        for fi, f in enumerate(t["familias"], 1):
            L += [f"### {ti}.{fi} {f['n']}", "", f["intro"], "",
                  "| N.º | Id | Indicador | Qué mide | Meta / mínimo |",
                  "|---|---|---|---|---|"]
            for ii, i in enumerate(f["indicadores"], 1):
                star = " ★" if i["id"] == principal else ""
                meta = i["tener"][0] if i.get("tener") else ""
                L.append(f"| {ti}.{fi}.{ii} | `{i['id']}` | "
                         f"{celda(i['n'])} *({celda(i['en'])})*{star} | "
                         f"{celda(i['intro'])} | {celda(meta)} |")
            L.append("")
            for ii, i in enumerate(f["indicadores"], 1):
                star = " ★" if i["id"] == principal else ""
                L += [f"<details><summary><b>{ti}.{fi}.{ii} {i['n']}</b>{star} "
                      f"— <code>{i['id']}</code></summary>", "",
                      f"- **Técnico:** {i['tec']}",
                      f"- **En palabras simples:** {i['sim']}",
                      f"- **Cuándo usarlo:** {i['cuando']}",
                      f"- **Por qué importa:** {i['porque']}",
                      "- **Qué tener en cuenta:**"]
                L += [f"  - {x}" for x in i["tener"]]
                L += [f"- **Qué haría un AI engineer:** {i['eng']}",
                      f"- **Cómo mejorarlo:** {i['mejorar']['t']}",
                      f"- **Qué mirar del resultado:** {i['mirar']}",
                      f"- **Dónde se guarda:** {i['guardar']}",
                      "", "</details>", ""]
    salida = RAIZ / "modulos" / modulo / "CATALOGO.md"
    salida.write_text(chr(10).join(L), encoding="utf-8", newline=chr(10))
    print(f"{salida.relative_to(RAIZ)}: {total} indicadores")


if __name__ == "__main__":
    generar(sys.argv[1] if len(sys.argv) > 1 else "evals")
