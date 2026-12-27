"""(Docente) Prepara `datos/downscaling/` para el paso 4 de la práctica 3 (IA3_04).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados.

Uso, desde la raíz del repositorio:

    python -m herramientas.modelos.preparar_downscaling nex      <trabajo>   # NEX-GDDP-CMIP6: ~100 GB de lectura, ~20 min
    python -m herramientas.modelos.preparar_downscaling cordex   <trabajo>   # CORDEX SAM-44 desde ESGF
    python -m herramientas.modelos.preparar_downscaling obs      <trabajo>   # ERA5, CORe y estación elegida
    python -m herramientas.modelos.preparar_downscaling tablas   <trabajo>   # escribe datos/downscaling/

`<trabajo>` es una carpeta fuera del repositorio con los archivos intermedios. Cada etapa sigue donde quedó.

Cómo se calcula
---------------
* NEX-GDDP-CMIP6: archivos diarios anuales del bucket público de la NASA en AWS (la versión más reciente de cada año).
  Se guarda el recuadro del Ecuador, se promedia por mes y por provincia (área de la provincia en cada celda) y se saca
  la climatología 1995–2014. Las celdas sin dato (océano) no cuentan en el promedio.
* CORDEX SAM-44: archivos mensuales de ESGF en su malla original (polo rotado o proyectada). Cada celda se dibuja como un
  polígono y pesa según el área de la provincia que cubre. Climatología 1986–2005.
* Observación: las mismas series de CR02 (release `datos-v2`), la estación que elige `evaluacion.estacion` y la lluvia media
  de TODAS las estaciones del INAMHI de la provincia (polígonos de Thiessen), como tercera referencia, medida en tierra.
"""
from __future__ import annotations

import io
import json
import os
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd

from herramientas import limites
from herramientas.modelos import cmip6, downscaling as dw, evaluacion as ev

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SALIDA = RAIZ / dw.CARPETA
COBERTURA_MINIMA = 0.95      # fracción del área de la provincia que deben cubrir las celdas de CORDEX
CORDEX_RECORTE = "cordex_sam44_ecuador_1986_2005.npz"   # climatologías en la malla original, recorte del Ecuador
NEX_URL = "https://nex-gddp-cmip6.s3.us-west-2.amazonaws.com/"
NEX_MIEMBRO = {"CESM2": "r4i1p1f1"}      # NEX-GDDP no usa r1i1p1f1 en CESM2; los demás miembros son los de cmip6.MODELOS
ESGF = ("https://esgf-data.dkrz.de/esg-search/search", "https://esgf-node.ornl.gov/esgf-1-5-bridge")   # buscadores, en orden


def provincias() -> dict:
    g = limites.cargar("provincias")
    return {limites.slug(n): n for n in g["nombre"] if "elimit" not in n}


def _bajar(url: str, intentos: int = 4, espera: int = 180) -> bytes:
    for k in range(intentos):
        try:
            return urllib.request.urlopen(url, timeout=espera).read()
        except Exception as err:
            ultimo = err
            time.sleep(3 * (k + 1))
    raise RuntimeError(f"No se pudo bajar {url}: {ultimo}")


# ------------------------------------------------------------------ NEX-GDDP-CMIP6
def _nex_lista(modelo: str, variable: str) -> dict:
    """{año: clave del archivo más reciente}."""
    miembro = NEX_MIEMBRO.get(modelo, cmip6.MODELOS[modelo]["miembro"])
    pref = f"NEX-GDDP-CMIP6/{modelo}/historical/{miembro}/{variable}/"
    xml = _bajar(f"{NEX_URL}?list-type=2&prefix={urllib.parse.quote(pref)}&max-keys=1000").decode()
    out = {}
    for clave in re.findall(r"<Key>([^<]+)</Key>", xml):
        m = re.search(r"_(\d{4})(?:_v([\d.]+))?\.nc$", clave)
        if m and dw.VERIFICACION[0] <= int(m[1]) <= dw.VERIFICACION[1]:
            v = float(m[2] or 1.0)
            if int(m[1]) not in out or v > out[int(m[1])][0]:
                out[int(m[1])] = (v, clave)
    return {a: c for a, (_, c) in out.items()}


def _nex_anio(tarea) -> str:
    clave, salida = tarea
    import h5py

    if os.path.exists(salida):
        return salida
    with h5py.File(io.BytesIO(_bajar(NEX_URL + clave))) as h:
        v = clave.split("/")[-1].split("_")[0]
        lat, lon = h["lat"][:], h["lon"][:]
        (a0, a1), (o0, o1) = cmip6.RECUADRO_ECUADOR["lat"], cmip6.RECUADRO_ECUADOR["lon"]
        i, j = np.where((lat >= a0) & (lat <= a1))[0], np.where((lon >= o0) & (lon <= o1))[0]
        d = h[v][:, i[0]:i[-1] + 1, j[0]:j[-1] + 1].astype("f4")
        d[d > 1e19] = np.nan
        txt = lambda x: x.decode() if isinstance(x, bytes) else str(x)
        t = h["time"]
        np.savez_compressed(salida + ".tmp.npz", d=d, lat=lat[i], lon=lon[j], time=t[:], units=txt(t.attrs["units"]),
                            cal=txt(t.attrs["calendar"]), src=clave)
    os.rename(salida + ".tmp.npz", salida)
    return salida


def nex(trabajo: pathlib.Path):
    from concurrent.futures import ProcessPoolExecutor

    (trabajo / "nex").mkdir(parents=True, exist_ok=True)
    tareas = [(c, str(trabajo / "nex" / f"{v}_{m}_{a}.npz")) for m in cmip6.MODELOS for v in ("tas", "pr")
              for a, c in _nex_lista(m, v).items()]
    with ProcessPoolExecutor(12) as ex:
        for n, _ in enumerate(ex.map(_nex_anio, tareas), 1):
            if n % 20 == 0:
                print(f"{n} de {len(tareas)}", flush=True)


def _nex_clim(trabajo, modelo, variable) -> tuple:
    """Climatología mensual 1995–2014 en la malla (12 × lat × lon): media de los 20 promedios de cada mes."""
    import cftime

    suma, versiones = np.zeros(0), set()
    anios = range(dw.VERIFICACION[0], dw.VERIFICACION[1] + 1)
    for a in anios:
        z = np.load(trabajo / "nex" / f"{variable}_{modelo}_{a}.npz")
        mes = np.array([f.month for f in cftime.num2date(z["time"], str(z["units"]), str(z["cal"]))])
        m = np.stack([z["d"][mes == k].mean(axis=0, dtype="f8") for k in range(1, 13)])
        if variable == "pr":    # kg m-2 s-1 → mm en el mes (días del calendario normal, como en cmip6.py)
            dias = np.array([pd.Period(f"{a}-{k:02d}").days_in_month for k in range(1, 13)])
            m = m * 86400 * dias[:, None, None]
        suma = m if not suma.size else suma + m
        w = re.search(r"_v([\d.]+)\.nc$", str(z["src"]))
        versiones.add("v" + (w[1] if w else "1.0"))
    c = suma / len(anios)
    return (c - 273.15 if variable == "tas" else c), z["lat"], z["lon"], "/".join(sorted(versiones))


# ------------------------------------------------------------------ CORDEX SAM-44
def _cordex_catalogo(variable: str) -> list[dict]:
    q = dict(project="CORDEX", domain="SAM-44", experiment="historical", time_frequency="mon", variable=variable,
             type="File", latest="true", format="application/solr+json", limit=1000)
    for base in ESGF:
        try:
            docs = json.loads(_bajar(base + "?" + urllib.parse.urlencode(q), 2, 60))["response"]["docs"]
            print(base, variable, len(docs), sorted({d["data_node"] for d in docs}), flush=True)
            if docs:
                return docs
        except Exception as err:
            print("⚠", base, err, flush=True)
    raise RuntimeError("Ningún buscador de ESGF respondió.")


def _cordex_archivo(tarea) -> str:
    """Baja un archivo probando cada nodo que lo tiene (original y réplicas)."""
    f, urls, destino = tarea
    if destino.exists():
        return f"ya estaba {f}"
    for u in urls:
        try:
            b = _bajar(u, 2, 300)
            if b[:3] in (b"CDF", b"\x89HD"):
                destino.write_bytes(b)
                return f"ok {f} ({len(b) / 1e6:.0f} MB) {u.split('/')[2]}"
            print("⚠ no es NetCDF (¿pide usuario?):", u, flush=True)
        except RuntimeError as err:
            print("⚠", err, flush=True)
    return f"FALTA {f}"


def cordex(trabajo: pathlib.Path):
    """Baja los archivos mensuales que tocan 1986–2005 (tas y pr) de cada corrida SAM-44 y guarda el recorte del Ecuador."""
    from concurrent.futures import ThreadPoolExecutor

    carpeta = trabajo / "cordex"
    carpeta.mkdir(parents=True, exist_ok=True)
    urls = {}
    for v in ("tas", "pr"):
        for doc in _cordex_catalogo(v):
            f = doc["title"]
            m = re.search(r"_(\d{4})\d{2}-(\d{4})\d{2}\.nc$", f)
            if m and int(m[2]) >= dw.PERIODO_CORDEX[0] and int(m[1]) <= dw.PERIODO_CORDEX[1]:
                urls.setdefault(f, []).extend(u.split("|")[0].replace("http://", "https://") for u in doc["url"] if u.endswith("HTTPServer"))
    print(len(urls), "archivos", flush=True)
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(_cordex_archivo, [(f, u, carpeta / f) for f, u in sorted(urls.items())]):
            print(r, flush=True)
    recorte = {}
    for k, x in _cordex_corridas(trabajo).items():
        for v in ("tas", "pr"):
            c, la, lo = _cordex_clim(x[v], v)
            if c is None:
                print("⚠ faltan meses:", k, v, flush=True)
                break
            for n, a in (("clim", c), ("lat", la), ("lon", lo)):
                recorte["|".join((*k, v, n))] = a.astype("f4")
    SALIDA.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(SALIDA / CORDEX_RECORTE, **recorte)
    print("Corridas completas:", sorted({k.rsplit("|", 2)[0] for k in recorte}))


def _esquinas(c):
    """Esquinas (n+1 × m+1) de una malla curvilínea a partir de los centros."""
    e = np.pad(c, 1, mode="edge").astype(float)
    e[0], e[-1] = 2 * e[1] - e[2], 2 * e[-2] - e[-3]
    e[:, 0], e[:, -1] = 2 * e[:, 1] - e[:, 2], 2 * e[:, -2] - e[:, -3]
    return (e[:-1, :-1] + e[1:, :-1] + e[:-1, 1:] + e[1:, 1:]) / 4


def pesos_curvilineos(geom, lat, lon) -> np.ndarray:
    """Área (km²) de la provincia en cada celda de una malla curvilínea (lat, lon en 2-D, longitudes −180..180)."""
    import shapely

    la, lo = _esquinas(lat), _esquinas(lon)
    an = np.stack([np.stack([lo[:-1, :-1], la[:-1, :-1]], -1), np.stack([lo[:-1, 1:], la[:-1, 1:]], -1),
                   np.stack([lo[1:, 1:], la[1:, 1:]], -1), np.stack([lo[1:, :-1], la[1:, :-1]], -1)], axis=-2)
    celdas = shapely.polygons(an)
    shapely.prepare(geom)
    return shapely.area(shapely.intersection(geom, celdas)) * 111.32 ** 2 * np.cos(np.deg2rad(lat))


def _cordex_corridas(trabajo) -> dict:
    out = {}
    for f in sorted((trabajo / "cordex").glob("*.nc")):
        v, dom, gcm, exp, miembro, rcm, ver, *_ = f.stem.split("_")
        out.setdefault((gcm, miembro, rcm, ver), {}).setdefault(v, []).append(f)
    return {k: x for k, x in out.items() if {"tas", "pr"} <= set(x)}


def _cordex_clim(archivos, variable) -> tuple:
    """(climatología 1986–2005 en el recorte del Ecuador, lat, lon); None si faltan meses."""
    import xarray as xr

    partes = []
    for f in archivos:
        with xr.open_dataset(f, decode_times=xr.coders.CFDatetimeCoder(use_cftime=True)) as ds:
            la, lo = ds["lat"].values, (ds["lon"].values + 180) % 360 - 180
            i, j = np.where((la > -7) & (la < 3.5) & (lo > -94) & (lo < -73))
            corte = (slice(i.min(), i.max() + 1), slice(j.min(), j.max() + 1))
            da = ds[variable].squeeze(drop=True)
            anio, mes = da["time"].dt.year.values, da["time"].dt.month.values
            ok = (anio >= dw.PERIODO_CORDEX[0]) & (anio <= dw.PERIODO_CORDEX[1])
            partes.append((anio[ok], mes[ok], da.values[ok][(slice(None), *corte)]))
            la, lo = la[corte], lo[corte]
    anio, mes, d = (np.concatenate([p[k] for p in partes]) for k in range(3))
    _, u = np.unique(anio * 100 + mes, return_index=True)       # archivos que se solapan
    anio, mes, d = anio[u], mes[u], d[u].astype("f8")
    if len(anio) != 12 * (dw.PERIODO_CORDEX[1] - dw.PERIODO_CORDEX[0] + 1):
        return None, None, None
    if variable == "pr":
        dias = np.array([pd.Period(f"{a}-{m:02d}").days_in_month for a, m in zip(anio, mes)])
        d = d * 86400 * dias[:, None, None]
    else:
        d = d - 273.15
    return np.stack([d[mes == k].mean(axis=0) for k in range(1, 13)]), la, lo


# ------------------------------------------------------------------ observación
def lluvia_estaciones(nombre: str) -> tuple[pd.Series | None, int]:
    """Lluvia mensual (mm) media de la provincia con todas sus estaciones del INAMHI, 1981–2014, y cuántas son.

    Thiessen: la provincia se cubre con puntos cada 0,02°, cada punto toma la estación más cercana (de la provincia) y el
    peso de una estación es la fracción de puntos que le tocan. Se excluyen las de coordenadas por revisar."""
    import shapely

    from herramientas.estaciones import catalogo

    c = pd.read_csv(RAIZ / catalogo.CARPETA / catalogo.INDICE)
    c = c[c["archivo"].str.startswith("inamhi/") & (c["provincia"] == nombre) & ~c["coordenadas_revisar"].astype(bool)]
    series = {}
    for r in c.itertuples():
        d = pd.read_csv(catalogo._local(r.archivo, RAIZ), usecols=["fecha", "precip"], parse_dates=["fecha"], index_col="fecha")["precip"]
        d = d.loc["1981":"2014"]
        m = d.resample("MS").sum(min_count=28)
        if m.notnull().all() and len(m) == 408:
            series[(r.lat, r.lon)] = m
    if not series:
        return None, 0
    g = limites.zona(nombre)["geom"]
    x0, y0, x1, y1 = g.bounds
    X, Y = np.meshgrid(np.arange(x0, x1, 0.02), np.arange(y0, y1, 0.02))
    dentro = shapely.contains_xy(g, X, Y)
    X, Y = X[dentro], Y[dentro]
    est = np.array(list(series))
    cerca = ((X[:, None] - est[:, 1]) ** 2 + (Y[:, None] - est[:, 0]) ** 2).argmin(axis=1)
    peso = np.bincount(cerca, minlength=len(est)) / len(cerca)
    return (pd.DataFrame({i: m for i, m in enumerate(series.values())}) * peso).sum(axis=1), len(est)


def _obs_zona(tarea):
    import contextlib

    import xarray as xr

    from herramientas.reanalisis import core

    trabajo, nombre = tarea
    z = limites.zona(nombre)
    s = z["slug"]
    if (trabajo / "obs" / f"{s}.csv").exists():
        return s
    partes = []
    for f, col, res in (("era5", "ERA5", 0.25), ("core", "CORe", core.RESOLUCION)):
        r = trabajo / "rel" / f"{f}_mensual_{s}.nc"
        if not r.exists():
            r.write_bytes(_bajar(f"https://github.com/{cmip6.REPO}/releases/download/datos-v2/{r.name}"))
        with xr.open_dataset(r) as ds:
            ds = ds.sortby("lat").sortby("lon").load()
        n, o, so, e = limites.recuadro(z["geom"], resolucion=res, margen_celdas=1)
        ds = ds.sel(lat=slice(so, n), lon=slice(o, e))
        fr = limites.fracciones(z["geom"], ds["lat"], ds["lon"], res)
        p = pd.DataFrame({v: limites.promedio_ponderado(ds[v], fr).to_series() for v in ("tmed", "pr")})
        p.index = p.index.to_period("M").to_timestamp()
        partes.append(p.add_prefix(col + "_"))
    d = pd.concat(partes, axis=1)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        est, men, _, aviso = ev.estacion(z, RAIZ, "")
    d["EST_tmed"] = np.nan if men is None else men["tmed"].reindex(d.index)
    d["EST_precip"] = np.nan if men is None else men["precip"].reindex(d.index)
    ruta = re.search(r"Estación elegida: .*\((\S+\.csv)\)", buf.getvalue())
    media, n_est = lluvia_estaciones(nombre)
    d["INAMHI_pr"] = np.nan if media is None else media.reindex(d.index)
    ficha = {"nombre": est, "archivo": ruta[1] if ruta else None, "aviso": aviso, "estaciones_inamhi": n_est}
    (trabajo / "obs" / f"{s}.json").write_text(json.dumps(ficha, ensure_ascii=False), encoding="utf-8")
    d.rename_axis("fecha").loc["1981":"2014"].to_csv(trabajo / "obs" / f"{s}.csv")
    return s


def obs(trabajo: pathlib.Path):
    from concurrent.futures import ProcessPoolExecutor

    for c in ("obs", "rel"):
        (trabajo / c).mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        for s in ex.map(_obs_zona, [(trabajo, n) for n in provincias().values()]):
            print(s, flush=True)


# ------------------------------------------------------------------ tablas finales
def _csv(df, nombre, dec):
    df.to_csv(SALIDA / nombre, sep=";", decimal=",", encoding="utf-8-sig", index=False, float_format=f"%.{dec}f")


def tablas(trabajo: pathlib.Path):
    SALIDA.mkdir(parents=True, exist_ok=True)
    zonas = {s: limites.zona(n)["geom"] for s, n in provincias().items()}
    filas, prod = {s: [] for s in zonas}, []

    def agregar(producto, modelo, periodo, ct, cp, wt, wp, s):
        def media(c, w):
            ok = (w > 0) & ~np.isnan(c[0])
            return np.full(12, np.nan) if not ok.any() else (c[:, ok] * w[ok]).sum(axis=1) / w[ok].sum(), int(ok.sum()), float(w[ok].sum())
        t, n, area = media(ct, wt)
        p, _, _ = media(cp, wp)
        filas[s].append(pd.DataFrame({"producto": producto, "modelo": modelo, "periodo": f"{periodo[0]}-{periodo[1]}",
                                      "mes": range(1, 13), "tas_C": t, "pr_mm_mes": p}))
        return n, area

    for m in cmip6.MODELOS:
        ct, lat, lon, vt = _nex_clim(trabajo, m, "tas")
        cp, _, _, vp = _nex_clim(trabajo, m, "pr")
        for s, g in zonas.items():
            w = cmip6.pesos(g, lat, lon).values
            n, area = agregar("NEX-GDDP", m, dw.VERIFICACION, ct, cp, w, w, s)
            prod.append(dict(producto="NEX-GDDP", modelo=m, provincia=s, version=f"tas {vt}; pr {vp}",
                             miembro=NEX_MIEMBRO.get(m, cmip6.MODELOS[m]["miembro"]), celdas=n, area_cubierta_pct=round(100 * area / w.sum())))
        print("NEX", m, flush=True)
    corridas = []
    if (SALIDA / CORDEX_RECORTE).exists():
        z = np.load(SALIDA / CORDEX_RECORTE)
        corridas = sorted({tuple(k.split("|")[:4]) for k in z.files if f"{k.rsplit('|', 2)[0]}|pr|clim" in z.files})
    else:
        print(f"AVISO: falta {CORDEX_RECORTE} (etapa «cordex»). Las tablas salen sin CORDEX y el cuaderno lo avisa.")
    for gcm, miembro, rcm, ver in corridas:
        (ct, la, lo), (cp, la2, lo2) = ([z["|".join((gcm, miembro, rcm, ver, v, n))].astype("f8") for n in ("clim", "lat", "lon")]
                                        for v in ("tas", "pr"))
        nombre = f"{gcm} · {rcm}"
        for s, g in zonas.items():
            wt, wp = pesos_curvilineos(g, la, lo), pesos_curvilineos(g, la2, lo2)
            cubierto = wt.sum() / (g.area * 111.32 ** 2 * np.cos(np.deg2rad(g.centroid.y)))
            if cubierto < COBERTURA_MINIMA:      # Galápagos: el dominio termina cerca de 91° O y deja fuera Isabela y Fernandina
                print(f"  {s}: CORDEX solo cubre el {100 * cubierto:.0f} % de la provincia; no se usa")
                continue
            n, area = agregar("CORDEX", nombre, dw.PERIODO_CORDEX, ct, cp, wt, wp, s)
            prod.append(dict(producto="CORDEX", modelo=nombre, provincia=s, version=ver, miembro=miembro, celdas=n,
                             area_cubierta_pct=round(100 * area / max(wt.sum(), 1e-9))))
        print("CORDEX", nombre, flush=True)
    fichas = {}
    for s in zonas:
        _csv(pd.concat(filas[s]), f"versiones_{s}.csv", 3)
        _csv(pd.read_csv(trabajo / "obs" / f"{s}.csv"), f"observacion_{s}.csv", 3)
        fichas[s] = json.loads((trabajo / "obs" / f"{s}.json").read_text(encoding="utf-8"))
    (SALIDA / "estaciones.json").write_text(json.dumps(fichas, ensure_ascii=False, indent=1), encoding="utf-8")
    _csv(pd.DataFrame(prod), "productos.csv", 1)


if __name__ == "__main__":
    {"nex": nex, "cordex": cordex, "obs": obs, "tablas": tablas}[sys.argv[1]](pathlib.Path(sys.argv[2]))
