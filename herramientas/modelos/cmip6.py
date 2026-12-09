"""Salidas históricas de CMIP6 para una provincia del Ecuador (Práctica 3, pasos 2 y 3).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados.

De dónde salen los datos
------------------------
Los modelos se leen del archivo público de CMIP6 en Google Cloud (Pangeo, `gs://cmip6`, formato Zarr),
que es una copia del ESGF. Se lee solo el recuadro del Ecuador, así que un modelo tarda menos de un minuto.

Dos maneras de obtenerlos (igual que en los cuadernos de reanálisis):

* Opción B (por defecto): el release `cmip6-v1` del repositorio, con los archivos ya preparados por provincia.
* Opción A: extraer en el momento desde Pangeo con `extraer_zona` (si el release no está disponible).

Qué se guarda por provincia
---------------------------
``cmip6_mensual_<provincia>.csv``  fecha; modelo; tas_C (temperatura media del aire a 2 m, °C);
                                   pr_mm_mes (precipitación total del mes, mm)
``cmip6_diario_<provincia>.csv``   fecha; una columna por modelo con la precipitación diaria (mm/día)
``cmip6_nino34.csv``               fecha; una columna por modelo con la temperatura de superficie media de
                                   la región Niño 3.4 (5° S–5° N, 170°–120° O), en °C; es igual para todas las provincias
``cmip6_modelos.csv``              modelo; centro; país; miembro; resolución nominal; ECS; celdas usadas por provincia

Cómo se promedia la provincia
-----------------------------
Cada celda del modelo pesa según el área de la provincia que cubre (km² de intersección). Una celda de 100 km
que solo toca un borde de la provincia pesa poco; una que la cubre entera pesa mucho. En provincias pequeñas,
o en Galápagos, puede que una sola celda decida el valor: el archivo de modelos dice cuántas celdas se usaron.

Calendarios
-----------
Algunos modelos no tienen años bisiestos (calendario de 365 días) y UKESM1-0-LL usa meses de 30 días (360 días).
Para comparar con la observación, todas las series diarias se pasan al calendario normal; los días que el modelo
no tiene quedan vacíos (NaN). Son 1 día cada 4 años (365 días) o 5–6 días por año (360 días).
"""
from __future__ import annotations

import pathlib

import numpy as np
import pandas as pd

CATALOGO_URL = "https://storage.googleapis.com/cmip6/pangeo-cmip6.csv"
ANIOS = (1981, 2014)          # el histórico de CMIP6 termina en 2014
RECUADRO_ECUADOR = dict(lat=(-6.5, 3.0), lon=(267.0, 285.5))   # longitudes 0–360 (incluye Galápagos)
NINO34 = dict(lat=(-5.0, 5.0), lon=(190.0, 240.0))

# Modelos elegidos: los doce están en CMIP6 (histórico y SSP2-4.5), tienen lluvia diaria y también están en
# NEX-GDDP-CMIP6 (paso de downscaling). Cubren el rango de sensibilidad climática de CMIP6 (2,5 a 5,6 °C).
# ECS: sensibilidad climática de equilibrio, °C por duplicación del CO2 (Zelinka et al., 2020, GRL 47,
# e2019GL085782, tabla S1; redondeada a un decimal).
MODELOS = {
    "ACCESS-CM2":    dict(miembro="r1i1p1f1", ecs=4.7, pais="Australia"),
    "CanESM5":       dict(miembro="r1i1p1f1", ecs=5.6, pais="Canadá"),
    "CESM2":         dict(miembro="r1i1p1f1", ecs=5.2, pais="Estados Unidos"),
    "CNRM-CM6-1":    dict(miembro="r1i1p1f2", ecs=4.8, pais="Francia"),
    "EC-Earth3":     dict(miembro="r1i1p1f1", ecs=4.3, pais="Europa (consorcio)"),
    "GFDL-ESM4":     dict(miembro="r1i1p1f1", ecs=2.6, pais="Estados Unidos"),
    "IPSL-CM6A-LR":  dict(miembro="r1i1p1f1", ecs=4.6, pais="Francia"),
    "MIROC6":        dict(miembro="r1i1p1f1", ecs=2.6, pais="Japón"),
    "MPI-ESM1-2-HR": dict(miembro="r1i1p1f1", ecs=3.0, pais="Alemania"),
    "MRI-ESM2-0":    dict(miembro="r1i1p1f1", ecs=3.1, pais="Japón"),
    "NorESM2-MM":    dict(miembro="r1i1p1f1", ecs=2.5, pais="Noruega"),
    "UKESM1-0-LL":   dict(miembro="r1i1p1f2", ecs=5.3, pais="Reino Unido"),
}

_catalogo = None


def catalogo() -> pd.DataFrame:
    """Catálogo de Pangeo (una fila por modelo, experimento, miembro, tabla y variable)."""
    global _catalogo
    if _catalogo is None:
        _catalogo = pd.read_csv(CATALOGO_URL)
    return _catalogo


def abrir(modelo: str, tabla: str, variable: str, experimento: str = "historical"):
    """Abre un conjunto Zarr de Pangeo (lectura anónima, sin descargar todo)."""
    import xarray as xr

    c = catalogo()
    q = c[(c.source_id == modelo) & (c.experiment_id == experimento) & (c.table_id == tabla)
          & (c.variable_id == variable) & (c.member_id == MODELOS[modelo]["miembro"])]
    if q.empty:
        raise ValueError(f"{modelo}: no hay {tabla}/{variable} en {experimento}.")
    q = q.sort_values("version")
    ds = xr.open_zarr(q.zstore.iloc[-1], storage_options={"token": "anon"}, consolidated=True)
    if "lat" not in ds.coords:   # por si alguna malla usa otros nombres
        ds = ds.rename({"latitude": "lat", "longitude": "lon"})
    return ds


def _recorte(da, lat, lon):
    lat0, lat1 = lat
    lon0, lon1 = lon
    da = da.sortby("lat")
    return da.sel(lat=slice(lat0, lat1), lon=slice(lon0, lon1))


def _bordes(c):
    c = np.asarray(c, dtype=float)
    medios = (c[:-1] + c[1:]) / 2
    return np.concatenate([[c[0] - (medios[0] - c[0])], medios, [c[-1] + (c[-1] - medios[-1])]])


def pesos(geom, lat, lon):
    """Área (km²) de la provincia dentro de cada celda del modelo (malla regular o gaussiana).

    `geom` está en longitudes −180..180 y la malla en 0..360: se traslada la geometría 360°.
    """
    import shapely
    import xarray as xr
    from shapely import affinity

    g = affinity.translate(geom, xoff=360.0)
    shapely.prepare(g)
    blat, blon = _bordes(lat), _bordes(lon)
    lat0, lon0 = np.meshgrid(blat[:-1], blon[:-1], indexing="ij")
    lat1, lon1 = np.meshgrid(blat[1:], blon[1:], indexing="ij")
    cajas = shapely.box(lon0, lat0, lon1, lat1)
    grados2 = shapely.area(shapely.intersection(g, cajas))
    km2 = grados2 * 111.32 ** 2 * np.cos(np.deg2rad(np.asarray(lat)))[:, None]
    return xr.DataArray(km2, coords={"lat": lat, "lon": lon}, dims=("lat", "lon"), name="area_km2")


def promedio(da, w):
    return (da * w).sum(["lat", "lon"], skipna=False) / float(w.sum())


def _indice_mensual(da) -> pd.DatetimeIndex:
    """Primer día de cada mes, sin depender del calendario del modelo (365, 360 días…)."""
    return pd.to_datetime(pd.DataFrame({"year": da["time"].dt.year.values, "month": da["time"].dt.month.values, "day": 1}))


def _a_calendario_normal(da):
    cal = da["time"].dt.calendar if hasattr(da["time"].dt, "calendar") else "standard"
    if cal in ("standard", "gregorian", "proleptic_gregorian"):
        return da.convert_calendar("standard", use_cftime=False) if da["time"].dtype == object else da
    return da.convert_calendar("standard", align_on="year", missing=np.nan, use_cftime=False)


def _dias_mes(index: pd.DatetimeIndex) -> np.ndarray:
    return index.days_in_month.to_numpy()


def _ecuador(modelo, tabla, variable, anios=ANIOS):
    ds = abrir(modelo, tabla, variable)
    da = _ordenar_tiempo(_recorte(ds[variable], **RECUADRO_ECUADOR)).sel(time=slice(str(anios[0]), str(anios[1])))
    return da.load(), ds.attrs


def _ordenar_tiempo(da):
    """Algunos almacenes tienen fechas repetidas o desordenadas: se ordenan y se deja la primera de cada fecha."""
    _, i = np.unique(da["time"].values, return_index=True)
    return da.isel(time=np.sort(i)).sortby("time")


def extraer_zonas(modelo: str, zonas: dict, anios=ANIOS, diario: bool = True):
    """Extrae un modelo para varias zonas a la vez (lee el recuadro del Ecuador una sola vez).

    `zonas` = {slug: geometría}. Devuelve (mensual {slug: DataFrame}, diario {slug: Series}, info {slug: dict}, attrs).
    """
    tas, attrs = _ecuador(modelo, "Amon", "tas", anios)
    pr, _ = _ecuador(modelo, "Amon", "pr", anios)
    prd = _ecuador(modelo, "day", "pr", anios)[0] if diario else None
    mensual, diaria, info = {}, {}, {}
    for slug, geom in zonas.items():
        w = pesos(geom, tas["lat"].values, tas["lon"].values)
        wp = w if np.array_equal(pr["lat"].values, tas["lat"].values) else pesos(geom, pr["lat"].values, pr["lon"].values)
        t = pd.Series(promedio(tas, w).values - 273.15, index=_indice_mensual(tas))
        p = pd.Series(promedio(pr, wp).values, index=_indice_mensual(pr))
        idx = t.index
        df = pd.DataFrame({"tas_C": t.to_numpy()}, index=idx)
        # pr viene como tasa media (kg m-2 s-1 = mm/s): × 86 400 s × días del mes = mm en el mes
        df["pr_mm_mes"] = (p.reindex(idx).to_numpy() * 86400 * _dias_mes(idx))
        mensual[slug] = df
        info[slug] = dict(celdas=int((w > 0).sum()), area_cubierta_km2=round(float(w.sum()), 0))
        if prd is not None:
            wd = pesos(geom, prd["lat"].values, prd["lon"].values)
            s = _a_calendario_normal(promedio(prd, wd)).to_series() * 86400
            s.index = pd.DatetimeIndex(s.index).normalize()
            diaria[slug] = s
    return mensual, diaria, info, attrs


def nino34(modelo: str, anios=ANIOS) -> pd.Series:
    """Temperatura de superficie (ts) media de la región Niño 3.4, mensual, en °C.

    Se usa `ts` de la atmósfera (malla regular) en lugar de la del océano (`tos`, malla curvilínea):
    sobre el mar abierto las dos son prácticamente iguales.
    """
    ds = abrir(modelo, "Amon", "ts")
    da = _ordenar_tiempo(_recorte(ds["ts"], **NINO34)).sel(time=slice(str(anios[0]), str(anios[1]))).load()
    peso = np.cos(np.deg2rad(da["lat"]))
    return pd.Series(da.weighted(peso).mean(["lat", "lon"]).values - 273.15, index=_indice_mensual(da))


# ------------------------------------------------------------------ guardar (CSV con «;» y coma decimal)
def _csv(df: pd.DataFrame, ruta) -> pathlib.Path:
    ruta = pathlib.Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(ruta, sep=";", decimal=",", encoding="utf-8-sig", float_format="%.3f")
    return ruta


def leer_csv(ruta, **kw) -> pd.DataFrame:
    return pd.read_csv(ruta, sep=";", decimal=",", encoding="utf-8-sig", **kw)


def preparar(carpeta, zonas: dict, modelos=None, anios=ANIOS, diario: bool = True, aviso=print):
    """Genera los archivos de todas las zonas (lo usa el docente para el release y la opción A del cuaderno)."""
    carpeta = pathlib.Path(carpeta)
    modelos = modelos or list(MODELOS)
    mens = {s: [] for s in zonas}
    dia = {s: {} for s in zonas}
    filas, nino = [], {}
    for m in modelos:
        aviso(f"{m}: leyendo tas, pr y lluvia diaria…")
        mensual, diaria, info, attrs = extraer_zonas(m, zonas, anios, diario)
        for s in zonas:
            d = mensual[s].copy()
            d.insert(0, "modelo", m)
            mens[s].append(d)
            if diario:
                dia[s][m] = diaria[s]
            filas.append(dict(zona=s, modelo=m, centro=attrs.get("institution_id", ""),
                              pais=MODELOS[m]["pais"], miembro=MODELOS[m]["miembro"],
                              resolucion_nominal=attrs.get("nominal_resolution", ""),
                              ecs_C=MODELOS[m]["ecs"], **info[s]))
        aviso(f"{m}: Niño 3.4…")
        nino[m] = nino34(m, anios)
    rutas = []
    for s in zonas:
        rutas.append(_csv(pd.concat(mens[s]).rename_axis("fecha"), carpeta / f"cmip6_mensual_{s}.csv"))
        if diario:
            rutas.append(_csv(pd.DataFrame(dia[s]).rename_axis("fecha"), carpeta / f"cmip6_diario_{s}.csv"))
    rutas.append(_csv(pd.DataFrame(nino).rename_axis("fecha"), carpeta / "cmip6_nino34.csv"))
    tabla = pd.DataFrame(filas)
    tabla.to_csv(carpeta / "cmip6_modelos.csv", sep=";", decimal=",", encoding="utf-8-sig", index=False)
    rutas.append(carpeta / "cmip6_modelos.csv")
    return rutas


# ------------------------------------------------------------------ para los cuadernos
ETIQUETA = "cmip6-v1"
REPO = "crispaliz/cambio-climatico-espam"


def _url(archivo: str) -> str:
    return f"https://github.com/{REPO}/releases/download/{ETIQUETA}/{archivo}"


def archivos(slug: str, diario: bool) -> list[str]:
    a = [f"cmip6_mensual_{slug}.csv", "cmip6_nino34.csv", "cmip6_modelos.csv"]
    return a + ([f"cmip6_diario_{slug}.csv"] if diario else [])


def obtener(zona: dict, carpeta, diario: bool = False, aviso=print) -> dict:
    """Deja en `carpeta` los archivos CMIP6 de la zona y devuelve sus rutas.

    1) Si ya están en la carpeta (de una ejecución anterior), los usa.
    2) Si no, los trae del release `cmip6-v1` del curso (opción B, segundos).
    3) Si el release no responde, los extrae de Pangeo para esta zona (opción A, unos 3 a 10 minutos).
    """
    import shutil
    import tempfile
    import urllib.request

    carpeta = pathlib.Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    s = zona["slug"]
    faltan = [a for a in archivos(s, diario) if not (carpeta / a).exists()]
    if not faltan:
        aviso("Archivos CMIP6 ya presentes en su carpeta: no se descargan de nuevo.")
    else:
        local = __import__("os").environ.get("CC_CMIP6_LOCAL")
        try:
            for a in faltan:
                tmp = pathlib.Path(tempfile.gettempdir()) / a
                if local:
                    shutil.copy(pathlib.Path(local) / a, tmp)
                else:
                    urllib.request.urlretrieve(_url(a), tmp)
                shutil.copy(tmp, carpeta / a)
            aviso(f"Opción B: {len(faltan)} archivo(s) traídos del release {ETIQUETA}.")
        except Exception as err:
            aviso(f"El release {ETIQUETA} no respondió ({err}).\nOpción A: extraigo los 12 modelos desde Pangeo; "
                  "tarda de 3 a 10 minutos. No cierre la pestaña.")
            tmpdir = pathlib.Path(tempfile.mkdtemp())
            preparar(tmpdir, {s: zona["geom"]}, diario=diario, aviso=aviso)
            for a in archivos(s, diario):
                shutil.copy(tmpdir / a, carpeta / a)
    return {a.split(f"_{s}")[0].replace(".csv", ""): carpeta / a for a in archivos(s, diario)}


def leer_mensual(ruta) -> pd.DataFrame:
    """Devuelve dos tablas anchas (fecha × modelo): temperatura (°C) y precipitación (mm/mes)."""
    d = leer_csv(ruta, parse_dates=["fecha"])
    tas = d.pivot(index="fecha", columns="modelo", values="tas_C")
    pr = d.pivot(index="fecha", columns="modelo", values="pr_mm_mes")
    return tas, pr


def leer_ancho(ruta) -> pd.DataFrame:
    return leer_csv(ruta, parse_dates=["fecha"], index_col="fecha")


def leer_modelos(ruta, slug: str) -> pd.DataFrame:
    t = leer_csv(ruta)
    return t[t["zona"] == slug].drop(columns="zona").set_index("modelo")
