"""Downscaling y corrección de sesgo en los extremos de lluvia (Práctica 3, paso 4: RD3_03).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados.

Versiones de la lluvia diaria de una provincia que se comparan
--------------------------------------------------------------
* CMIP6 sin ajustar : los 12 modelos de `cmip6.py` (release `cmip6-v1`, archivo diario).
* CMIP6 corregido   : *quantile mapping* empírico (Gudmundsson et al., 2012), con las estaciones, con ERA5 o con una
                      estación, calculado en 1981–1994 y comprobado en 1995–2014 (`corregir`).
* NEX-GDDP-CMIP6    : los mismos 12 modelos ya corregidos y llevados a 0,25° por la NASA (Thrasher et al., 2022).
* CORDEX Sudamérica : modelos regionales (SAM-44, ~50 km) forzados por modelos de CMIP5; se comparan en 1986–2005.

Datos preparados (`datos/extremos/`, CSV comprimidos con «;» y coma decimal; lluvia en mm/día, media de la provincia)
--------------------------------------------------------------------------------------------------------------------
``observacion_diaria_<provincia>.csv.gz``  fecha; ERA5; CORe; estaciones (media de Thiessen del INAMHI); estacion (la elegida)
``nex_diario_<provincia>.csv.gz``          fecha; un modelo por columna, 1995–2014
``cordex_diario_<provincia>.csv.gz``       fecha; una corrida por columna, 1986–2005
``estaciones.json``                        estación elegida en cada provincia y sus años con dato
Los genera `preparar_extremos.py` (docente).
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
PERCENTILES = (np.arange(100) + 0.5) / 100      # 0,5 %, 1,5 % … 99,5 %
CARPETA = pathlib.Path("datos") / "extremos"
INDICES = ["Rx1day", "R95p"]


def _leer(ruta) -> pd.DataFrame:
    return pd.read_csv(ruta, sep=";", decimal=",", encoding="utf-8-sig", parse_dates=["fecha"], index_col="fecha")


def entre(s, periodo):
    """Los días de `s` dentro del periodo (años, los dos incluidos)."""
    return s[(s.index.year >= periodo[0]) & (s.index.year <= periodo[1])]


# ------------------------------------------------------------------ quantile mapping
def ventana(mes: int) -> list[int]:
    """El mes, el anterior y el siguiente: tres meses dan unos 1270 días de calibración en 14 años."""
    return [(mes - 2) % 12 + 1, mes, mes % 12 + 1]


def curvas(modelo: pd.Series, referencia: pd.Series, mes: int | None, calibracion=CALIBRACION) -> tuple:
    """Los 100 percentiles de la lluvia diaria del modelo y de la referencia en la calibración (mes None: todo el año)."""
    meses = list(range(1, 13)) if mes is None else ventana(mes)
    q = lambda s: np.quantile((lambda x: x[x.index.month.isin(meses)])(entre(s, calibracion).dropna()).to_numpy(), PERCENTILES)
    return q(modelo), q(referencia)


def trasladar(lluvia, qm, qo) -> np.ndarray:
    """Cambia cada valor por el que ocupa el mismo percentil en la referencia.

    Por encima del percentil 99,5 se usa la razón entre los dos percentiles 99,5 (así un día más fuerte que todos los de
    la calibración no queda recortado). Un día sin lluvia en el modelo se queda sin lluvia."""
    x = np.asarray(lluvia, dtype=float)
    y = np.interp(x, qm, qo)
    alto = x > qm[-1]
    y[alto] = x[alto] * (qo[-1] / max(qm[-1], 0.1))
    y[x <= 0] = 0.0
    y[np.isnan(x)] = np.nan
    return y


def cuantiles(modelo: pd.Series, referencia: pd.Series, por_mes: bool = True, calibracion=CALIBRACION) -> pd.Series:
    """Serie diaria corregida por *quantile mapping*: con una curva para cada mes, o con una sola para todo el año."""
    if not por_mes:
        return pd.Series(trasladar(modelo, *curvas(modelo, referencia, None, calibracion)), index=modelo.index)
    out = pd.Series(np.nan, index=modelo.index)
    for m in range(1, 13):
        v = modelo[modelo.index.month == m]
        out[v.index] = trasladar(v, *curvas(modelo, referencia, m, calibracion))
    return out


def factor_mensual(modelo: pd.Series, referencia: pd.Series, calibracion=CALIBRACION) -> pd.Series:
    """Serie diaria multiplicada por el factor de cada mes (media de la referencia ÷ media del modelo): corrige la media."""
    media = lambda s: entre(s, calibracion).groupby(lambda t: t.month).mean()
    f = media(referencia) / media(modelo).clip(lower=0.01)
    return modelo * f.reindex(modelo.index.month).to_numpy()


def corregir(tabla: pd.DataFrame, referencia: pd.Series, metodo=cuantiles, **kw) -> pd.DataFrame:
    """Aplica la corrección a todos los modelos (fecha × modelo)."""
    return pd.DataFrame({m: metodo(tabla[m], referencia, **kw) for m in tabla})


# ------------------------------------------------------------------ índices
def indices(s: pd.Series, periodo=VERIFICACION) -> dict:
    """Rx1day y R95p (los de RD3_02, `evaluacion.indices_extremos`), y lo que la corrección toca sin que se lo pidan:
    lluvia del año, días con lluvia (1 mm o más) y racha seca más larga (CDD). Promedios del periodo."""
    from herramientas.indices import extremos

    x = entre(s, periodo)
    t = extremos.precipitacion(x, base=periodo)
    lluviosos = x.dropna().ge(1).groupby(x.dropna().index.year).sum()
    return {"Rx1day": float(t["Rx1day"].mean()), "R95p": float(t["R95p"].mean()), "Lluvia anual": float(t["PRCPTOT"].mean()),
            "Días con lluvia": float(lluviosos.mean()), "CDD": float(t["CDD"].mean()), "P95": t.attrs["umbrales"]["P95_mm"]}


def tabla_indices(tabla: pd.DataFrame, periodo=VERIFICACION) -> pd.DataFrame:
    """Una fila por modelo (o por observación) y una columna por índice."""
    return pd.DataFrame({m: indices(tabla[m], periodo) for m in tabla}).T.astype(float)


def rx1day_por_anio(s: pd.Series) -> pd.Series:
    from herramientas.indices import extremos

    return extremos.precipitacion(s, base=VERIFICACION)["Rx1day"]


def dias_extremos_por_mes(s: pd.Series, periodo=VERIFICACION) -> pd.Series:
    """De cada 100 días extremos (sobre el P95 de los días con lluvia de la propia serie), cuántos caen en cada mes."""
    x = entre(s, periodo).dropna()
    e = x[x > x[x >= 1].quantile(0.95)]
    return 100 * e.groupby(e.index.month).size().reindex(range(1, 13), fill_value=0) / len(e)


# ------------------------------------------------------------------ lectura de los datos preparados
def leer_observacion(repo_dir, slug: str) -> tuple[pd.DataFrame, dict]:
    base = pathlib.Path(repo_dir) / CARPETA
    ficha = json.loads((base / "estaciones.json").read_text(encoding="utf-8")).get(slug, {})
    return _leer(base / f"observacion_diaria_{slug}.csv.gz"), ficha


def leer_version(repo_dir, producto: str, slug: str) -> pd.DataFrame | None:
    """`producto`: «nex» o «cordex». None si el archivo no está."""
    ruta = pathlib.Path(repo_dir) / CARPETA / f"{producto}_diario_{slug}.csv.gz"
    return _leer(ruta) if ruta.exists() else None


def anios_completos(s: pd.Series, periodo) -> int:
    x = entre(s, periodo).dropna()
    return int((x.groupby(x.index.year).size() >= 350).sum())
