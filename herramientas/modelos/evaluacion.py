"""Evaluación de modelos climáticos frente a la observación (Práctica 3, pasos 2 y 3).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados.

Regla de fondo: las corridas históricas de CMIP6 no copian los años reales (cada modelo genera su propia
variabilidad, sus propios años de El Niño). Por eso **no se comparan años ni meses concretos**: se compara la
**climatología** de un periodo común (por defecto 1995–2014), es decir, el promedio de cada mes del año,
12 valores del modelo frente a 12 de la observación. Así se calculan todas las métricas de este módulo.

Métricas (M = modelo, O = observación, i = mes 1…12):
    sesgo        = media(M) − media(O)                      (unidad de la variable; + sobrestima, − subestima)
    sesgo_pct    = 100 · (media(M) − media(O)) / media(O)   (solo precipitación)
    rmse         = raíz( Σ (Mᵢ − Oᵢ)² / 12 )                 (error típico de un mes; incluye el sesgo)
    r            = correlación de Pearson entre los 12 Mᵢ y los 12 Oᵢ  (forma del ciclo anual; no mide el tamaño del error)
    sd_ratio     = desviación(M) / desviación(O)            (amplitud del ciclo anual; 1 es lo ideal)
    rmse_c       = RMSE «centrado», sin el sesgo: es la distancia al punto de la observación en el diagrama de Taylor.
                   Se cumple RMSE² = sesgo² + rmse_c².
Las desviaciones son poblacionales (se divide entre 12), como DESVEST.P en Excel.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

PERIODO = (1995, 2014)
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


def climatologia(serie: pd.Series, periodo=PERIODO, minimo_anios: int = 15) -> pd.Series:
    """Promedio de cada mes (1–12) en el periodo. NaN si un mes tiene menos de `minimo_anios` años con dato."""
    s = serie[(serie.index.year >= periodo[0]) & (serie.index.year <= periodo[1])]
    g = s.groupby(s.index.month)
    c = g.mean().where(g.count() >= minimo_anios)
    return c.reindex(range(1, 13))


def anios_con_dato(serie: pd.Series, periodo=PERIODO) -> int:
    s = serie[(serie.index.year >= periodo[0]) & (serie.index.year <= periodo[1])].dropna()
    return int(s.groupby(s.index.year).size().ge(12).sum())


def metricas(mod12: pd.Series, obs12: pd.Series, relativa: bool = False) -> dict:
    """Métricas sobre las dos climatologías de 12 meses (ver la descripción del módulo)."""
    m, o = np.asarray(mod12, float), np.asarray(obs12, float)
    ok = ~np.isnan(m) & ~np.isnan(o)
    m, o = m[ok], o[ok]
    if len(m) < 12:   # falta algún mes: las métricas no se calculan (NaN), pero la tabla mantiene sus columnas
        res = {k: np.nan for k in ("media_mod", "media_obs", "sesgo", "rmse", "r", "sd_ratio", "rmse_c")}
        if relativa:
            res["sesgo_pct"] = np.nan
        return res
    d = m - o
    mc, oc = m - m.mean(), o - o.mean()
    res = {"media_mod": m.mean(), "media_obs": o.mean(), "sesgo": d.mean(),
           "rmse": np.sqrt((d ** 2).mean()), "r": float(np.corrcoef(m, o)[0, 1]),
           "sd_ratio": m.std() / o.std() if o.std() > 0 else np.nan,
           "rmse_c": np.sqrt(((mc - oc) ** 2).mean())}
    if relativa:
        res["sesgo_pct"] = 100 * d.mean() / o.mean()
    return res


def tabla_metricas(clim_mod: pd.DataFrame, clim_obs: pd.Series, relativa: bool = False) -> pd.DataFrame:
    """Una fila por modelo. `clim_mod`: columnas = modelos, filas = meses 1–12."""
    return pd.DataFrame({m: metricas(clim_mod[m], clim_obs, relativa) for m in clim_mod}).T


def ranking(tabla: pd.DataFrame, columnas=("sesgo", "rmse", "r", "sd_ratio")) -> pd.DataFrame:
    """Puesto de cada modelo en cada métrica (1 = mejor) y la suma de puestos; la menor suma va primero.

    Mejor = |sesgo| menor; RMSE menor; r mayor; sd_ratio más cerca de 1. Un empate recibe el mismo puesto.
    """
    criterio = {"sesgo": lambda s: s.abs(), "sesgo_pct": lambda s: s.abs(), "rmse": lambda s: s,
                "r": lambda s: -s, "sd_ratio": lambda s: (s - 1).abs(), "rmse_c": lambda s: s}
    puestos = pd.DataFrame({f"puesto_{c}": criterio[c](tabla[c].astype(float)).rank(method="min")
                            for c in columnas if c in tabla})
    puestos["suma_puestos"] = puestos.sum(axis=1)
    return ordenar(puestos, tabla["rmse"].astype(float) if "rmse" in tabla else None)


def ordenar(puestos: pd.DataFrame, desempate=None) -> pd.DataFrame:
    """Ordena por la suma de puestos; a igual suma va primero el de menor `desempate` (por defecto, el RMSE)."""
    p = puestos.copy()
    p["desempate"] = desempate if desempate is not None else 0
    p = p.sort_values(["suma_puestos", "desempate"])
    p["orden"] = range(1, len(p) + 1)
    return p.drop(columns="desempate")


def ranking_ponderado(errores: pd.DataFrame, pesos: dict, excluidos=(), desempate: str = "Rx1day") -> pd.DataFrame:
    """Ranking con los criterios y pesos que elige el equipo o el estudiante (sección 12 de RD3_02 y sección 9 de
    IA3_03, resolución de problemas).

    `errores`: una fila por modelo y una columna por criterio, con el error SIN signo (menor = mejor); por ejemplo,
    el error en % del Rx1day frente a ERA5 o la diferencia con el factor de El Niño observado.
    `pesos`: {criterio: peso}; los criterios con peso 0 no cuentan. `excluidos`: modelos que se dejan fuera antes
    de ordenar (no reciben puesto).

    Para cada criterio con peso se ordenan los modelos que quedan (1 = mejor; un empate recibe el mismo puesto).
    Puntaje = Σ (peso × puesto) / Σ pesos: es un «puesto promedio ponderado» (1 = primero en todo). El menor puntaje
    va primero; a igual puntaje, el de menor error en `desempate`. Con pesos iguales da el mismo orden que la suma de puestos.
    """
    usados = {c: float(w) for c, w in pesos.items() if c in errores and float(w) > 0}
    if not usados:
        raise ValueError("Ningún criterio disponible tiene peso: dé un peso mayor que 0 a por lo menos un criterio "
                         "que tenga datos (en RD3_02, sin el ONI no hay criterio El Niño).")
    e = errores.drop(index=[m for m in excluidos if m in errores.index]).astype(float)
    if e.empty:
        raise ValueError("Se excluyeron todos los modelos: afloje las reglas de exclusión.")
    out = pd.DataFrame({f"puesto_{c}": e[c].rank(method="min") for c in usados}, index=e.index)
    total = sum(usados.values())
    out["puntaje"] = sum(out[f"puesto_{c}"] * w for c, w in usados.items()) / total
    out["desempate"] = e[desempate] if desempate in e else 0
    out = out.sort_values(["puntaje", "desempate"]).drop(columns="desempate")
    out["orden"] = range(1, len(out) + 1)
    return out


def comparar_alternativas(alternativas: dict, clim_pr: pd.DataFrame, obs_pr12: pd.Series, extremos: pd.DataFrame,
                          factor: pd.Series, obs: str = "ERA5") -> pd.DataFrame:
    """Cuánto se equivoca y cuánto discrepa cada alternativa (un conjunto de modelos) en tres indicadores de la amenaza.

    Para cada alternativa se promedian los modelos que la forman y se compara con la observación:
      - lluvia media: sesgo en % del promedio de las climatologías 1995–2014 de esos modelos;
      - Rx1day, R95p y CDD: error en % del promedio de sus índices, y el rango (mayor − menor) entre ellos;
      - factor de El Niño: diferencia entre el promedio de sus factores y el observado, y el rango entre ellos.
    Con un solo modelo el rango es 0: no quiere decir que no haya incertidumbre, sino que no se puede ver.
    """
    o_pr = float(obs_pr12.mean())
    o_f = float(factor[obs]) if obs in factor.index else np.nan
    indices = (("Rx1day", "Rx1day_mm", "mm"), ("R95p", "R95p_mm", "mm"), ("CDD", "CDD_dias", "días"))
    filas = {}
    for nombre, mods in alternativas.items():
        mods = list(dict.fromkeys(m for m in mods if m in clim_pr.columns))   # sin repetidos
        if not mods:
            continue
        fila = {"Modelos": ", ".join(mods), "N": len(mods),
                "Sesgo lluvia media (%)": 100 * (float(clim_pr[mods].mean(axis=1).mean()) - o_pr) / o_pr}
        for nom, col, u in indices:
            v = extremos.loc[mods, col].astype(float); o = float(extremos.loc[obs, col])
            fila[f"Error {nom} (%)"] = 100 * (float(v.mean()) - o) / o
            fila[f"Rango {nom} ({u})"] = float(v.max() - v.min())
        f = factor.reindex(mods).astype(float)
        fila["Diferencia factor El Niño"] = float(f.mean()) - o_f
        fila["Rango factor El Niño"] = float(f.max() - f.min())
        filas[nombre] = fila
    return pd.DataFrame(filas).T


def comparar_alternativas_medias(alternativas: dict, clim_t: pd.DataFrame, obs_t12: pd.Series, clim_p: pd.DataFrame,
                                 obs_p12: pd.Series, ecs: pd.Series | None = None) -> pd.DataFrame:
    """Cuánto se equivoca y cuánto discrepa cada alternativa en las MEDIAS (sección 9 de IA3_03, resolución de problemas).

    Para cada alternativa (un conjunto de modelos) se promedian, mes a mes, las climatologías 1995–2014 de sus modelos
    y ese promedio se compara con la observación:
      - temperatura: sesgo (°C) y RMSE (°C) del promedio; rango de los sesgos de sus modelos (mayor − menor);
      - precipitación: sesgo en % y RMSE (mm/mes) del promedio, correlación r del ciclo anual del promedio;
        rango de los sesgos en % de sus modelos;
      - ECS: rango (mayor − menor) de la sensibilidad climática de sus modelos, que anticipa cuánto discreparán en el
        calentamiento futuro (E4 y E5 del paso 1).
    Con un solo modelo los rangos son 0: no quiere decir que no haya incertidumbre, sino que no se puede ver.
    """
    o_p = float(obs_p12.mean())
    filas = {}
    for nombre, mods in alternativas.items():
        mods = list(dict.fromkeys(m for m in mods if m in clim_p.columns and m in clim_t.columns))   # sin repetidos
        if not mods:
            continue
        mt = metricas(clim_t[mods].mean(axis=1), obs_t12)
        mp = metricas(clim_p[mods].mean(axis=1), obs_p12)
        st = clim_t[mods].mean() - float(obs_t12.mean())                      # sesgo de cada modelo (°C)
        sp = 100 * (clim_p[mods].mean() - o_p) / o_p                          # sesgo de cada modelo (%)
        fila = {"Modelos": ", ".join(mods), "N": len(mods),
                "Sesgo temperatura (°C)": mt["sesgo"], "RMSE temperatura (°C)": mt["rmse"],
                "Rango sesgos temperatura (°C)": float(st.max() - st.min()),
                "Sesgo lluvia (%)": 100 * mp["sesgo"] / o_p, "RMSE lluvia (mm/mes)": mp["rmse"],
                "r ciclo lluvia": mp["r"], "Rango sesgos lluvia (%)": float(sp.max() - sp.min())}
        if ecs is not None:
            e = ecs.reindex(mods).astype(float)
            fila["Rango ECS (°C)"] = float(e.max() - e.min())
        filas[nombre] = fila
    return pd.DataFrame(filas).T


def frases_ciclo(clim_mod: pd.DataFrame, clim_obs: pd.Series, unidad: str, relativa: bool = False, n: int = 2) -> list[str]:
    """Frases listas para leer: en qué meses se equivoca más cada modelo, cuánto y en qué dirección."""
    out = []
    for m in clim_mod:
        d = (clim_mod[m] - clim_obs).dropna()
        peores = d.abs().sort_values(ascending=False).index[:n]
        partes = []
        for mes in sorted(peores):
            v = d[mes]
            txt = f"{MESES[mes - 1]} {'+' if v >= 0 else '−'}{abs(v):.1f} {unidad}"
            if relativa and clim_obs[mes]:
                pct = 100 * v / clim_obs[mes]
                txt += f" ({'+' if pct >= 0 else '−'}{abs(pct):.0f} %)"
            partes.append(txt)
        signo = "sobrestima" if d.mean() > 0 else "subestima"
        media = f"{'+' if d.mean() >= 0 else '−'}{abs(d.mean()):.1f}"
        out.append(f"{m}: en promedio {signo} ({media} {unidad}); los mayores errores, en " + " y ".join(partes) + ".")
    return out


# ------------------------------------------------------------------ diagrama de Taylor
def diagrama_taylor(tabla: pd.DataFrame, ax=None, titulo: str = "", etiquetas: bool = True):
    """Diagrama de Taylor normalizado: radio = sd_ratio, ángulo = arccos(r). La observación está en (1, 0).

    La distancia de cada modelo al punto «Obs» es el RMSE centrado dividido por la desviación de la observación.
    """
    import matplotlib.pyplot as plt

    if ax is None:
        fig = plt.figure(figsize=(6.2, 5.6))
        ax = fig.add_subplot(111, projection="polar")
    negativos = bool((tabla["r"].astype(float) < 0).any())
    ax.set_thetamin(0)
    ax.set_thetamax(180 if negativos else 90)   # con r negativa se dibuja el semicírculo completo
    rmax = max(1.6, float(np.nanmax(tabla["sd_ratio"].astype(float))) * 1.1)
    ax.set_rlim(0, rmax)
    rr = [0.2, 0.4, 0.6, 0.8, 0.9, 0.95, 0.99] + ([0.0, -0.4, -0.8] if negativos else [])
    ax.set_thetagrids(np.degrees(np.arccos(rr)), labels=[str(x).replace(".", ",") for x in rr])
    from matplotlib.ticker import FuncFormatter
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",")))
    ang = 90 if negativos else 45
    ax.text(np.radians(ang), rmax * 1.2, "correlación (r)", ha="center", va="center", rotation=ang - 90, fontsize=9)
    ax.set_xlabel("desviación del modelo ÷ desviación de la observación", labelpad=22)
    th = np.linspace(0, np.pi / 2, 100)
    for c in (0.25, 0.5, 0.75, 1.0):   # arcos de igual RMSE centrado alrededor de la observación
        x, y = 1 + c * np.cos(np.linspace(0, np.pi, 100)), c * np.sin(np.linspace(0, np.pi, 100))
        r_, t_ = np.hypot(x, y), np.arctan2(y, x)
        ok = r_ <= rmax
        ax.plot(t_[ok], r_[ok], color="0.75", lw=0.7, ls=":")
        ax.text(np.arctan2(c * 0.7, 1 + c * 0.7), np.hypot(1 + c * 0.7, c * 0.7), f"{c:.2f}".replace(".", ","),
                fontsize=6, color="0.5")
    ax.plot(th, np.ones_like(th), color="0.4", lw=0.8, ls="--")
    ax.plot(0, 1, marker="*", ms=16, color="k", zorder=5, clip_on=False)
    ax.annotate("Obs", (0, 1), xytext=(-8, 10), textcoords="offset points", fontweight="bold")
    marcas = "o s ^ D v P X h < > p *".split()
    for k, (m, f) in enumerate(tabla.iterrows()):
        r = float(f["r"])
        if np.isnan(r):
            continue
        ax.plot(np.arccos(np.clip(r, -1, 1)), float(f["sd_ratio"]), marker=marcas[k % len(marcas)], ms=8, ls="",
                label=m + (" (r < 0)" if r < 0 else ""))
    ax.legend(loc="upper left", bbox_to_anchor=(1.05, 1.0), fontsize=8, title="Modelo")
    ax.set_title(titulo, pad=24)
    return ax


# ------------------------------------------------------------------ El Niño
def oni_modelo(nino34: pd.Series, base=(1981, 2014)) -> pd.Series:
    """ONI del propio modelo: anomalía de Niño 3.4 (frente a su climatología mensual, sin tendencia lineal),
    media móvil centrada de 3 meses. Se quita la tendencia para que el calentamiento no cuente como El Niño."""
    s = nino34.dropna()
    s = s[(s.index.year >= base[0]) & (s.index.year <= base[1])]
    anom = s - s.groupby(s.index.month).transform("mean")
    t = np.arange(len(anom))
    a, b = np.polyfit(t, anom.values, 1)
    anom = anom - (a * t + b)
    return anom.rolling(3, center=True).mean().dropna().rename("ONI")


def factor_el_nino(pr_mensual: pd.Series, oni: pd.Series, meses=(12, 1, 2, 3, 4, 5), periodo=(1981, 2014)) -> dict:
    """Lluvia de la temporada (dic–may) en años de El Niño ÷ la de los años neutros.

    Un año es «de El Niño» si el ONI de enero (trimestre DJF) pertenece a un episodio cálido (regla de NOAA:
    ≥ +0,5 °C durante al menos 5 trimestres seguidos). «Neutro»: ni El Niño ni La Niña.
    """
    from herramientas.indices import enso

    pr_mensual = pr_mensual[(pr_mensual.index.year >= periodo[0]) & (pr_mensual.index.year <= periodo[1])]
    tem = enso.temporada(pr_mensual, meses, "sum")   # temporadas completas dentro del periodo (la primera termina en 1982)
    f = enso.fases(oni, "ONI")
    enero = f[f.index.month == 1]
    fase = pd.Series(enero.values, index=enero.index.year)
    fase = fase.reindex(tem.index)
    nino, neutro = tem[fase == "El Niño"], tem[fase == "Neutro"]
    return {"anios_nino": list(map(int, nino.index)), "n_nino": int(len(nino)), "n_neutro": int(len(neutro)),
            "temporada_nino_mm": float(nino.mean()) if len(nino) else np.nan,
            "temporada_neutro_mm": float(neutro.mean()) if len(neutro) else np.nan,
            "factor": float(nino.mean() / neutro.mean()) if len(nino) and len(neutro) and neutro.mean() else np.nan}


# ------------------------------------------------------------------ extremos
def indices_extremos(pr_diaria: pd.Series, periodo=PERIODO) -> dict:
    """Promedio 1995–2014 de Rx1day, R95p y CDD, con el umbral P95 del mismo periodo (ETCCDI)."""
    from herramientas.indices import extremos

    s = pr_diaria[(pr_diaria.index.year >= periodo[0]) & (pr_diaria.index.year <= periodo[1])]
    tab = extremos.precipitacion(s, base=periodo)
    return {"Rx1day_mm": float(tab["Rx1day"].mean()), "R95p_mm": float(tab["R95p"].mean()),
            "CDD_dias": float(tab["CDD"].mean()), "P95_mm": tab.attrs["umbrales"]["P95_mm"],
            "anios": int(tab["Rx1day"].notnull().sum())}


# ------------------------------------------------------------------ estación (opcional)
def estacion(zona: dict, repo_dir, archivo: str = "", recuadro=None, periodo=PERIODO, minimo_anios: int = 15):
    """Serie mensual (tmed °C, precip mm/mes) y diaria (precip mm/día) de la estación del curso o del estudiante.

    Devuelve (nombre, mensual, diaria, aviso). Si no hay estación, o tiene menos de `minimo_anios` años completos
    en el periodo, devuelve mensual = None y el aviso explica por qué (se trabaja solo con los reanálisis).
    """
    from herramientas.estaciones import calidad, catalogo

    try:
        if not str(archivo or "").strip():
            ruta, ficha = _mejor_estacion(zona, repo_dir, recuadro, periodo, minimo_anios)
        else:
            ruta, ficha = catalogo.elegir(archivo, zona, repo_dir, recuadro)
    except Exception as err:
        return None, None, None, f"No se pudo leer la estación ({err})."
    if ruta is None:
        return None, None, None, "Sin estación: se compara solo con ERA5 y CORe."
    nombre = str(ficha["estacion"]) if ficha is not None else pathlib.Path(ruta).stem
    df, info = calidad.leer(ruta)
    diario = info["frecuencia"] == "diaria"
    df, _ = calidad.limites_fisicos(df, diario)
    if df["tmed"].isnull().all():
        df["tmed"] = (df["tmax"] + df["tmin"]) / 2
    men = calidad.mensual(df, diario)[["tmed", "precip"]]
    ok = {v: anios_con_dato(men[v], periodo) for v in ("tmed", "precip")}
    aviso = (f"Estación {nombre}: {ok['tmed']} años completos de temperatura y {ok['precip']} de lluvia en "
             f"{periodo[0]}–{periodo[1]}.")
    for v in ("tmed", "precip"):
        if ok[v] < minimo_anios:
            men[v] = np.nan
            aviso += f" La {'temperatura' if v == 'tmed' else 'lluvia'} no se usa (menos de {minimo_anios} años)."
    dia = df["precip"] if diario else None
    return nombre, men, dia, aviso


def _mejor_estacion(zona, repo_dir, recuadro, periodo, minimo_anios, revisar: int = 15):
    """Entre las estaciones del curso de la zona (las 15 primeras de la lista), elige la que tenga al menos
    `minimo_anios` años completos en el periodo en temperatura Y lluvia; si ninguna, en lluvia; si ninguna, la primera."""
    from herramientas.estaciones import calidad, catalogo

    c = catalogo.candidatas(zona, repo_dir, recuadro)
    if c.empty:
        return None, None
    mejor, puntos_mejor = None, -1
    for _, f in c.head(revisar).iterrows():
        ruta = catalogo._local(f["archivo"], repo_dir)
        try:
            df, info = calidad.leer(ruta)
            diario = info["frecuencia"] == "diaria"
            df, _ = calidad.limites_fisicos(df, diario)
            if df["tmed"].isnull().all():
                df["tmed"] = (df["tmax"] + df["tmin"]) / 2
            men = calidad.mensual(df, diario)
            puntos = 2 * (anios_con_dato(men["precip"], periodo) >= minimo_anios) + (anios_con_dato(men["tmed"], periodo) >= minimo_anios)
        except Exception:
            continue
        if puntos > puntos_mejor:
            mejor, puntos_mejor = (ruta, f), puntos
        if puntos == 3:
            break
    if mejor is None:
        f = c.iloc[0]
        return catalogo._local(f["archivo"], repo_dir), f
    que = {3: "temperatura y lluvia", 2: "lluvia", 1: "temperatura", 0: "ninguna variable"}[puntos_mejor]
    print(f"Estación elegida: {mejor[1]['estacion']} ({mejor[1]['archivo']}): entre las del curso, la que tiene {minimo_anios} años "
          f"o más completos en {periodo[0]}–{periodo[1]} en {que}. Para usar otra, escríbala en ARCHIVO_ESTACION.")
    return mejor


import pathlib  # noqa: E402  (usado por estacion)
