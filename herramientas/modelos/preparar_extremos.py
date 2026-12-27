"""Prepara `datos/extremos/` para el cuaderno RD3_03 (docente; el estudiante no lo ejecuta).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados.

Uso, desde la raíz del repositorio:  python -m herramientas.modelos.preparar_extremos <etapa> <carpeta_de_trabajo>
  obs      lluvia diaria 1981–2014 de ERA5 y CORe (release `datos-v2`), de la estación elegida y de las estaciones del INAMHI
  nex      NEX-GDDP-CMIP6, lluvia diaria 1995–2014 (S3 público de la NASA; unos 240 archivos)
  cordex   lee <carpeta>/cordex_sam44_diario_ecuador_1986_2005.npz, que crea `bajar_cordex_diario.py`
Requiere numpy, pandas, xarray, h5py, cftime y shapely. Cada etapa escribe sus archivos en `datos/extremos/`.
"""
from __future__ import annotations

import contextlib
import gzip
import io
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd

from herramientas import limites
from herramientas.modelos import cmip6, evaluacion as ev, extremos_sesgo as xs

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SALIDA = RAIZ / xs.CARPETA
CORDEX_RECORTE = "cordex_sam44_diario_ecuador_1986_2005.npz"
COBERTURA_MINIMA = 0.95      # fracción del área de la provincia que deben cubrir las celdas de CORDEX
NEX_URL = "https://nex-gddp-cmip6.s3.us-west-2.amazonaws.com/"
NEX_MIEMBRO = {"CESM2": "r4i1p1f1"}      # NEX-GDDP no usa r1i1p1f1 en CESM2; los demás miembros son los de cmip6.MODELOS


def provincias() -> dict:
    return {limites.slug(n): n for n in limites.cargar("provincias")["nombre"] if "elimit" not in n}


def _bajar(url: str) -> bytes:
    for k in range(4):
        try:
            return urllib.request.urlopen(url, timeout=180).read()
        except Exception as err:
            ultimo = err
    raise RuntimeError(f"No se pudo bajar {url}: {ultimo}")


def _guardar(df: pd.DataFrame, nombre: str):
    """CSV del curso («;», coma decimal), comprimido; sin fecha interna, para que git no lo vea cambiado sin motivo."""
    SALIDA.mkdir(parents=True, exist_ok=True)
    txt = df.rename_axis("fecha").to_csv(sep=";", decimal=",", float_format="%.2f", date_format="%Y-%m-%d")
    (SALIDA / nombre).write_bytes(gzip.compress(("\ufeff" + txt).encode("utf-8"), 9, mtime=0))


def fechas(anio, mes, dia, por_anio) -> list:
    """Fechas normales a partir de las de cualquier calendario. En el de 360 días, los días se reparten en todo el año
    (quedan 5 o 6 días sin dato), como hace `cmip6.py`."""
    out = []
    for a, m, d, n in zip(anio, mes, dia, por_anio):
        if n == 360:
            largo = 366 if a % 4 == 0 else 365
            out.append(pd.Timestamp(int(a), 1, 1) + pd.Timedelta(days=int(np.round(((m - 1) * 30 + d) * largo / 360)) - 1))
        else:
            out.append(pd.Timestamp(int(a), int(m), int(d)))
    return out


def _media(d, w) -> np.ndarray:
    ok = (w > 0) & ~np.isnan(d[0])
    return (d[:, ok].astype("f8") * w[ok]).sum(axis=1) / w[ok].sum() if ok.any() else np.full(len(d), np.nan)


# ------------------------------------------------------------------ observación
def lluvia_estaciones(nombre: str) -> tuple[pd.Series | None, int]:
    """Lluvia diaria media de la provincia con todas sus estaciones del INAMHI, 1981–2014, y cuántas son.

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
        if len(d) == 12418 and d.notnull().all():
            series[(r.lat, r.lon)] = d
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


def _obs_zona(tarea) -> tuple:
    import xarray as xr

    from herramientas.reanalisis import core

    trabajo, nombre = tarea
    z = limites.zona(nombre)
    s, col = z["slug"], {}
    for f, c, res in (("era5", "ERA5", 0.25), ("core", "CORe", core.RESOLUCION)):
        r = trabajo / "rel" / f"{f}_diario_{s}.nc"
        if not r.exists():
            r.write_bytes(_bajar(f"https://github.com/{cmip6.REPO}/releases/download/datos-v2/{r.name}"))
        with xr.open_dataset(r) as ds:
            ds = ds[["pr"]].sortby("lat").sortby("lon").load()
        n, o, so, e = limites.recuadro(z["geom"], resolucion=res, margen_celdas=1)
        ds = ds.sel(lat=slice(so, n), lon=slice(o, e))
        x = limites.promedio_ponderado(ds["pr"], limites.fracciones(z["geom"], ds["lat"], ds["lon"], res)).to_series()
        x.index = pd.DatetimeIndex(x.index).normalize()
        col[c] = x
    media, n_est = lluvia_estaciones(nombre)
    col["estaciones"] = pd.Series(dtype=float) if media is None else media
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        est, men, dia, _ = ev.estacion(z, RAIZ, "")
    col["estacion"] = pd.Series(dtype=float) if dia is None else dia
    d = pd.DataFrame({k: v.reindex(pd.date_range("1981-01-01", "2014-12-31")) for k, v in col.items()}).astype(float)
    _guardar(d, f"observacion_diaria_{s}.csv.gz")
    m = re.search(r"Estación elegida: .*\((\S+\.csv)\)", buf.getvalue())
    return s, {"nombre": est, "archivo": m and m[1], "estaciones_inamhi": n_est,
               "anios_calibracion": xs.anios_completos(d["estacion"], xs.CALIBRACION),
               "anios_verificacion": xs.anios_completos(d["estacion"], xs.VERIFICACION)}


def obs(trabajo):
    from concurrent.futures import ProcessPoolExecutor

    (trabajo / "rel").mkdir(parents=True, exist_ok=True)
    fichas = {}
    with ProcessPoolExecutor(4) as ex:
        for s, f in ex.map(_obs_zona, [(trabajo, n) for n in provincias().values()]):
            fichas[s] = f
            print(s, f, flush=True)
    (SALIDA / "estaciones.json").write_text(json.dumps(dict(sorted(fichas.items())), ensure_ascii=False, indent=1), encoding="utf-8")


# ------------------------------------------------------------------ NEX-GDDP-CMIP6
def _nex_modelo(tarea) -> tuple:
    import cftime
    import h5py

    trabajo, modelo = tarea
    geoms = {s: limites.zona(n)["geom"] for s, n in provincias().items()}
    pref = f"NEX-GDDP-CMIP6/{modelo}/historical/{NEX_MIEMBRO.get(modelo, cmip6.MODELOS[modelo]['miembro'])}/pr/"
    claves = {}
    for clave in re.findall(r"<Key>([^<]+)</Key>", _bajar(f"{NEX_URL}?list-type=2&prefix={urllib.parse.quote(pref)}&max-keys=1000").decode()):
        m = re.search(r"_(\d{4})(?:_v([\d.]+))?\.nc$", clave)
        if m and xs.VERIFICACION[0] <= int(m[1]) <= xs.VERIFICACION[1]:
            claves[int(m[1])] = max(claves.get(int(m[1]), (0.0, "")), (float(m[2] or 1.0), clave))     # la versión más reciente
    partes, pesos = [], None
    for a, (_, clave) in sorted(claves.items()):
        npz = trabajo / "nex" / f"pr_{modelo}_{a}.npz"      # recorte del Ecuador de cada año
        if not npz.exists():
            with h5py.File(io.BytesIO(_bajar(NEX_URL + clave))) as h:
                lat, lon, t = h["lat"][:], h["lon"][:], h["time"]
                (a0, a1), (o0, o1) = cmip6.RECUADRO_ECUADOR["lat"], cmip6.RECUADRO_ECUADOR["lon"]
                i, j = np.where((lat >= a0) & (lat <= a1))[0], np.where((lon >= o0) & (lon <= o1))[0]
                d = h["pr"][:, i[0]:i[-1] + 1, j[0]:j[-1] + 1].astype("f4")
                d[d > 1e19] = np.nan
                txt = lambda x: x.decode() if isinstance(x, bytes) else str(x)
                np.savez_compressed(npz, d=d, lat=lat[i], lon=lon[j], time=t[:], units=txt(t.attrs["units"]), cal=txt(t.attrs["calendar"]))
        z = np.load(npz)
        if pesos is None:
            pesos = {s: np.asarray(cmip6.pesos(g, z["lat"], z["lon"]).values) for s, g in geoms.items()}
        f = cftime.num2date(z["time"], str(z["units"]), str(z["cal"]))
        idx = fechas([x.year for x in f], [x.month for x in f], [x.day for x in f], [len(f)] * len(f))
        partes.append(pd.DataFrame({s: _media(z["d"], w) * 86400 for s, w in pesos.items()}, index=idx))
    return modelo, pd.concat(partes).reindex(pd.date_range("1995-01-01", "2014-12-31"))


def nex(trabajo):
    from concurrent.futures import ProcessPoolExecutor

    (trabajo / "nex").mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        r = dict(ex.map(_nex_modelo, [(trabajo, m) for m in cmip6.MODELOS]))
    for s in provincias():
        _guardar(pd.DataFrame({m: x[s] for m, x in r.items()}), f"nex_diario_{s}.csv.gz")
    print("NEX-GDDP:", {m: int(x["manabi"].notnull().sum()) for m, x in r.items()}, "días con dato")


# ------------------------------------------------------------------ CORDEX SAM-44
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
    return shapely.area(shapely.intersection(geom, shapely.polygons(an))) * 111.32 ** 2 * np.cos(np.deg2rad(lat))


def cordex(trabajo):
    z = np.load(trabajo / CORDEX_RECORTE)
    geoms = {s: limites.zona(n)["geom"] for s, n in provincias().items()}
    filas = {s: {} for s in geoms}
    for k in sorted({tuple(x.split("|")[:4]) for x in z.files}):
        pr, ymd, lat, lon = (z["|".join((*k, n))] for n in ("pr", "ymd", "lat", "lon"))
        a = ymd // 10000
        cuenta = dict(zip(*np.unique(a, return_counts=True)))
        idx = fechas(a, ymd // 100 % 100, ymd % 100, [cuenta[x] for x in a])
        for s, g in geoms.items():
            w = pesos_curvilineos(g, lat.astype("f8"), lon.astype("f8"))
            cubierto = w.sum() / (g.area * 111.32 ** 2 * np.cos(np.deg2rad(g.centroid.y)))
            if cubierto < COBERTURA_MINIMA:      # Galápagos: el dominio termina cerca de 91° O y deja fuera Isabela y Fernandina
                print(f"  {s}: CORDEX solo cubre el {100 * cubierto:.0f} % de la provincia; no se usa")
                continue
            x = pd.Series(_media(pr, w), index=idx)
            filas[s][f"{k[0]} · {k[2]}"] = x.clip(lower=0).reindex(pd.date_range("1986-01-01", "2005-12-31"))
        print("CORDEX", k, set(cuenta.values()), flush=True)
    for s in (q for q in geoms if filas[q]):
        _guardar(pd.DataFrame(filas[s]), f"cordex_diario_{s}.csv.gz")


if __name__ == "__main__":
    {"obs": obs, "nex": nex, "cordex": cordex}[sys.argv[1]](pathlib.Path(sys.argv[2]).resolve())
