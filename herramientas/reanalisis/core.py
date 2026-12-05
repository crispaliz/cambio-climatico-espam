"""CORe (NOAA/NCEP CPC, Conventional Observation Reanalysis): preparación de datos diarios para Ecuador.

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados.

Fuente: archivo oficial de CORe en NOAA Open Data Dissemination (Google Cloud, bucket `noaa-nws-ncep-core`),
en la resolución nativa de salida: malla gaussiana regular F128 (512 × 256, ~0,7°), GRIB2, media del
ensamble, 1950–presente. Archivos de flujos (flx) diarios y mensuales:
    https://storage.googleapis.com/noaa-nws-ncep-core/grib/day/flx/AAAA/MM/flx.AAAAMMDD.grb (+ .idx)
    https://storage.googleapis.com/noaa-nws-ncep-core/grib/month/flx/AAAA/flx.AAAAMM.grb (+ .idx)
Documentación: https://www.cpc.ncep.noaa.gov/products/CORe/archive.html y
https://storage.googleapis.com/noaa-nws-ncep-core/codes/get_core.txt. No requiere credenciales.

Antes (hasta nov. 2026) se usaban los archivos "CDAS look-alike" de CPC (CDAS_clone_temporary): CORe
re-interpolado a la malla T62 del reanálisis NCEP/NCAR R1 (192 × 94, ~1,9°), que CPC marca como temporal y
no operativo. La malla nativa tiene unas 7 veces más celdas sobre la misma área.

Día: el archivo diario de NOAA promedia las 8 salidas de 3 h de 00 a 21 UTC (análisis) y los pronósticos de
0–3 h de 00 a 24 UTC (lluvia, Tmax, Tmin). Es decir, día 00–24 UTC = 19:00–19:00 hora de Ecuador.

Optimización y cuidado del servidor:
  - De cada archivo diario (~11 MB, 105 campos) se piden solo los bytes de los 9 campos necesarios,
    agrupados en 4 rangos (~1,3 MB), según su propio inventario .idx (los desplazamientos cambian de un
    archivo a otro, porque la compresión GRIB2 varía).
  - Cada mensaje descargado se comprueba (marca GRIB, edición 2, largo y cierre 7777) y, al leerlo, se
    identifica por parámetro, nivel y tipo de estadístico, no por su posición.
  - Pocos hilos en paralelo (4 por defecto), reintentos con espera creciente y pausa breve entre
    solicitudes. Todo es reanudable.

Dos usos:
  - Opción A, diario (cada estudiante, `diario_zona`): 1 archivo por día, de él solo 9 campos (~1,3 MB).
    Para 1981–2024 son ~16 000 archivos, ~80 000 solicitudes pequeñas y ~21 GB transferidos (en el Drive
    queda solo el recorte de la zona): varias horas, reanudable por mes.
  - Opción A, solo mensual (`mensual_zona`): un archivo de promedios por mes, 7 campos (~1 MB): 528 archivos
    para 1981–2024, minutos. Tmax y Tmin mensuales son la media de las máximas y mínimas diarias de NOAA.
  - Opción B (docente, `preparar_diario`): el mismo diario para todo Ecuador, que luego se reparte por
    provincia y se publica en el release de datos.

Variables diarias: tmed, tmax, tmin (°C), pr (mm/día), hr (%), q (g/kg), ps (hPa), u10, v10, ws (m/s).
q es la humedad específica a 2 m del propio reanálisis, promediada en el día; hr se calcula con las medias
diarias de q, T y presión (aproximación: el archivo diario no trae la HR hora a hora).
`terreno` guarda la altura del terreno del modelo (HGT de superficie), para interpretar la presión.
"""
from __future__ import annotations

import datetime as dt
import pathlib
import random
import threading
import time
import urllib.error
import urllib.request

import numpy as np

from herramientas import variables as V

BASE = "https://storage.googleapis.com/noaa-nws-ncep-core/grib"
BASE_DIA = f"{BASE}/day/flx"
BASE_MES = f"{BASE}/month/flx"
BASE_6H = BASE_DIA      # nombre anterior, para copias viejas de los cuadernos
RESOLUCION = 0.703125   # paso en longitud de la malla gaussiana F128 (la latitud varía entre 0,700° y 0,703°)
MALLA = "gaussiana regular F128, 512 × 256 (~0,7°)"
DIA = "00–24 UTC (19:00–19:00 hora de Ecuador)"
RECUADRO_ECUADOR = [4.0, -96.0, -7.75, -72.75]  # N, O, S, E: todas las provincias con margen de sobra

# nombre interno -> (variable del .idx, nivel del .idx, texto que debe contener la columna de tiempo,
#                    (categoría, número, nivel, tipo de estadístico GRIB2) para reconocer el mensaje al leerlo)
# Tipo de estadístico (tabla 4.10): 0 = promedio, 2 = máximo, 3 = mínimo.
CAMPOS = {
    "ugrd": ("UGRD", "10 m above ground", "ave(anl)", (2, 2, 10, 0)),
    "vgrd": ("VGRD", "10 m above ground", "ave(anl)", (2, 3, 10, 0)),
    "wind": ("WIND", "10 m above ground", "ave(anl)", (2, 1, 10, 0)),
    "pres": ("PRES", "surface", "ave(anl)", (3, 0, 0, 0)),
    "spfh": ("SPFH", "2 m above ground", "ave(anl)", (1, 0, 2, 0)),
    "tmp": ("TMP", "2 m above ground", "ave(anl)", (0, 0, 2, 0)),
    "prate": ("PRATE", "surface", "ave(0-3 hour ave fcst)", (1, 7, 0, 0)),
    "tmin": ("TMP", "2 m above ground", "min(0-3 hour min fcst)", (0, 0, 2, 3)),
    "tmax": ("TMP", "2 m above ground", "max(0-3 hour max fcst)", (0, 0, 2, 2)),
}
# En los mensuales, Tmax y Tmin son "31@1 day ave(8@3 hour max(...))": la media de las máximas diarias.
CAMPOS_MES = dict(CAMPOS)
CAMPO_TERRENO = {"hgt": ("HGT", "surface", "ave(anl)", (3, 5, 0, 0))}
_CANDADO = threading.Lock()


def url_dia(fecha: dt.date) -> str:
    return f"{BASE_DIA}/{fecha:%Y}/{fecha:%m}/flx.{fecha:%Y%m%d}.grb"


def url_mes(anio: int, mes: int) -> str:
    """Archivo de promedios mensuales de flujos (verificado en el bucket de NODD, dic. 2026)."""
    return f"{BASE_MES}/{anio}/flx.{anio}{mes:02d}.grb"


# ------------------------------------------------------------------ inventario y descarga parcial
def leer_inventario(texto: str) -> list[dict]:
    """Interpreta un .idx de wgrib2: número, byte inicial y final, variable, nivel y tiempo."""
    regs = []
    for linea in texto.strip().splitlines():
        p = linea.split(":")
        regs.append({"n": int(p[0]), "ini": int(p[1]), "var": p[3], "nivel": p[4], "tiempo": p[5]})
    for a, b in zip(regs, regs[1:]):
        a["fin"] = b["ini"] - 1
    regs[-1]["fin"] = None
    return regs


def seleccion(regs: list[dict], campos=CAMPOS) -> list[dict]:
    """Un registro por campo pedido; error si falta alguno o si alguno es ambiguo."""
    sel = []
    for nombre, (var, nivel, tiempo, _) in campos.items():
        hall = [r for r in regs if r["var"] == var and r["nivel"] == nivel and tiempo in r["tiempo"]]
        if len(hall) != 1:
            raise ValueError(f"El inventario tiene {len(hall)} registros de {nombre} ({var}, {nivel}, {tiempo})")
        sel.append(dict(hall[0], nombre=nombre))
    return sorted(sel, key=lambda r: r["ini"])


def rangos(sel: list[dict], hueco_max: int = 160_000) -> list[tuple[int, int]]:
    """Agrupa los registros en rangos de bytes, uniendo los separados por menos de `hueco_max`.

    NODD acepta un solo rango por solicitud: cada rango es una solicitud. Con 160 kB se salta como mucho
    un campo intermedio y se ahorra una solicitud.
    """
    out = []
    for r in sel:
        if out and r["ini"] - out[-1][1] <= hueco_max:
            out[-1] = (out[-1][0], r["fin"])
        else:
            out.append((r["ini"], r["fin"]))
    return out


def _get(url: str, rango=None, intentos: int = 5, pausa: float = 0.2) -> tuple[bytes, int]:
    """GET con reintentos y espera creciente; respeta 429/503 del servidor."""
    for k in range(intentos):
        try:
            time.sleep(pausa * random.uniform(0.5, 1.5))
            req = urllib.request.Request(url, headers={"User-Agent": "cambio-climatico-espam (docencia ESPAM MFL)"})
            if rango:
                req.add_header("Range", f"bytes={rango[0]}-{'' if rango[1] is None else rango[1]}")
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read(), r.status
        except urllib.error.HTTPError as err:
            if err.code == 404 or k == intentos - 1:
                raise
            espera = int(err.headers.get("Retry-After", 0) or 0) or 5 * 2 ** k
        except Exception:
            if k == intentos - 1:
                raise
            espera = 5 * 2 ** k
        time.sleep(espera)


def _mensaje(trozo: bytes) -> bytes | None:
    """Devuelve el mensaje GRIB2 completo al inicio de `trozo`, o None si no lo es.

    Comprueba la marca 'GRIB', la edición 2 (octeto 8), que el largo total (octetos 9–16) quepa en el trozo
    y el cierre '7777'.
    """
    if len(trozo) < 16 or trozo[:4] != b"GRIB" or trozo[7] != 2:
        return None
    largo = int.from_bytes(trozo[8:16], "big")
    if largo > len(trozo) or trozo[largo - 4:largo] != b"7777":
        return None
    return trozo[:largo]


def extraer(url: str, f: pathlib.Path, campos=CAMPOS) -> pathlib.Path:
    """Guarda en `f` solo los mensajes GRIB2 de `campos`, pidiendo al servidor únicamente esos bytes."""
    f = pathlib.Path(f)
    f.parent.mkdir(parents=True, exist_ok=True)
    if f.exists() and f.stat().st_size > 0:
        return f
    for _ in range(2):  # si un trozo no es un mensaje válido (archivo reemplazado a mitad de camino), se repite
        texto, _e = _get(url.removesuffix(".grb") + ".idx")
        sel = seleccion(leer_inventario(texto.decode()), campos)
        piezas, ok = [], True
        for ini, fin in rangos(sel):
            datos, estado = _get(url, (ini, fin))
            if estado == 200:  # el servidor ignoró el rango: se recorta del archivo completo
                datos = datos[ini:] if fin is None else datos[ini:fin + 1]
            for r in (r for r in sel if ini <= r["ini"] and (fin is None or r["ini"] <= fin)):
                msj = _mensaje(datos[r["ini"] - ini:])
                if msj is None:
                    ok = False
                    break
                piezas.append(msj)
            if not ok:
                break
        if ok:
            parcial = f.with_suffix(".parcial")
            parcial.write_bytes(b"".join(piezas))
            parcial.rename(f)
            return f
    raise RuntimeError(f"No se pudieron extraer los campos de {url}")


def descargar_dia(fecha: dt.date, carpeta) -> pathlib.Path:
    """Descarga solo los campos de trabajo del archivo diario de NOAA."""
    return extraer(url_dia(fecha), pathlib.Path(carpeta) / f"core_{fecha:%Y%m%d}.grb2", CAMPOS)


# ------------------------------------------------------------------ lectura y agregación
def leer(ruta, campos=CAMPOS):
    """Lee los campos de un GRIB2 de CORe y devuelve un Dataset (lat, lon) con los nombres internos.

    Cada mensaje se reconoce por (categoría, número, nivel, tipo de estadístico). Usa eccodes directamente:
    un solo recorrido del archivo (cfgrib lo abriría una vez por campo, decenas de veces más lento).
    """
    import eccodes as ec
    import xarray as xr

    clave = {c[3]: nombre for nombre, c in campos.items()}
    vars_, lat, lon = {}, None, None
    with open(ruta, "rb") as fh:
        while (h := ec.codes_grib_new_from_file(fh)) is not None:
            try:
                k = (ec.codes_get(h, "parameterCategory"), ec.codes_get(h, "parameterNumber"),
                     ec.codes_get(h, "level"), ec.codes_get(h, "typeOfStatisticalProcessing", ktype=int))
                if ec.codes_get(h, "discipline") != 0 or k not in clave:
                    continue
                nj, ni = ec.codes_get(h, "Nj"), ec.codes_get(h, "Ni")
                if lat is None:
                    lat = np.sort(ec.codes_get_array(h, "distinctLatitudes"))
                    lon = ec.codes_get_array(h, "distinctLongitudes")
                v = ec.codes_get_values(h).reshape(nj, ni)
                if ec.codes_get(h, "jScansPositively") == 0:  # de norte a sur: se invierte
                    v = v[::-1]
                vars_[clave[k]] = (("lat", "lon"), v.astype("float32"))
            finally:
                ec.codes_release(h)
    faltan = set(campos) - set(vars_)
    if faltan:
        raise ValueError(f"{ruta}: faltan campos {sorted(faltan)}")
    return xr.Dataset(vars_, coords={"lat": lat, "lon": lon})


leer_6h = leer  # nombre anterior


def recortar(ds, recuadro=RECUADRO_ECUADOR):
    """Nombres lat/lon, longitudes en -180..180, latitudes crecientes y recorte al recuadro."""
    ren = {k: v for k, v in {"latitude": "lat", "longitude": "lon"}.items() if k in ds.dims or k in ds.coords}
    ds = ds.rename(ren)
    if float(ds["lon"].max()) > 180:
        ds = ds.assign_coords(lon=((ds["lon"] + 180) % 360) - 180)
    ds = ds.sortby("lon").sortby("lat")
    n, o, s, e = recuadro
    return ds.sel(lat=slice(s, n), lon=slice(o, e))


def a_variables(d, fecha, dias: int = 1):
    """Pasa los campos de NOAA (un día o un mes de promedios) a las variables de trabajo.

    `dias`: días del periodo, para pasar la tasa de lluvia a lámina (1 = mm/día; días del mes = mm/mes).
    """
    import pandas as pd

    t_c = d["tmp"] - 273.15
    p_hpa = d["pres"] / 100
    out = d[[]].copy()
    out["tmed"] = t_c
    out["tmax"] = d["tmax"] - 273.15
    out["tmin"] = d["tmin"] - 273.15
    out["pr"] = d["prate"] * 86400 * dias
    out["hr"] = V.hr_desde_especifica(d["spfh"], t_c, p_hpa)
    out["q"] = d["spfh"] * 1000
    out["ps"] = p_hpa
    out["u10"], out["v10"] = d["ugrd"], d["vgrd"]
    out["ws"] = d["wind"]  # media de las velocidades de cada 3 h (escalar)
    return V.anotar(out.expand_dims(time=[pd.Timestamp(fecha)]))


def dia(fecha: dt.date, carpeta_trabajo, recuadro=RECUADRO_ECUADOR, borrar_grib: bool = True):
    """Descarga, recorta y convierte un día."""
    f = descargar_dia(fecha, carpeta_trabajo)
    out = a_variables(recortar(leer(f), recuadro).load(), fecha)
    if borrar_grib:
        f.unlink(missing_ok=True)
    return out


def _mes(anio: int, mes: int, carpeta_grib, recuadro, ex):
    """Un mes diario: los hilos solo descargan; la lectura GRIB y la conversión van en serie."""
    import pandas as pd
    import xarray as xr

    fechas = [d.date() for d in pd.date_range(f"{anio}-{mes:02d}-01", periods=pd.Period(f"{anio}-{mes:02d}").days_in_month)]
    list(ex.map(lambda d: descargar_dia(d, carpeta_grib), fechas))
    return xr.concat([dia(d, carpeta_grib, recuadro) for d in fechas], "time")


def meses_diarios(anios, recuadro, carpeta_meses, hilos: int = 4, avance: bool = True, etiqueta: str = "CORe"):
    """Genera (reanudable) un NetCDF diario por mes para el recuadro y devuelve sus rutas en orden."""
    from concurrent.futures import ThreadPoolExecutor

    from herramientas.reanalisis.era5 import abre_bien

    carpeta_meses = pathlib.Path(carpeta_meses)
    carpeta_meses.mkdir(parents=True, exist_ok=True)
    grib = carpeta_meses / "_grib"
    meses = [(a, m) for a in anios for m in range(1, 13)]
    rutas, hechos, t0 = [], 0, time.time()
    with ThreadPoolExecutor(hilos) as ex:
        for k, (a, m) in enumerate(meses, 1):
            f = carpeta_meses / f"dn_{a}{m:02d}.nc"   # "dn": malla nativa (los "d_" viejos eran de ~1,9°)
            if f.exists() and not abre_bien(f):
                f.unlink()        # mes cortado por una desconexión: se rehace
            if not f.exists():
                ds = _mes(a, m, grib, recuadro, ex)
                ds.to_netcdf(f.with_suffix(".parcial"),
                             encoding={v: {"zlib": True, "complevel": 4, "dtype": "float32"} for v in ds.data_vars})
                f.with_suffix(".parcial").rename(f)
                hechos += 1
                if avance and (hechos in (1, 3) or k % 12 == 0 or k == len(meses) or len(meses) <= 12):
                    por_mes = (time.time() - t0) / hechos
                    print(f"  {etiqueta}: {k}/{len(meses)} meses · {por_mes / 60:.1f} min por mes · "
                          f"faltan ~{por_mes * (len(meses) - k) / 3600:.1f} h")
            rutas.append(f)
    return rutas


def juntar(rutas):
    """Une archivos NetCDF por tiempo, cargándolos en memoria y cerrándolos."""
    import xarray as xr

    partes = []
    for f in rutas:
        with xr.open_dataset(f) as ds:
            partes.append(ds.load())
    return xr.concat(partes, "time")


def _atributos(titulo: str, url: str, proceso: str) -> dict:
    return {"title": titulo, "source": f"NOAA/NCEP CPC, CORe, NODD, media del ensamble, flx (GRIB2, {MALLA})",
            "url": url, "day": DIA, "processing": f"herramientas/reanalisis/core.py: {proceso}"}


def diario_zona(area, anios, carpeta_datos, slug: str, hilos: int = 4, avance: bool = True) -> dict:
    """(Opción A) CORe DIARIO y mensual para el recuadro de la zona, desde los archivos diarios de NOAA.

    Para cada día se pide el inventario y solo los bytes de 9 campos (~1,3 MB) del archivo global.
    Se guarda un archivo por mes (reanudable) y se borran los GRIB. Devuelve {"diario": ruta, "mensual": ruta}.
    """
    from herramientas.reanalisis.era5 import guardar_nc

    carpeta_datos = pathlib.Path(carpeta_datos)
    rutas = meses_diarios(anios, area, carpeta_datos / "_dias_core", hilos, avance)
    ds = juntar(rutas)
    ds.attrs = _atributos(f"CORe diario, {slug}", BASE_DIA, "diario_zona")
    enc = {v: {"zlib": True, "complevel": 4, "dtype": "float32"} for v in ds.data_vars}
    f_d, f_m = carpeta_datos / f"core_diario_{slug}.nc", carpeta_datos / f"core_mensual_{slug}.nc"
    guardar_nc(ds, f_d, enc)
    guardar_nc(mensual_desde_diario(ds), f_m, enc)
    return {"diario": f_d, "mensual": f_m}


def preparar_diario(anios, carpeta_trabajo, carpeta_salida, hilos: int = 4, recuadro=RECUADRO_ECUADOR,
                    avance: bool = False) -> list[pathlib.Path]:
    """(Docente) Un NetCDF diario por año para Ecuador. Reanudable por mes."""
    carpeta_salida = pathlib.Path(carpeta_salida)
    carpeta_salida.mkdir(parents=True, exist_ok=True)
    salidas = []
    for a in anios:
        f = carpeta_salida / f"core_ecuador_diario_{a}.nc"
        if not f.exists():
            t0 = time.time()
            rutas = meses_diarios([a], recuadro, pathlib.Path(carpeta_trabajo) / "meses", hilos, avance=avance, etiqueta=f"CORe {a}")
            ds = juntar(rutas)
            ds.attrs = _atributos(f"CORe diario para Ecuador, {a}", BASE_DIA, "preparar_diario")
            ds.to_netcdf(f, encoding={v: {"zlib": True, "complevel": 4, "dtype": "float32"} for v in ds.data_vars})
            print(f"guardado {f.name} en {(time.time() - t0) / 60:.1f} min")
        salidas.append(f)
    return salidas


def mensual_desde_diario(ds, min_dias: int = 28):
    """Medias mensuales a partir de las diarias (pr en mm/mes)."""
    return V.mensual_desde_diario(ds, min_dias)


# ------------------------------------------------------------------ mensual por zona (opción A, estudiantes)
def mes_estandar(ds, anio: int, mes: int):
    """Un mes de promedios de NOAA (ya recortado) en las variables de trabajo (pr en mm/mes)."""
    import calendar

    out = a_variables(ds, dt.date(anio, mes, 1), calendar.monthrange(anio, mes)[1])
    out["pr"].attrs["units"] = "mm/mes"
    return out


def mensual_zona(area, anios, carpeta_datos, slug: str, hilos: int = 3, avance: bool = True) -> pathlib.Path:
    """(Estudiante) Promedios mensuales de CORe para el recuadro de su zona. Reanudable por mes.

    De cada archivo mensual global se piden solo los bytes de 9 campos (~1 MB). La humedad relativa
    se calcula con las medias mensuales de q, T y presión (aproximación).
    """
    from concurrent.futures import ThreadPoolExecutor

    from herramientas.reanalisis.era5 import guardar_nc

    carpeta_datos = pathlib.Path(carpeta_datos)
    tmp = carpeta_datos / "_meses_core"
    tmp.mkdir(parents=True, exist_ok=True)
    meses = [(a, m) for a in anios for m in range(1, 13)]

    def bajar(am):  # en hilos: solo la descarga (la lectura y escritura de NetCDF no admiten hilos)
        a, m = am
        nc = tmp / f"mn_{a}{m:02d}.nc"
        return am, nc, None if nc.exists() else extraer(url_mes(a, m), tmp / f"mn_{a}{m:02d}.grb2", CAMPOS_MES)

    hechos = []
    with ThreadPoolExecutor(hilos) as ex:
        for k, ((a, m), nc, g) in enumerate(ex.map(bajar, meses), 1):
            if g is not None:
                mes_estandar(recortar(leer(g, CAMPOS_MES), area).load(), a, m).to_netcdf(nc)
                g.unlink(missing_ok=True)
            hechos.append(nc)
            if avance and (k % 60 == 0 or k == len(meses)):
                print(f"  CORe: {k}/{len(meses)} meses")
    ds = juntar(hechos)
    ds.attrs = _atributos(f"CORe mensual, {slug}", BASE_MES, "mensual_zona")
    ds.attrs["day"] = "promedios mensuales de NOAA"
    f = carpeta_datos / f"core_mensual_{slug}.nc"
    guardar_nc(ds.load(), f, {v: {"zlib": True, "complevel": 4, "dtype": "float32"} for v in ds.data_vars})
    return f


# ------------------------------------------------------------------ terreno del modelo
def terreno(recuadro, destino, fecha: dt.date = dt.date(1981, 1, 1)) -> pathlib.Path:
    """Altura del terreno del modelo CORe (m) en el recuadro: HGT de superficie de un archivo diario."""
    destino = pathlib.Path(destino)
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    g = extraer(url_dia(fecha), destino.with_suffix(".grb2"), CAMPO_TERRENO)
    ds = recortar(leer(g, CAMPO_TERRENO), recuadro).load().rename(hgt="altura")
    ds["altura"].attrs.update({"units": "m", "long_name": "Altura del terreno del modelo CORe"})
    ds.attrs = _atributos("CORe, altura del terreno del modelo", BASE_DIA, "terreno")
    ds.to_netcdf(destino)
    g.unlink(missing_ok=True)
    return destino
