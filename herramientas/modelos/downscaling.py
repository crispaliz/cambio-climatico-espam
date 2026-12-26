"""Downscaling y corrección de sesgo en las medias (Práctica 3, paso 4: IA3_04).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados.

Versiones del clima de una provincia que se comparan
----------------------------------------------------
* CMIP6 sin ajustar  : los 12 modelos de `cmip6.py` (release `cmip6-v1`).
* CMIP6 corregido    : corrección de medias mes a mes (escalamiento lineal; Teutschbein y Seibert, 2012), con ERA5 o con
                       la estación, calculada en 1981–1994 y verificada en 1995–2014 (`corregir`).
* NEX-GDDP-CMIP6     : los mismos 12 modelos ya corregidos y llevados a 0,25° por la NASA (Thrasher et al., 2022).
* CORDEX Sudamérica  : modelos regionales (SAM-44, ~50 km) forzados por modelos de CMIP5. Sus corridas históricas
                       terminan en 2005: se comparan en 1986–2005 con la observación de ESE periodo.

Datos preparados (`datos/downscaling/`, uno o dos archivos por provincia, CSV con «;» y coma decimal)
------------------------------------------------------------------------------------------------------
``versiones_<provincia>.csv``   producto; modelo; periodo; mes; tas_C; pr_mm_mes  (climatologías de 12 meses)
``observacion_<provincia>.csv`` fecha; ERA5, CORe, estación elegida y media de las estaciones INAMHI (mensual, 1981–2014)
``estaciones.json``             estación elegida en cada provincia y sus años con dato
``productos.csv``               modelos de cada producto, con su versión y las celdas usadas por provincia
Los genera `preparar_downscaling.py` (docente).
"""
from __future__ import annotations

import json
import pathlib

import numpy as np
import pandas as pd

from herramientas.modelos import evaluacion as ev

CALIBRACION = (1981, 1994)     # con estos años se calcula la corrección
VERIFICACION = ev.PERIODO      # (1995, 2014): con estos se comprueba; la calibración no los usa
PERIODO_CORDEX = (1986, 2005)  # las corridas históricas de CORDEX (CMIP5) terminan en 2005
MINIMO_CALIBRACION = 10        # años con dato que se piden para calcular la corrección
CARPETA = pathlib.Path("datos") / "downscaling"
FACTOR_ALTO = 5.0              # un factor mayor avisa que el modelo casi no llueve ese mes


def _leer(ruta, **kw) -> pd.DataFrame:
    return pd.read_csv(ruta, sep=";", decimal=",", encoding="utf-8-sig", **kw)


# ------------------------------------------------------------------ corrección de medias
def correccion(modelo: pd.Series, referencia: pd.Series, variable: str, calibracion=CALIBRACION,
               minimo_anios: int = MINIMO_CALIBRACION) -> pd.Series:
    """Corrección de cada mes (12 valores), calculada solo con los años de `calibracion`.

    temperatura   : Δ(mes) = T referencia − T modelo   (se suma)
    precipitación : f(mes) = P referencia / P modelo   (se multiplica: así la lluvia nunca queda negativa)
    """
    m = ev.climatologia(modelo, calibracion, minimo_anios)
    o = ev.climatologia(referencia, calibracion, minimo_anios)
    if variable == "temperatura":
        return o - m
    if variable == "precipitación":
        return o / m.where(m > 0)
    raise ValueError("variable debe ser «temperatura» o «precipitación»")


def aplicar(clim: pd.Series, corr: pd.Series, variable: str) -> pd.Series:
    """Aplica la corrección a una climatología de 12 meses.

    Da lo mismo que corregir la serie mes por mes y promediar después, porque cada mes recibe siempre la misma corrección."""
    return clim + corr if variable == "temperatura" else clim * corr


def corregir(tabla: pd.DataFrame, referencia: pd.Series, variable: str, calibracion=CALIBRACION,
             verificacion=VERIFICACION) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Corrige todos los modelos de `tabla` (fecha × modelo). Devuelve (climatologías corregidas, correcciones), 12 × modelo."""
    corr = pd.DataFrame({m: correccion(tabla[m], referencia, variable, calibracion) for m in tabla})
    clim = pd.DataFrame({m: ev.climatologia(tabla[m], verificacion) for m in tabla})
    return pd.DataFrame({m: aplicar(clim[m], corr[m], variable) for m in tabla}), corr


def factor_unico(serie: pd.Series, referencia: pd.Series, calibracion=CALIBRACION, verificacion=VERIFICACION) -> pd.Series:
    """Climatología corregida con UN solo factor para todo el año: arregla el total, no los meses (r no cambia)."""
    m = ev.climatologia(serie, calibracion, MINIMO_CALIBRACION).mean()
    o = ev.climatologia(referencia, calibracion, MINIMO_CALIBRACION).mean()
    return ev.climatologia(serie, verificacion) * (o / m)


# ------------------------------------------------------------------ lectura de los datos preparados
def leer_versiones(repo_dir, slug: str) -> dict:
    """{producto: (temperatura 12 × modelo, precipitación 12 × modelo)}; un producto sin datos no aparece."""
    d = _leer(pathlib.Path(repo_dir) / CARPETA / f"versiones_{slug}.csv")
    out = {}
    for prod, g in d.groupby("producto"):
        t = g.pivot(index="mes", columns="modelo", values="tas_C")
        p = g.pivot(index="mes", columns="modelo", values="pr_mm_mes")
        out[prod] = (t, p)
    return out


def leer_observacion(repo_dir, slug: str) -> tuple[pd.DataFrame, dict]:
    """Series mensuales de ERA5, CORe y la estación elegida (copia del curso), y la ficha de la estación."""
    base = pathlib.Path(repo_dir) / CARPETA
    obs = _leer(base / f"observacion_{slug}.csv", parse_dates=["fecha"], index_col="fecha")
    ficha = json.loads((base / "estaciones.json").read_text(encoding="utf-8")).get(slug, {})
    return obs, ficha


def leer_productos(repo_dir) -> pd.DataFrame:
    return _leer(pathlib.Path(repo_dir) / CARPETA / "productos.csv")


# ------------------------------------------------------------------ comparación
def fila(clim_t, obs_t, clim_p, obs_p, core_p=None, core_t=None, red_p=None) -> dict:
    """Una fila de la tabla de versiones: el conjunto (promedio mes a mes de sus modelos) frente a la observación."""
    out = {"N": int(max(clim_t.shape[1], clim_p.shape[1]))}
    mt = ev.metricas(clim_t.mean(axis=1), obs_t)
    mp = ev.metricas(clim_p.mean(axis=1), obs_p, relativa=True)
    out |= {"T media (°C)": mt["media_mod"], "Sesgo T (°C)": mt["sesgo"], "RMSE T (°C)": mt["rmse"],
            "Lluvia media (mm/mes)": mp["media_mod"], "Sesgo lluvia (mm/mes)": mp["sesgo"], "Sesgo lluvia (%)": mp["sesgo_pct"],
            "RMSE lluvia (mm/mes)": mp["rmse"], "r ciclo lluvia": mp["r"]}
    if core_t is not None:
        out["Sesgo T, ref. CORe (°C)"] = ev.metricas(clim_t.mean(axis=1), core_t)["sesgo"]
    if core_p is not None:
        out["RMSE lluvia, ref. CORe"] = ev.metricas(clim_p.mean(axis=1), core_p)["rmse"]
    if red_p is not None:
        out["Sesgo lluvia, ref. estaciones (%)"] = ev.metricas(clim_p.mean(axis=1), red_p, relativa=True)["sesgo_pct"]
    return out


def cambio_por_mes(cruda: pd.Series, version: pd.Series, obs: pd.Series, tolerancia: float) -> pd.DataFrame:
    """Mes a mes: error de la versión sin ajustar, error de la otra versión y si mejora, empeora o queda igual.

    «Igual»: el tamaño del error cambia menos que `tolerancia`."""
    a, b = cruda - obs, version - obs
    dif = b.abs() - a.abs()
    que = np.where(dif < -tolerancia, "mejora", np.where(dif > tolerancia, "empeora", "igual"))
    return pd.DataFrame({"Observación": obs, "Error sin ajustar": a, "Error de la versión": b, "Resultado": que})
