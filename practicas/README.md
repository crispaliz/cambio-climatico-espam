# practicas/

Cambio Climático se dicta en dos carreras con el mismo protocolo y enfoques distintos. Por eso las prácticas se organizan en dos capas:

```
practicas/
  comun/                  lo que hacen IGUAL las dos carreras: obtener y preparar los datos
    reanalisis/             CR01 descarga ERA5 y CORe · CR02 series de la zona
    estaciones/             formato común de datos de estación
    bitacora/               bitácora del evento El Niño 2026–2027 (anexo del capítulo 1)
    (satélite, modelos y escenarios: próximos cuadernos comunes)
  ambiental/              lo PROPIO de Ingeniería Ambiental (prácticas IA)
  riesgos-desastres/      lo PROPIO de Ingeniería en Riesgos de Desastres (prácticas RD)
```

```mermaid
flowchart LR
  subgraph C["Común · practicas/comun"]
    CR01["CR01 · descarga ERA5 y CORe"] --> CR02["CR02 · series de la zona"]
  end
  CR02 --> IA["Ingeniería Ambiental<br/>IA1_01 climatología · IA1_02 estación–reanálisis · IA1_03 tendencias y ENSO"]
  CR02 --> RD["Riesgos de Desastres<br/>RD1_01 ciclo anual y ENSO · RD1_02 extremos y eventos"]
  RD --> RD2["Riesgos de Desastres · P2<br/>RD2_01 exposición · RD2_02 vulnerabilidad · RD2_03 medidas"]
```

## Reglas de la estructura

| | Común | Propio de cada carrera |
|---|---|---|
| Qué contiene | Descarga y preparación de datos: reanálisis, estaciones y, más adelante, satélite, modelos y escenarios | Análisis e interpretación con el enfoque de la carrera |
| Prefijo de los cuadernos | `CR` reanálisis, `CS` satélite, `CM` modelos, `CE` escenarios | `IA<práctica>_<paso>` Ambiental · `RD<práctica>_<paso>` Riesgos |
| Carpeta en el Drive del estudiante | `Mi unidad/CC_datos/<zona>/` (datos y series) | `Mi unidad/CC_Ambiental/practica-N/<zona>/` o `Mi unidad/CC_Riesgos/practica-N/<zona>/` |
| Material | `CC-COM-…` | `CC-IAM-…` · `CC-IRD-…` |
| Código | `herramientas/` (compartido por todo) | `herramientas/` |

Un estudiante descarga y prepara sus datos **una sola vez**, con los cuadernos comunes, y cada práctica de su carrera los lee desde `CC_datos/<zona>/`. Un cambio en la descarga se hace en un solo lugar y vale para las dos carreras.

## Cuadernos

| Capa | Cuaderno | Qué hace |
|---|---|---|
| Común | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/comun/reanalisis/CR01_descarga_reanalisis.ipynb) `CR01_descarga_reanalisis` | ERA5 y CORe, diarios y mensuales, solo para la zona (opción A con su cuenta, u opción B desde el release) |
| Común | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/comun/reanalisis/CR02_series_zona.ipynb) `CR02_series_zona` | Series diaria y mensual de la zona, ponderadas por área |
| Ambiental · P1 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-1/IA1_01_climatologia.ipynb) `IA1_01_climatologia` | Climatología 1995–2014 de las 9 variables |
| Ambiental · P1 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-1/IA1_02_estacion_vs_reanalisis.ipynb) `IA1_02_estacion_vs_reanalisis` | Contraste estación–reanálisis |
| Ambiental · P1 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-1/IA1_03_tendencias_enso.ipynb) `IA1_03_tendencias_enso` | Tendencias, prueba sin El Niño y compuestos por fase de ENSO |
| Riesgos · P1 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-1/RD1_01_ciclo_anual_enso.ipynb) `RD1_01_ciclo_anual_enso` | Ciclo anual y compuestos por fase de ENSO |
| Riesgos · P1 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-1/RD1_02_extremos_eventos.ipynb) `RD1_02_extremos_eventos` | Evidencia en las variables medias, índices de extremos y registro de eventos (con el ECU 911) |
| Riesgos · P2 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-2/RD2_01_exposicion.ipynb) `RD2_01_exposicion` | Exposición por cantón a las amenazas del capítulo 1 ([guía](riesgos-desastres/practica-2/guia_RD2_01.md)) |
| Riesgos · P2 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-2/RD2_02_vulnerabilidad.ipynb) `RD2_02_vulnerabilidad` | Vulnerabilidad e índice de riesgo de los cantones prioritarios ([guía](riesgos-desastres/practica-2/guia_RD2_02.md)) |
| Riesgos · P2 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-2/RD2_03_matriz_medidas.ipynb) `RD2_03_matriz_medidas` | Medidas de adaptación y mitigación, marco normativo, cartera y riesgo residual ([guía](riesgos-desastres/practica-2/guia_RD2_03.md)) |
| Común · P3 | [`balance_energia.html`](comun/simulador/balance_energia.html) | Simulador de balance de energía que funciona sin internet ([README](comun/simulador/README.md)) |
| Ambiental · P3 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_01_balance_energia.ipynb) `IA3_01_balance_energia` | Modelo de balance de energía y albedo del uso del suelo ([guía](ambiental/practica-3/guia_IA3_01.md)) |
| Riesgos · P3 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_01_balance_energia.ipynb) `RD3_01_balance_energia` | Modelo de balance de energía y escalamiento de la lluvia extrema ([guía](riesgos-desastres/practica-3/guia_RD3_01.md)) |
| Ambiental · P3 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_02_historico_cmip6.ipynb) `IA3_02_historico_cmip6` | 12 modelos CMIP6 frente a ERA5, CORe y la estación; Atlas del IPCC ([guía](ambiental/practica-3/guia_IA3_02.md)) |
| Ambiental · P3 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_03_evaluacion_modelos.ipynb) `IA3_03_evaluacion_modelos` | Métricas, diagrama de Taylor, ranking e incertidumbre ([guía](ambiental/practica-3/guia_IA3_03.md)) |
| Ambiental · P3 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_04_downscaling_sesgo.ipynb) `IA3_04_downscaling_sesgo` | Downscaling y corrección de sesgo de las medias y el ciclo anual, con [salidas ya corridas](ambiental/practica-3/IA3_04_salidas/README.md) por provincia ([guía](ambiental/practica-3/guia_IA3_04.md)) |
| Riesgos · P3 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_02_evaluacion_modelos.ipynb) `RD3_02_evaluacion_modelos` | 12 modelos CMIP6: medias, extremos, El Niño y dos rankings ([guía](riesgos-desastres/practica-3/guia_RD3_02.md)) |
| Riesgos · P3 | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_03_downscaling_sesgo.ipynb) `RD3_03_downscaling_sesgo` | Downscaling y corrección de sesgo del Rx1day y el R95p, con [salidas ya corridas](riesgos-desastres/practica-3/RD3_03_salidas/README.md) por provincia ([guía](riesgos-desastres/practica-3/guia_RD3_03.md)) |
