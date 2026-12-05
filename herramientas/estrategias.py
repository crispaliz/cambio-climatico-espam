"""Catálogo de opciones de mitigación y adaptación y evaluación multicriterio.

Cada opción se vincula con categorías del inventario (códigos IPCC de IA2_01), con amenazas
de la ficha de riesgo (claves de herramientas.riesgo.AMENAZAS) y con indicadores de
sensibilidad o capacidad. El cuaderno IA2_03 sugiere las que corresponden a las categorías
principales y a las amenazas de riesgo medio o mayor; el estudiante puede agregar otras.

Fuentes de las opciones: IPCC AR6 GTIII (2022), cap. 7 (AFOLU), 10 (transporte) y 12;
IPCC AR6 GTII (2022), cap. 12 (América Central y del Sur) y cap. 17 (opciones de adaptación);
MAATE (2025), Segunda NDC del Ecuador; MAATE, Plan Nacional de Adaptación al Cambio Climático (PLANACC).
"""
from __future__ import annotations

import pandas as pd

# tipo: M (mitigación), A (adaptación), MA (las dos)
CATALOGO = [
    # id, nombre, tipo, enfoque, categorías IPCC, amenazas, factores de vulnerabilidad, sector NDC/PLANACC, alerta de mala adaptación
    ("M01", "Transporte público eficiente y movilidad activa (ciclovías, rutas troncales)", "M", "infraestructura", ["1A3b"], [], [], "Energía: transporte", ""),
    ("M02", "Renovación de flota y electromovilidad (taxis, buses, motos)", "M", "tecnológico", ["1A3b"], [], [], "Energía: transporte", "Solo reduce si la electricidad es de baja emisión (factor del SNI ≈ 0,16 t/MWh)"),
    ("M03", "Cocción eléctrica de inducción en lugar de GLP", "M", "tecnológico", ["1A4b"], [], [], "Energía: residencial", "Depende de la tarifa y de la confiabilidad del servicio eléctrico"),
    ("M04", "Eficiencia energética y solar fotovoltaica en edificios públicos", "M", "tecnológico", ["Memo"], ["calor"], [], "Energía: generación y eficiencia", ""),
    ("M05", "Ganadería sostenible: pasturas mejoradas y sistemas silvopastoriles", "MA", "basado en ecosistemas", ["3A1", "3A2"], ["calor", "sequia"], ["dependencia_clima", "degradacion"], "Agricultura / PLANACC: soberanía alimentaria y producción", ""),
    ("M06", "Manejo de la dieta y de la carga animal (más producción por cabeza)", "M", "tecnológico", ["3A1"], [], [], "Agricultura", "Si aumenta el hato total, las emisiones no bajan"),
    ("M07", "Biodigestores para el estiércol de granjas porcinas y lecheras", "M", "tecnológico", ["3A2"], [], ["drenaje"], "Agricultura / Residuos", ""),
    ("M08", "Arroz con riego intermitente (alternancia de humedecimiento y secado)", "MA", "tecnológico", ["3C7"], ["sequia"], ["dependencia_clima"], "Agricultura / PLANACC: patrimonio hídrico", "Puede aumentar algo el N2O; requiere control del agua"),
    ("M09", "Fertilización eficiente: dosis según análisis de suelo y aplicación fraccionada", "M", "tecnológico", ["3C4", "3C5"], [], [], "Agricultura", ""),
    ("M10", "Conservación de bosques y control de la deforestación (Socio Bosque, REDD+)", "MA", "basado en ecosistemas", ["3B1b"], ["movimiento_masa", "inundacion", "sequia"], ["degradacion"], "USCUSS / PLANACC: patrimonio natural", ""),
    ("M11", "Restauración de bosque seco y de riberas con especies nativas", "MA", "basado en ecosistemas", ["3B1b"], ["inundacion", "movimiento_masa", "calor"], ["degradacion"], "USCUSS / PLANACC: patrimonio natural", "Plantaciones de una sola especie exótica no restauran el ecosistema"),
    ("M12", "Conservación y restauración de manglar (carbono azul)", "MA", "basado en ecosistemas", ["3B1b"], ["costera"], ["degradacion", "dependencia_clima"], "USCUSS / PLANACC: patrimonio natural", ""),
    ("M13", "Cierre técnico de botaderos y relleno sanitario con captura o quema de metano", "MA", "infraestructura", ["4A"], ["inundacion"], ["drenaje"], "Residuos / PLANACC: salud", ""),
    ("M14", "Separación en la fuente y compostaje de residuos orgánicos", "M", "social", ["4A"], [], [], "Residuos", ""),
    ("M15", "Tratamiento de aguas residuales (lagunas cubiertas con captura de biogás o tratamiento aerobio)", "MA", "infraestructura", ["4D1"], ["inundacion"], ["drenaje"], "Residuos / PLANACC: salud y agua", ""),
    ("A01", "Sistema de alerta temprana comunitario ante crecidas y lluvias intensas", "A", "institucional", [], ["inundacion", "movimiento_masa"], ["alerta"], "PLANACC: asentamientos humanos (gestión de riesgos)", ""),
    ("A02", "Mantenimiento y ampliación del drenaje pluvial y limpieza de cauces antes del invierno", "A", "infraestructura", [], ["inundacion"], ["drenaje"], "PLANACC: asentamientos humanos", "Canalizar sin espacio para el río traslada la inundación aguas abajo"),
    ("A03", "Ordenamiento territorial: prohibir construir en zonas inundables y laderas inestables (PDOT)", "A", "institucional", [], ["inundacion", "movimiento_masa", "costera"], ["planificacion"], "PLANACC: asentamientos humanos", ""),
    ("A04", "Estabilización de taludes con bioingeniería y revegetación", "MA", "basado en ecosistemas", [], ["movimiento_masa"], ["degradacion"], "PLANACC: asentamientos humanos (gestión de riesgos)", ""),
    ("A05", "Defensa costera basada en ecosistemas: manglar, dunas y playas vivas", "MA", "basado en ecosistemas", [], ["costera"], ["degradacion"], "PLANACC: patrimonio natural", ""),
    ("A06", "Reubicación planificada o elevación de viviendas en la franja costera", "A", "infraestructura", [], ["costera", "inundacion"], ["vivienda_precaria"], "PLANACC: asentamientos humanos", "Muros y escolleras sin estudio aceleran la erosión de las playas vecinas"),
    ("A07", "Cosecha de agua lluvia y reservorios comunitarios", "A", "infraestructura", [], ["sequia"], ["drenaje", "dependencia_clima"], "PLANACC: patrimonio hídrico", ""),
    ("A08", "Riego tecnificado y variedades tolerantes a sequía y calor", "A", "tecnológico", [], ["sequia", "calor"], ["dependencia_clima"], "PLANACC: soberanía alimentaria y producción", "Ampliar el riego sin gestión de la demanda agota el acuífero"),
    ("A09", "Arbolado urbano, sombra y horarios de trabajo protegidos ante el calor", "MA", "basado en ecosistemas", [], ["calor"], ["poblacion_vulnerable"], "PLANACC: salud", ""),
    ("A10", "Vigilancia de vectores (dengue, malaria) y saneamiento después de las inundaciones", "A", "institucional", [], ["inundacion"], ["poblacion_vulnerable", "drenaje"], "PLANACC: salud", ""),
    ("A11", "Seguro agrícola y fondo de contingencia del GAD ante El Niño", "A", "institucional", [], ["inundacion", "sequia"], ["recursos", "dependencia_clima"], "PLANACC: soberanía alimentaria y producción", ""),
    ("A12", "Planes de contingencia y simulacros en barrios, escuelas y centros de salud", "A", "social", [], ["inundacion", "movimiento_masa", "costera"], ["alerta", "acceso"], "PLANACC: asentamientos humanos (gestión de riesgos)", ""),
    ("A13", "Mejoramiento de viviendas: materiales resistentes, pisos elevados y cimentación", "A", "infraestructura", [], ["inundacion", "costera", "movimiento_masa"], ["vivienda_precaria"], "PLANACC: asentamientos humanos", ""),
    ("A14", "Vías de evacuación, albergues y accesos alternos", "A", "infraestructura", [], ["inundacion", "movimiento_masa", "costera"], ["acceso"], "PLANACC: asentamientos humanos (gestión de riesgos)", ""),
]
COLUMNAS = ["id", "opcion", "tipo", "enfoque", "categorias", "amenazas", "factores", "sector", "alerta_mala_adaptacion"]

CRITERIOS = {
    "efectividad": "Cuánto reduce las emisiones o el riesgo del sitio (5 = mucho)",
    "costo": "Costo de inversión y operación (5 = bajo costo)",
    "factibilidad": "Factibilidad técnica, institucional y social en la provincia (5 = muy factible)",
    "cobeneficios": "Beneficios adicionales: salud, empleo, biodiversidad, agua (5 = muchos)",
    "sinergia": "Contribuye a la vez a mitigar y a adaptarse (5 = ambas, claramente)",
    "mala_adaptacion": "Riesgo de mala adaptación o de efectos no deseados (5 = riesgo bajo)",
    "alineacion": "Alineación con la NDC, el PLANACC y el PDOT (5 = explícita)",
}
PESOS = {"efectividad": 0.25, "costo": 0.10, "factibilidad": 0.20, "cobeneficios": 0.15, "sinergia": 0.10,
         "mala_adaptacion": 0.10, "alineacion": 0.10}


def catalogo() -> pd.DataFrame:
    return pd.DataFrame(CATALOGO, columns=COLUMNAS).set_index("id")


def sugerir(categorias_principales, amenazas_relevantes, factores_criticos) -> pd.DataFrame:
    """Opciones del catálogo vinculadas con lo que salió en IA2_01 e IA2_02, con el motivo."""
    c = catalogo()
    cp = {x.split(" ")[0] for x in categorias_principales}
    motivos = {}
    for i, r in c.iterrows():
        m = []
        hit = [k for k in r.categorias if k in cp]
        if hit: m.append("inventario: " + ", ".join(hit))
        hit = [k for k in r.amenazas if k in amenazas_relevantes]
        if hit: m.append("riesgo: " + ", ".join(hit))
        hit = [k for k in r.factores if k in factores_criticos]
        if hit: m.append("vulnerabilidad: " + ", ".join(hit))
        if m: motivos[i] = "; ".join(m)
    s = c.loc[list(motivos)].copy()
    s["motivo"] = pd.Series(motivos)
    return s


VACIO = "_"  # marca de «sin calificar» en el bloque que imprime el cuaderno


def linea_plantilla(id_: str, opcion: str, comentar: bool = False) -> str:
    """Línea del bloque para copiar: los puntajes van vacíos («_») para que el estudiante los ponga todos."""
    return f"{'# ' if comentar else ''}{id_}; " + "; ".join([VACIO] * len(CRITERIOS)) + f"; {opcion[:55]}: justifique aquí"


def leer_evaluacion(texto: str) -> pd.DataFrame:
    """Lee el bloque «id; efectividad; costo; ...; justificación» que escribe el estudiante."""
    filas = []
    for n, linea in enumerate(texto.strip().splitlines(), 1):
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        p = [x.strip() for x in linea.split(";")]
        if len(p) < 1 + len(CRITERIOS):
            raise ValueError(f"Línea {n}: faltan columnas ({len(p)}); se esperan id, {len(CRITERIOS)} puntajes y una justificación")
        crudos = p[1:1 + len(CRITERIOS)]
        sin = [c for c, x in zip(CRITERIOS, crudos) if x in ("", VACIO)]
        if sin:
            raise ValueError(f"Línea {n} ({p[0]}): falta calificar {', '.join(sin)}. Cambie cada «{VACIO}» por un entero de 1 a 5.")
        try:
            puntos = [int(x) for x in crudos]
        except ValueError:
            raise ValueError(f"Línea {n} ({p[0]}): los puntajes deben ser enteros de 1 a 5") from None
        if any(not 1 <= x <= 5 for x in puntos):
            raise ValueError(f"Línea {n} ({p[0]}): los puntajes van de 1 a 5")
        filas.append([p[0], *puntos, ";".join(p[1 + len(CRITERIOS):]).strip()])
    ev = pd.DataFrame(filas, columns=["id", *CRITERIOS, "justificacion"]).set_index("id")
    rep = ev.index[ev.index.duplicated()].unique().tolist()
    if rep:
        raise ValueError(f"Medidas repetidas en la evaluación: {', '.join(rep)}. Deje una línea por medida.")
    return ev


def puntuar(ev: pd.DataFrame, pesos=PESOS) -> pd.Series:
    w = pd.Series(pesos)
    if abs(w.sum() - 1) > 1e-6:
        raise ValueError(f"Los pesos suman {w.sum():.2f}; deben sumar 1")
    return (ev[list(w.index)] * w).sum(axis=1)


DESEMPATE = ["efectividad", "factibilidad", "mala_adaptacion"]


def ordenar(ev: pd.DataFrame, columna: str = "puntaje", desempate=None) -> pd.DataFrame:
    """Ordena por puntaje y, en empate, por los criterios de `desempate` (por defecto: pertinencia, si está,
    efectividad, factibilidad y mala adaptación).

    Agrega `rango` (los empatados en puntaje comparten el número) y `empata_con` (ids con el mismo puntaje),
    para que el empate se vea en la tabla en lugar de resolverse en silencio por el orden de las líneas.
    """
    ev = ev.copy()
    if desempate is None:
        desempate = (["pertinencia"] if "pertinencia" in ev else []) + DESEMPATE
    cols = [columna, *[c for c in desempate if c in ev]]
    ev = ev.sort_values(cols, ascending=False, kind="mergesort")
    ev["rango"] = ev[columna].rank(ascending=False, method="min").astype(int)
    ev["empata_con"] = [", ".join(j for j in ev.index[ev[columna] == v] if j != i) for i, v in ev[columna].items()]
    return ev


def diagnostico(ev: pd.DataFrame, corte: int = 6, columna: str = "puntaje") -> list[str]:
    """Avisos de una evaluación que no permite priorizar: criterios sin variación, muchos 3 y empates en el corte."""
    avisos = []
    crit = [c for c in CRITERIOS if c in ev]
    planos = [c for c in crit if ev[c].nunique() == 1 and len(ev) > 1]
    if planos:
        avisos.append(f"Estos criterios tienen el mismo valor en todas las medidas y no ayudan a priorizar: {', '.join(planos)}.")
    tres = float((ev[crit] == 3).to_numpy().mean()) if crit else 0
    if tres >= 0.5:
        avisos.append(f"El {100 * tres:.0f} % de las calificaciones es 3: con tantas notas intermedias el ranking casi no discrimina. "
                      "Use todo el rango 1–5 cuando el dato lo respalde.")
    if len(ev) > corte:
        ultimo = ev[columna].iloc[corte - 1]
        dentro = ev.index[:corte][ev[columna].iloc[:corte] == ultimo].tolist()
        fuera = ev.index[corte:][ev[columna].iloc[corte:] == ultimo].tolist()
        if fuera:
            avisos.append(f"Empate en el corte de la cartera (puntaje {ultimo:.2f}): entran {', '.join(dentro)} y queda fuera "
                          f"{', '.join(fuera)} solo por el desempate. Revise esas calificaciones.")
    grupos = ev[ev.duplicated(columna, keep=False)].groupby(columna).groups
    for v, ids in sorted(grupos.items(), reverse=True):
        avisos.append(f"Empatan con {v:.2f}: {', '.join(ids)}.")
    return avisos


# ------------------------------------------------------------------ pertinencia al riesgo (RD2_03)
W_PERTINENCIA = 0.20  # peso por defecto; los demás criterios se reparten el resto


def pertinencia(cat: pd.DataFrame, riesgo_canton: pd.DataFrame, factores_criticos) -> pd.Series:
    """Pertinencia (1–5) de cada medida de adaptación al riesgo del cantón, calculada de RD2_02.

    Base: el riesgo R más alto entre las amenazas del cantón que atiende la medida (R ya va de 1 a 5, se
    conserva con un decimal para no igualar riesgos distintos); 1 si no atiende ninguna amenaza evaluada.
    +0,5 (hasta 5) si atiende un indicador crítico de la vulnerabilidad (sensibilidad 4–5 o capacidad 1–2). Las medidas de mitigación pura (M) no
    reducen el riesgo local: su pertinencia no aplica (NaN) y se ordenan aparte.
    `riesgo_canton`: filas de RD2_02 del cantón, con columnas `clave` (amenaza) y `R`.
    """
    r = riesgo_canton.groupby("clave")["R"].max().to_dict()
    crit = set(factores_criticos)
    out = {}
    for i, fila in cat.iterrows():
        if fila.tipo == "M":
            out[i] = float("nan")
            continue
        rs = [r[a] for a in fila.amenazas if a in r]
        base = min(5.0, max(1.0, float(max(rs)))) if rs else 1.0
        out[i] = round(min(5.0, base + (0.5 if crit & set(fila.factores) else 0)), 1)
    return pd.Series(out, name="pertinencia")


def puntuar_pertinencia(ev: pd.DataFrame, pesos=PESOS, w_pert: float = W_PERTINENCIA) -> pd.Series:
    """Puntaje 1–5: (1 − w_pert) · puntaje de los criterios del equipo + w_pert · pertinencia.

    En las medidas sin pertinencia (mitigación pura) se usa solo el puntaje de los criterios.
    """
    base = puntuar(ev, pesos)
    if "pertinencia" not in ev:
        return base
    p = ev["pertinencia"]
    return base.where(p.isna(), (1 - w_pert) * base + w_pert * p)


def cartera_riesgo(ev: pd.DataFrame, n: int = 6, min_mitigacion: int = 2) -> list[str]:
    """Cartera: las mejores medidas de adaptación (A o MA) por puntaje y la mejor de mitigación pura (M).

    `ev` ya ordenado con `ordenar`. Se garantizan al menos `min_mitigacion` medidas que mitigan (M o MA):
    si faltan, la última de adaptación pura se cambia por la mejor MA que quedó fuera.
    """
    ad = [i for i in ev.index if ev.at[i, "tipo"] in ("A", "MA")]
    mp = [i for i in ev.index if ev.at[i, "tipo"] == "M"]
    cartera = ad[: n - (1 if mp else 0)] + mp[:1]
    while sum(ev.at[i, "tipo"] in ("M", "MA") for i in cartera) < min_mitigacion:
        fuera = [i for i in ad if i not in cartera and ev.at[i, "tipo"] == "MA"]
        dentro = [i for i in cartera if ev.at[i, "tipo"] == "A"]
        if not fuera or not dentro:
            break
        cartera[cartera.index(dentro[-1])] = fuera[0]
    return ev.loc[cartera].index.tolist()  # en el orden del ranking
