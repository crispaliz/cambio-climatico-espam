"""(Docente) Genera resultados_precalculados.pdf: los experimentos E0–E8 ya calculados, para trabajar sin energía.

Uso, desde la raíz del repositorio:  python practicas/comun/simulador/generar_resultados_precalculados.py
"""
import pathlib, sys
RAIZ = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from herramientas.modelos import balance as B

SALIDA = pathlib.Path(__file__).with_name("resultados_precalculados.pdf")
EXP = dict(B.EXPERIMENTOS_COMUNES)
coma = lambda x, d=2: f"{x:.{d}f}".replace(".", ",")

with PdfPages(SALIDA) as pdf:
    # Página 1: tabla
    fig = plt.figure(figsize=(8.27, 11.69))
    fig.text(0.07, 0.95, "Práctica 3 · Paso 1 — Resultados ya calculados del modelo de balance de energía", fontsize=12, weight="bold")
    fig.text(0.07, 0.925, "Cambio Climático · ESPAM MFL · Material CC-COM-P3-PRE v1.0 · diciembre de 2026 · Para trabajar sin computadora ni energía", fontsize=8)
    texto = ("Modelo: C·ΔT/Δt = (S₀/4)(1−α) − εσT⁴ + ΔF_CO₂ + λr(T−T₀), con S₀ = 1361 W/m², ε = 0,618, T₀ = 14 °C,\n"
             "ΔF_CO₂ = 5,35·ln(CO₂/280), océano de 50 m. Todos los experimentos parten de 14 °C (preindustrial en equilibrio)\n"
             "y se simulan 100 años. Son los mismos números que dan el simulador HTML y los cuadernos IA3_01 y RD3_01.")
    fig.text(0.07, 0.865, texto, fontsize=8.5)
    reg = B.registro_comun()
    filas = [[r.experimento, coma(r.co2_ppm, 0), coma(r.albedo, 2), r.ecs_C if isinstance(r.ecs_C, str) else coma(r.ecs_C, 1),
              coma(r.F_total_Wm2), coma(r.T_equilibrio_C), coma(r.dT_equilibrio_C), coma(r.anios_al_63pct, 1)] for r in reg.itertuples()]
    ax = fig.add_axes([0.04, 0.55, 0.92, 0.28]); ax.axis("off")
    t = ax.table(cellText=filas, colLabels=["Experimento", "CO₂ ppm", "Albedo", "ECS °C", "ΔF W/m²", "T equil. °C", "ΔT °C", "Años al 63 %"],
                 loc="upper center", cellLoc="center", colWidths=[0.30, 0.09, 0.08, 0.11, 0.09, 0.11, 0.08, 0.12])
    t.auto_set_font_size(False); t.set_fontsize(8); t.scale(1, 1.5)
    inercia = [(h, B.Simulacion(co2_ppm=560, ecs=3.0, profundidad_m=h, anios=150).resumen()["anios_al_63pct"]) for h in (10, 50, 200)]
    notas = ("Cómo usar esta hoja sin computadora:\n"
             "1. Copie en su cuaderno de notas la tabla como su «registro de simulaciones» (es la evidencia de la TAC).\n"
             "2. Responda las preguntas del anexo de su guía (guia_IA3_01 o guia_RD3_01) leyendo la tabla y las gráficas de la página 2.\n"
             "3. Inercia del océano (E2 con distinta profundidad): " + "; ".join(f"{h} m → 63 % en {coma(a, 1)} años" for h, a in inercia) + ".\n"
             "4. Cálculos a mano que puede hacer con calculadora:\n"
             "   · ΔF del CO₂ = 5,35 × ln(CO₂ / 280). Ej.: 5,35 × ln(800/280) = 5,62 W/m².\n"
             "   · ΔF del albedo planetario = −340,25 × (α − 0,30). Ej.: α = 0,31 → −3,40 W/m².\n"
             "   · Ambiental: ΔF local por uso del suelo = −187 × (α después − α antes). Bosque (0,13) → pasto (0,20): −13,1 W/m².\n"
             "   · Riesgos: Rx1day futuro ≈ Rx1day del capítulo 1 × 1,07^(ΔT − 0,85). Con E2: 1,07^2,15 = 1,157 (+15,7 %).\n"
             "   · Experimento propio sin computadora: ΔT de equilibrio ≈ ECS × ΔF_total / 3,71.\n"
             "     Ej.: 800 ppm con ECS = 3 → 3 × 5,62 / 3,71 = 4,5 °C (el modelo da 4,45). Con albedo el error es de un 10 %.\n"
             "5. Cuando vuelva la energía, ejecute el simulador o el cuaderno y compruebe que obtiene los mismos números.")
    fig.text(0.07, 0.26, notas, fontsize=8.5, va="bottom")
    fig.text(0.07, 0.05, "Fuentes: Kopp y Lean (2011); Myhre et al. (1998); IPCC (2021) AR6 GTI cap. 7; NOAA GML (CO₂ 2024 ≈ 423 ppm).", fontsize=7)
    pdf.savefig(fig); plt.close(fig)
    # Página 2: gráficas
    fig = plt.figure(figsize=(8.27, 11.69))
    grupos = [("Gráfica 1 · Duplicar el CO₂ con distintas retroalimentaciones", ["E3 CO2 doble, solo Planck", "E4 CO2 doble, ECS baja", "E2 CO2 doble (560 ppm)", "E5 CO2 doble, ECS alta"]),
              ("Gráfica 2 · Cambiar el albedo de todo el planeta en ±0,01", ["E6 Albedo 0,31", "E0 Preindustrial", "E7 Albedo 0,29"]),
              ("Gráfica E · El CO₂ de 2024, el doble y el cuádruple (equilibrios)", ["E1 CO2 actual (423 ppm)", "E2 CO2 doble (560 ppm)", "E8 CO2 cuádruple (1120 ppm)"])]
    for k, (tit, nombres) in enumerate(grupos):
        ax = fig.add_axes([0.11, 0.70 - k * 0.31, 0.83, 0.23])
        for n in nombres:
            s = B.Simulacion(anios=60, **EXP[n]); df = s.correr()
            l, = ax.plot(df.anio, df.T_C, lw=2, label=n)
            ax.axhline(B.equilibrio(s.co2_ppm, s.albedo, s.ecs) - 273.15, color=l.get_color(), ls=":", lw=1)
        ax.set(title=tit, xlabel="Años desde el cambio", ylabel="Temperatura (°C)")
        ax.grid(alpha=0.3); ax.legend(fontsize=7)
    pdf.savefig(fig); plt.close(fig)
print("Escrito", SALIDA)
