"""Corre RD3_03 en las 24 provincias y guarda los cuadernos ya ejecutados en `practica-3/RD3_03_salidas/` (docente).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados.

Uso, desde la raíz del repositorio:  python -m herramientas.modelos.salidas_rd3_03 <carpeta_de_trabajo> [provincia …]
Necesita nbformat, nbclient, ipykernel y pillow. Repítalo cada vez que cambien el cuaderno o `datos/extremos/`.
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

from herramientas.modelos.preparar_extremos import RAIZ, provincias

PRACTICA = RAIZ / "practicas" / "riesgos-desastres" / "practica-3"
CUADERNO, SALIDAS = PRACTICA / "RD3_03_downscaling_sesgo.ipynb", PRACTICA / "RD3_03_salidas"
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


def ejemplo(slug: str, base: pathlib.Path) -> tuple[str, str]:
    """Modelo y mes de la sección 6 en que un día lluvioso corriente y uno extremo necesitan correcciones más distintas."""
    import numpy as np

    from herramientas import limites
    from herramientas.modelos import cmip6, evaluacion as ev, extremos_sesgo as xs

    if slug == "santa_elena":
        return "CanESM5", "mar"          # el ejemplo resuelto de la guía
    obs, _ = xs.leer_observacion(RAIZ, slug)
    ref = obs["estaciones"] if obs["estaciones"].notnull().any() else obs["ERA5"]
    z = limites.zona(provincias()[slug])
    prd = cmip6.leer_ancho(cmip6.obtener(z, base / "CC_datos" / slug, diario=True)["cmip6_diario"])
    mejor = (0.0, "CanESM5", "mar")
    for m in prd:
        for k in range(1, 13):
            qm, qo = xs.curvas(prd[m], ref, k)
            if min(qm[90], qo[90]) < 3 or abs(qm[90] - qo[90]) < 0.15 * max(qm[-1], qo[-1]):
                continue                 # días casi secos, o una flecha que no se vería en la figura g2
            mejor = max(mejor, (abs(np.log((qo[90] / qm[90]) / (qo[-1] / qm[-1]))), m, ev.MESES[k - 1]))
    return mejor[1:]


def correr(slug: str, nombre: str, base: pathlib.Path) -> str:
    import nbformat
    from nbclient import NotebookClient

    nb = nbformat.read(CUADERNO, 4)
    modelo, mes = ejemplo(slug, base)
    for c in nb.cells:
        if c.cell_type == "code" and "PROVINCIA = \"" in c.source:
            c.source = re.sub(r'PROVINCIA = "[^"]*"', f'PROVINCIA = "{nombre}"', c.source, count=1)
            c.source = c.source.replace('"Nombre Apellido"', '"Salida del curso"').replace('f"{INTEGRANTE_1} y {INTEGRANTE_2}"', "INTEGRANTE_1")
        if c.cell_type == "code" and "MODELO_EJEMPLO = \"" in c.source:
            c.source = re.sub(r'MODELO_EJEMPLO = "[^"]*"', f'MODELO_EJEMPLO = "{modelo}"', c.source, count=1)
            c.source = re.sub(r'MES_EJEMPLO = "[^"]*"', f'MES_EJEMPLO = "{mes}"', c.source, count=1)
    NotebookClient(nb, timeout=300, kernel_name="python3").execute()
    for c in nb.cells:
        c.get("metadata", {}).pop("execution", None)
        for o in c.get("outputs", []):
            if "text" in o:
                o["text"] = o["text"].replace(str(base), DRIVE)
            if "image/png" in o.get("data", {}):
                o["data"]["image/png"] = _ligera(o["data"]["image/png"])
    c0 = nb.cells[0]
    c0.source = (f"> **Salida ya corrida · {nombre}.** Se lee sin ejecutar nada. Usa tres modelos elegidos por el curso (sección 4.1), "
                 "que pueden no ser los de su sección 3.6: compruébelo antes de citar las filas «elegidos». Si no coinciden, "
                 "use la tabla D de la sección 8 (los 12 modelos en cada versión) o ejecute [el cuaderno](../RD3_03_downscaling_sesgo.ipynb) con los suyos.\n\n"
                 + c0.source.replace("](guia_RD3_03.md)", "](../guia_RD3_03.md)").replace("](RD3_03_salidas/README.md)", "](README.md)"))
    nbformat.write(nb, SALIDAS / f"{slug}.ipynb")
    return slug


def indice(base: pathlib.Path):
    filas = []
    for s, n in sorted(provincias().items()):
        r = base / "CC_Riesgos" / "practica-3" / s
        leer = lambda q: pd.read_csv(r / f"RD3_03_{q}_{s}.csv", sep=";", decimal=",", encoding="utf-8-sig", index_col=0)
        o, v = leer("observacion"), leer("versiones")
        j = "estaciones" if "estaciones" in o.index else "ERA5"
        v = v[~((v["Periodo"] != "1995–2014") & v.index.str.startswith("CMIP6"))]
        num = lambda x, f: re.sub(r"^[+-](0)$", r"\1", format(x, f)).replace("-", "−")
        obs = " / ".join(num(o.loc[k, "Rx1day"], ".0f") if k in o.index else "—" for k in ("ERA5", "CORe", "estaciones"))
        cel = []
        for q in ("CMIP6 sin ajustar · los 12", f"Corregido con {'las estaciones' if j == 'estaciones' else 'ERA5'} · los 12", "NEX-GDDP · los 12", "CORDEX"):
            f = v[v.index.str.startswith(q)]
            cel.append(f"{num(f[f'Rx1day: error según {j} (%)'].iloc[0], '+.0f')} % / {num(f[f'R95p: error según {j} (%)'].iloc[0], '+.0f')} %" if len(f) else "—")
        filas.append(f"| [{n}]({s}.ipynb) | {obs} | {j} | " + " | ".join(cel) + " |")
    (SALIDAS / "README.md").write_text("""# RD3_03 · Salidas ya corridas, una por provincia

El cuaderno [`RD3_03_downscaling_sesgo`](../RD3_03_downscaling_sesgo.ipynb) ya ejecutado en las 24 provincias. Haga clic en la suya: GitHub muestra las tablas y las figuras sin ejecutar nada. Léala con la [guía de RD3_03](../guia_RD3_03.md) al lado.

**Para qué sirven:** son la base del trabajo sumativo. No hace falta ejecutar el cuaderno, salvo que los modelos que eligieron en la sección 3.6 sean otros.

**Qué debe saber:** las filas «elegidos» usan los tres primeros de la línea base **C1** de `RD3_02` (Rx1day, R95p, CDD y El Niño, con pesos iguales); en Santa Elena, los de la decisión del ejemplo resuelto (criterio C2). Si su equipo eligió con otros pesos, sus modelos pueden ser otros. **Compruebe en la sección 4.1 de la salida si son los suyos.** Si no lo son, usen la **tabla D** de la sección 8, que trae los 12 modelos en cada versión.

**Si GitHub no muestra el cuaderno** («Unable to render»), recargue la página o ábralo en Colab: `https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_03_salidas/<provincia>.ipynb`. En Colab también se lee sin ejecutar.

## Resumen por provincia (los 12 modelos; 1995–2014, salvo CORDEX)

La segunda columna es el Rx1day observado, en mm, según ERA5, CORe y el promedio de las estaciones del INAMHI. Las cuatro últimas son el error del **Rx1day / R95p** frente al juez de la tercera columna. La de CORDEX usa sus 11 corridas y **otro periodo** (1986–2005): no se compara directamente con las demás. En Galápagos no hay CORDEX: su dominio termina cerca de 91° O y solo cubre el 37 % de las islas.

| Provincia | Rx1day: ERA5 / CORe / estaciones (mm) | Juez | CMIP6 sin ajustar | Corregido por cuantiles con ese juez | NEX-GDDP | CORDEX (1986–2005) |
|---|---|---|---|---|---|---|
""" + "\n".join(filas) + """

**Cómo leer la tabla.** +50 % quiere decir una vez y media lo observado; −50 %, la mitad. Un error cercano a 0 % en un promedio de 12 modelos puede esconder modelos que se compensan (unos muy arriba y otros muy abajo): mire los puntos de la figura `g5`. La versión corregida juega de local: se mide con la misma observación con que se corrigió (en otros años). La sección 8 del cuaderno la mide también con las otras.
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
