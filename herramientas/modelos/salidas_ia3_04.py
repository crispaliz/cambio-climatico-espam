"""Corre IA3_04 en las 24 provincias y guarda los cuadernos ya ejecutados en `practica-3/IA3_04_salidas/` (docente).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados.

Uso, desde la raíz del repositorio:  python -m herramientas.modelos.salidas_ia3_04 <carpeta_de_trabajo> [provincia …]
Necesita nbformat, nbclient, ipykernel y pillow. Repítalo cada vez que cambien el cuaderno o `datos/downscaling/`.
"""
from __future__ import annotations

import base64
import io
import os
import pathlib
import re
import sys
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

from herramientas.modelos.preparar_downscaling import RAIZ, provincias

PRACTICA = RAIZ / "practicas" / "ambiental" / "practica-3"
CUADERNO, SALIDAS = PRACTICA / "IA3_04_downscaling_sesgo.ipynb", PRACTICA / "IA3_04_salidas"
DRIVE = "/content/drive/MyDrive"      # en las salidas se muestra la ruta que ve el estudiante en Colab


def _ligera(png: str) -> str:
    """La misma figura con una paleta de 256 colores y 1100 píxeles de ancho como máximo."""
    from PIL import Image

    im = Image.open(io.BytesIO(base64.b64decode(png))).convert("RGB")
    if im.width > 1100:
        im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.quantize(256).save(b, "PNG", optimize=True)
    return base64.b64encode(b.getvalue()).decode()


def correr(slug: str, nombre: str, base: pathlib.Path) -> str:
    import nbformat
    from nbclient import NotebookClient

    nb = nbformat.read(CUADERNO, 4)
    for c in nb.cells:
        if c.cell_type == "code" and "PROVINCIA = \"" in c.source:
            c.source = re.sub(r'PROVINCIA = "[^"]*"', f'PROVINCIA = "{nombre}"', c.source, count=1)
            c.source = c.source.replace('"Nombre Apellido"', '"Salida del curso"')
    NotebookClient(nb, timeout=300, kernel_name="python3").execute()
    for c in nb.cells:
        c.get("metadata", {}).pop("execution", None)
        for o in c.get("outputs", []):
            if "text" in o:
                o["text"] = o["text"].replace(str(base), DRIVE)
            if "image/png" in o.get("data", {}):
                o["data"]["image/png"] = _ligera(o["data"]["image/png"])
    c0 = nb.cells[0]
    c0.source = (f"> **Salida ya corrida · {nombre}.** Se lee sin ejecutar nada. Usa los tres primeros modelos del ranking del curso, "
                 "que pueden no ser los suyos. Para trabajar con los suyos, ejecute "
                 "[el cuaderno](../IA3_04_downscaling_sesgo.ipynb).\n\n"
                 + c0.source.replace("](guia_IA3_04.md)", "](../guia_IA3_04.md)").replace("](IA3_04_salidas/README.md)", "](README.md)"))
    nbformat.write(nb, SALIDAS / f"{slug}.ipynb")
    return slug


def indice(base: pathlib.Path):
    filas = []
    for s, n in sorted(provincias().items()):
        r = base / "CC_Ambiental" / "practica-3" / s
        v = pd.read_csv(r / f"IA3_04_versiones_{s}.csv", sep=";", decimal=",", encoding="utf-8-sig")
        x = v[v["Versión"].str.startswith("CORDEX")]
        v = v[(v["Periodo"] == "1995–2014") & v["Versión"].str.contains("elegidos")].set_index("Versión")
        o = pd.read_csv(RAIZ / "datos" / "downscaling" / f"observacion_{s}.csv", sep=";", decimal=",", encoding="utf-8-sig",
                        parse_dates=["fecha"], index_col="fecha").loc["1995":"2014"].mean()
        num = lambda x, f: "—" if pd.isna(x) else re.sub(r"^[+-](0(\.0)?)$", r"\1", format(x, f)).replace(".", ",").replace("-", "−")
        cel = [f"{num(v.loc[i, 'Sesgo T (°C)'], '+.1f')} °C / {num(v.loc[i, 'Sesgo lluvia (%)'], '+.0f')} %" for i in v.index]
        cel += [f"{num(x['Sesgo T (°C)'].iloc[0], '+.1f')} °C / {num(x['Sesgo lluvia (%)'].iloc[0], '+.0f')} %" if len(x) else "—"]
        filas.append(f"| [{n}]({s}.ipynb) | {num(o.ERA5_pr, '.0f')} / {num(o.CORe_pr, '.0f')} / {num(o.INAMHI_pr, '.0f')} | " + " | ".join(cel) + " |")
    (SALIDAS / "README.md").write_text("""# IA3_04 · Salidas ya corridas, una por provincia

El cuaderno [`IA3_04_downscaling_sesgo`](../IA3_04_downscaling_sesgo.ipynb) ya ejecutado en las 24 provincias. Haga clic en la suya: GitHub muestra las tablas y las figuras sin ejecutar nada. Léalas con la [guía de IA3_04](../guia_IA3_04.md).

**Para qué sirven:** para leer e interpretar si no tiene internet estable o si Colab falla. Para llevarla en el teléfono o el computador, ábrala y use el botón de descarga.

**Qué debe saber:** las filas «elegidos» usan los tres primeros modelos del ranking del curso (temperatura y lluvia). Si en la sección 3.5 eligió otros, ejecute el cuaderno: esas filas cambian. Las filas «los 12» son iguales para todos.

## Resumen por provincia (1995–2014, salvo CORDEX)

La segunda columna es la lluvia observada en mm/mes según ERA5, CORe y el promedio de las estaciones del INAMHI. Las cuatro últimas son el sesgo de la temperatura y de la lluvia **frente a ERA5**: las de CMIP6 y NEX-GDDP, con los tres primeros modelos del ranking; la de CORDEX, con sus 11 corridas y en **otro periodo** (1986–2005), así que no se compara directamente con las demás.

| Provincia | Lluvia: ERA5 / CORe / estaciones | CMIP6 sin ajustar | CMIP6 corregido con ERA5 | NEX-GDDP | CORDEX (1986–2005) |
|---|---|---|---|---|---|
""" + "\n".join(filas) + """

**Cómo leer la tabla.** Donde la lluvia de ERA5 es mucho mayor que la de las estaciones, un sesgo cercano a 0 % frente a ERA5 **no** quiere decir que la lluvia sea correcta. Mire la sección 7.1 del cuaderno.
""", encoding="utf-8")


if __name__ == "__main__":
    trabajo = pathlib.Path(sys.argv[1]).resolve()
    trabajo.mkdir(parents=True, exist_ok=True)
    SALIDAS.mkdir(exist_ok=True)
    os.environ.update(CC_REPO=str(RAIZ), CC_BASE=str(trabajo), MPLBACKEND="module://matplotlib_inline.backend_inline")
    elegidas = {s: n for s, n in provincias().items() if s in sys.argv[2:] or len(sys.argv) == 2}
    with ThreadPoolExecutor(4) as ex:
        for s in ex.map(lambda x: correr(*x, trabajo), elegidas.items()):
            print(s, flush=True)
    if len(elegidas) == len(provincias()):
        indice(trabajo)
