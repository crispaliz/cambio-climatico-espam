# Práctica 3 — Modelos climáticos y su evaluación para la amenaza (Riesgos de Desastres)

Evidencia el RA C de la Unidad III (comparar fundamentos, alcances y limitaciones de los modelos climáticos) y entrega el **capítulo 3** del proyecto de cada equipo: si los modelos CMIP6 reproducen el clima, los extremos y El Niño del capítulo 1, es decir, si sirven para proyectar la amenaza en la Unidad IV. Aquí se aplica la **TAC** (simulación digital). Equipos de dos, la misma provincia de las prácticas 1 y 2.

## Pasos de esta práctica

| Paso | Fecha | Cuaderno | Guía | Qué hace | Producto |
|---|---|---|---|---|---|
| 1 | Vie 11 dic | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_01_balance_energia.ipynb) `RD3_01_balance_energia` · [simulador sin internet](../../comun/simulador/balance_energia.html) | [guia_RD3_01](guia_RD3_01.md) | Modelo de balance de energía: CO₂, retroalimentaciones, albedo e inercia del océano; escalamiento de la lluvia extrema (Clausius-Clapeyron) | Registro de simulaciones y gráficas |
| 2 y 3 | Vie 18 dic | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_02_evaluacion_modelos.ipynb) `RD3_02_evaluacion_modelos` | [guia_RD3_02](guia_RD3_02.md) | Paso 2: salidas históricas de CMIP6 frente a la observación. Paso 3: evaluación (medias, extremos Rx1day, R95p y CDD, El Niño), rankings, incertidumbre y decisión con criterios propios | Secciones 2 y 3 del capítulo (incluida la 3.6) |
| — | Dom 20 dic | — | [guia_formativa](guia_formativa.md) | **Formativa (2 pts)**: entrega del borrador del capítulo 3, con la habilidad blanda resolución de problemas complejos (el docente devuelve observaciones numeradas) | Borrador del capítulo 3 |
| — | Lun 21 dic | — | — | Teoría de downscaling (clase virtual) | — |
| 4 | Después del borrador, hasta el 4 ene | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_03_downscaling_sesgo.ipynb) `RD3_03_downscaling_sesgo` · [salidas ya corridas por provincia](RD3_03_salidas/README.md) | [guia_RD3_03](guia_RD3_03.md) | Downscaling y corrección de sesgo aplicados a los extremos: CMIP6 sin ajustar, CORDEX, corrección con las estaciones (o con ERA5) y NEX-GDDP. Se interpreta; no hace falta ejecutarlo | Sección 4 del capítulo |
| — | Hasta el 3 ene | — | — | Atender las observaciones, interpretar el paso 4 y escribir las secciones 4 y 5 | Avance del definitivo |
| — | **Lun 4 ene, 23:59** | — | [guia_sumativa](guia_sumativa.md) | **Sumativa (8 pts)**: capítulo definitivo, con la resolución de un problema complejo (sección 5.3) y el enlace al video de la presentación | Capítulo 3 final, en un solo PDF |

**Capítulo 3:** cómo se escribe, cómo se reparte el trabajo en el equipo, de dónde sale cada parte y el glosario de términos y fórmulas están en la [plantilla del capítulo 3](capitulo-3_plantilla.md). Se califica con la [guía formativa](guia_formativa.md) (borrador, 2 pts) y la [guía sumativa](guia_sumativa.md) (definitivo, con la resolución de un problema y el video, 8 pts).

Los productos quedan en `Mi unidad/CC_Riesgos/practica-3/<provincia>/`. En los pasos 1 a 3, los dos integrantes ejecutan los cuadernos, cada uno en su Drive; para la sumativa no hace falta volver a correrlos. Las fechas son las propuestas por el docente; las que valen son las del aula virtual.

**Sin internet o sin energía:** el paso 1 se puede hacer completo con el [simulador](../../comun/simulador/) descargado o con la [hoja de resultados ya calculados](../../comun/simulador/resultados_precalculados.pdf). La guía explica cómo.
