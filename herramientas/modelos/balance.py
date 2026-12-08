"""Modelo de balance de energía de una caja (cero dimensiones) para la Práctica 3, paso 1.

Es el mismo modelo que el simulador sin conexión `practicas/comun/simulador/balance_energia.html`:
las dos versiones deben dar los mismos números (ver `prueba_consistencia`).

Ecuación (por metro cuadrado de la superficie de la Tierra, promedio anual y global):

    C · dT/dt  =  (S0/4)·(1 − α)  −  ε·σ·T⁴  +  ΔF_CO2  +  λ_r·(T − T0)
                  energía solar     energía      forzamiento  retroalimentaciones
                  absorbida         emitida      del CO₂      (vapor de agua, nubes, hielo)

    ΔF_CO2 = 5,35 · ln(CO2 / 280)          Myhre et al. (1998), W/m²
    C      = ρ_agua · c_agua · h           capa de mezcla del océano de h metros

ε se calibra para que el clima preindustrial (280 ppm, α = 0,30) esté en equilibrio a T0 = 14 °C.
λ_r se calibra para que, al duplicar el CO₂, el equilibrio suba exactamente lo que diga la
sensibilidad climática de equilibrio (ECS) elegida. Con ECS = None no hay retroalimentaciones
(solo responde la emisión de Stefan-Boltzmann, la «respuesta de Planck»).
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import pandas as pd

S0 = 1361.0            # constante solar, W/m² (Kopp y Lean, 2011)
SIGMA = 5.670374e-8    # constante de Stefan-Boltzmann, W/(m²·K⁴)
ALBEDO_0 = 0.30        # albedo planetario preindustrial
CO2_0 = 280.0          # ppm preindustrial
T0 = 287.15            # 14 °C, temperatura media global preindustrial aproximada
RHO_CP_AGUA = 1000.0 * 4186.0   # J/(m³·K)
SEG_ANIO = 365.25 * 86400.0
F2X = 5.35 * math.log(2.0)      # forzamiento por duplicar el CO₂ = 3,71 W/m²

# Emisividad efectiva: hace que el preindustrial esté en equilibrio a T0
EPSILON = (S0 / 4.0) * (1.0 - ALBEDO_0) / (SIGMA * T0**4)

ECS_AR6 = {"baja (2,5 °C)": 2.5, "central (3 °C)": 3.0, "alta (4 °C)": 4.0}


def forzamiento_co2(co2_ppm: float) -> float:
    """ΔF del CO₂ respecto a 280 ppm, en W/m²."""
    return 5.35 * math.log(co2_ppm / CO2_0)


def forzamiento_albedo(albedo: float) -> float:
    """ΔF por cambiar el albedo planetario respecto a 0,30, en W/m² (negativo si sube el albedo)."""
    return -(S0 / 4.0) * (albedo - ALBEDO_0)


def lambda_retro(ecs: float | None) -> float:
    """Retroalimentación λ_r (W/m²/K) que hace que el equilibrio a 560 ppm sea T0 + ECS."""
    if ecs is None:
        return 0.0
    return (EPSILON * SIGMA * ((T0 + ecs) ** 4 - T0**4) - F2X) / ecs


def tendencia(T: float, co2_ppm: float, albedo: float, lam: float) -> float:
    """Desequilibrio de energía N (W/m²): lo que entra menos lo que sale. Positivo = la Tierra se calienta."""
    entra = (S0 / 4.0) * (1.0 - albedo)
    sale = EPSILON * SIGMA * T**4
    return entra - sale + forzamiento_co2(co2_ppm) + lam * (T - T0)


def equilibrio(co2_ppm: float = CO2_0, albedo: float = ALBEDO_0, ecs: float | None = 3.0) -> float:
    """Temperatura de equilibrio (K): la T a la que N = 0. Se resuelve por bisección."""
    lam = lambda_retro(ecs)
    a, b = 150.0, 400.0
    for _ in range(200):
        m = 0.5 * (a + b)
        if tendencia(m, co2_ppm, albedo, lam) > 0:
            a = m
        else:
            b = m
    return 0.5 * (a + b)


@dataclass
class Simulacion:
    co2_ppm: float = 560.0
    albedo: float = ALBEDO_0
    ecs: float | None = 3.0
    profundidad_m: float = 50.0
    anios: int = 100
    paso_anios: float = 0.05
    T_inicial: float = T0

    def correr(self) -> pd.DataFrame:
        """Integra la ecuación con pasos de Euler (cada `paso_anios`) y devuelve T y N en cada paso."""
        lam = lambda_retro(self.ecs)
        C = RHO_CP_AGUA * self.profundidad_m
        n = int(round(self.anios / self.paso_anios))
        T = self.T_inicial
        filas = [(0.0, T, tendencia(T, self.co2_ppm, self.albedo, lam))]
        for i in range(1, n + 1):
            N = tendencia(T, self.co2_ppm, self.albedo, lam)
            T = T + N / C * self.paso_anios * SEG_ANIO
            filas.append((round(i * self.paso_anios, 4), T, tendencia(T, self.co2_ppm, self.albedo, lam)))
        df = pd.DataFrame(filas, columns=["anio", "T_K", "N_Wm2"])
        df["T_C"] = df.T_K - 273.15
        df["dT_C"] = df.T_K - T0
        return df

    def resumen(self, nombre: str = "") -> dict:
        """Una fila del registro de simulaciones, con las mismas columnas que exporta el simulador HTML."""
        df = self.correr()
        Teq = equilibrio(self.co2_ppm, self.albedo, self.ecs)
        dTeq = Teq - T0
        objetivo = self.T_inicial + 0.632 * (Teq - self.T_inicial)
        if abs(Teq - self.T_inicial) < 1e-6:
            t63 = 0.0
        else:
            sube = Teq > self.T_inicial
            hit = df[(df.T_K >= objetivo) if sube else (df.T_K <= objetivo)]
            t63 = float(hit.anio.iloc[0]) if len(hit) else float("nan")
        return {
            "experimento": nombre,
            "co2_ppm": self.co2_ppm,
            "albedo": self.albedo,
            "ecs_C": "solo Planck" if self.ecs is None else self.ecs,
            "profundidad_m": self.profundidad_m,
            "F_co2_Wm2": round(forzamiento_co2(self.co2_ppm), 2),
            "F_albedo_Wm2": round(forzamiento_albedo(self.albedo), 2) + 0.0,
            "F_total_Wm2": round(forzamiento_co2(self.co2_ppm) + forzamiento_albedo(self.albedo), 2),
            "T_equilibrio_C": round(Teq - 273.15, 2),
            "dT_equilibrio_C": round(dTeq, 2),
            "T_final_C": round(float(df.T_C.iloc[-1]), 2),
            "anios_simulados": self.anios,
            "anios_al_63pct": round(t63, 1),  # tiempo en recorrer el 63 % del camino al equilibrio
        }


EXPERIMENTOS_COMUNES = [
    ("E0 Preindustrial", dict(co2_ppm=280, albedo=0.30, ecs=3.0)),
    ("E1 CO2 actual (423 ppm)", dict(co2_ppm=423, albedo=0.30, ecs=3.0)),
    ("E2 CO2 doble (560 ppm)", dict(co2_ppm=560, albedo=0.30, ecs=3.0)),
    ("E3 CO2 doble, solo Planck", dict(co2_ppm=560, albedo=0.30, ecs=None)),
    ("E4 CO2 doble, ECS baja", dict(co2_ppm=560, albedo=0.30, ecs=2.5)),
    ("E5 CO2 doble, ECS alta", dict(co2_ppm=560, albedo=0.30, ecs=4.0)),
    ("E6 Albedo 0,31", dict(co2_ppm=280, albedo=0.31, ecs=3.0)),
    ("E7 Albedo 0,29", dict(co2_ppm=280, albedo=0.29, ecs=3.0)),
    ("E8 CO2 cuádruple (1120 ppm)", dict(co2_ppm=1120, albedo=0.30, ecs=3.0)),
]


def registro_comun(anios: int = 100, profundidad_m: float = 50.0) -> pd.DataFrame:
    """Corre los experimentos E0–E8 de la guía y devuelve el registro."""
    filas = [Simulacion(anios=anios, profundidad_m=profundidad_m, **p).resumen(n) for n, p in EXPERIMENTOS_COMUNES]
    return pd.DataFrame(filas)


def prueba_consistencia() -> None:
    """Comprueba las cifras clave que también muestra el simulador HTML."""
    assert abs(equilibrio(280, 0.30, 3.0) - T0) < 1e-6
    assert abs(equilibrio(560, 0.30, 3.0) - T0 - 3.0) < 1e-6
    assert abs(F2X - 3.708) < 1e-3
    print(f"ε = {EPSILON:.4f} · λ_r(ECS 3) = {lambda_retro(3.0):.3f} W/m²/K · "
          f"solo Planck: ΔT(2×CO2) = {equilibrio(560, 0.30, None) - T0:.2f} °C")


if __name__ == "__main__":
    prueba_consistencia()
    print(registro_comun().to_string())


# ---------------------------------------------------------------------------
# Utilidades para los cuadernos IA3_01 y RD3_01
# ---------------------------------------------------------------------------

def guardar_registro(df: pd.DataFrame, ruta) -> None:
    """Guarda el registro con el mismo formato que el simulador HTML: separador «;», coma decimal, UTF-8 con BOM
    (así Excel en español lo abre bien)."""
    df.to_csv(ruta, sep=";", decimal=",", index=False, encoding="utf-8-sig")


def figura_comparacion(experimentos: list[tuple[str, dict]], titulo: str, anios: int = 60, profundidad_m: float = 50.0):
    """Dibuja T(t) y N(t) de varios experimentos en dos paneles, con su equilibrio punteado."""
    import matplotlib.pyplot as plt
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.2))
    for nombre, p in experimentos:
        sim = Simulacion(anios=anios, profundidad_m=profundidad_m, **p)
        df = sim.correr()
        linea, = a1.plot(df.anio, df.T_C, lw=2, label=nombre)
        a1.axhline(equilibrio(sim.co2_ppm, sim.albedo, sim.ecs) - 273.15, color=linea.get_color(), ls=":", lw=1)
        a2.plot(df.anio, df.N_Wm2, lw=2, color=linea.get_color(), label=nombre)
    a1.set(xlabel="Años desde el cambio", ylabel="Temperatura media global (°C)", title="A · Temperatura (punteado: equilibrio)")
    a2.axhline(0, color="k", lw=0.8)
    a2.set(xlabel="Años desde el cambio", ylabel="N = entra − sale (W/m²)", title="B · Desequilibrio de energía")
    for a in (a1, a2):
        a.grid(alpha=0.3)
    a1.legend(fontsize=8)
    fig.suptitle(titulo, fontweight="bold")
    fig.tight_layout()
    return fig


# Albedos típicos de superficie (fracción). Valores redondeados de tablas de referencia (Oke, 1987, tabla 1.1;
# Bonan, 2008). Varían con la humedad, la estación y la hora: úselos como orden de magnitud, no como medición.
ALBEDO_USO = {
    "bosque húmedo tropical": 0.13,
    "manglar": 0.13,
    "cultivo o pasto": 0.20,
    "suelo desnudo seco": 0.30,
    "área urbana": 0.15,
    "agua (río, piscina camaronera)": 0.07,
    "techo blanco o cubierta reflectiva": 0.60,
}

# Radiación solar media que llega a la superficie en la costa ecuatoriana: unos 4,5 kWh/m² al día según el
# Atlas Solar del Ecuador (CONELEC, 2008), es decir 4,5 × 1000 / 24 ≈ 187 W/m². Valor aproximado.
SW_SUPERFICIE_COSTA = 4.5 * 1000 / 24
AREA_TIERRA_KM2 = 5.10e8


def forzamiento_cambio_uso(albedo_antes: float, albedo_despues: float, sw_superficie: float = SW_SUPERFICIE_COSTA,
                           area_km2: float = 1000.0) -> dict:
    """Forzamiento por cambio de albedo de un área de la provincia.

    Local:  ΔF_local  = −SW_superficie × (α_después − α_antes)            (W/m² sobre el área que cambia)
    Global: ΔF_global ≈ ΔF_local × área / área de la Tierra                 (W/m² repartidos en todo el planeta)
    La versión global es una cota aproximada: ignora la absorción de la atmósfera sobre el área.
    """
    local = -sw_superficie * (albedo_despues - albedo_antes)
    return {"dalbedo": albedo_despues - albedo_antes, "F_local_Wm2": local,
            "F_global_Wm2": local * area_km2 / AREA_TIERRA_KM2}


def factor_clausius_clapeyron(dT: float, tasa: float = 0.07) -> float:
    """Factor por el que crece la cantidad máxima de vapor de agua que admite el aire si se calienta dT °C.
    La tasa de Clausius-Clapeyron es de unos 7 % por °C (IPCC AR6 GTI, cap. 8 y 11)."""
    return (1.0 + tasa) ** dT
