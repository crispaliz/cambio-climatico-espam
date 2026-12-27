# Capítulo 3 — Modelos climáticos y su evaluación para la amenaza

**Cambio Climático · Ingeniería en Riesgos de Desastres · ESPAM MFL** · Plantilla CC-IRD-C3 · Versión 1.2 · diciembre de 2026

Evidencia el **RA C** de la Unidad III: *comparar los fundamentos, alcances y limitaciones de los principales modelos climáticos utilizados en la simulación de escenarios de cambio climático*. Es el tercer capítulo del proyecto, que se defiende en la Unidad IV, y usa como referencia las observaciones del capítulo 1. En esta práctica se aplica la **TAC** (simulación digital): su evidencia es el registro de simulaciones del anexo A. Trabajo en equipo de dos, la misma provincia de las prácticas 1 y 2.

Se escribe para un lector externo: **la unidad de gestión de riesgos del GAD**, que necesita saber si los modelos climáticos reproducen la amenaza de su provincia y cuáles puede usar para proyectarla.

**Pregunta del capítulo.** ¿Qué modelos climáticos reproducen mejor la amenaza de mi provincia (lluvia, extremos y El Niño), cuánto se equivocan y cuáles conviene usar para proyectarla en la Unidad IV?

## Dos entregas, un mismo documento

| | Borrador (formativa, 2 pts) · [guía y rúbrica](guia_formativa.md) | Capítulo definitivo (sumativa, 8 pts) · [guía y rúbrica](guia_sumativa.md) |
|---|---|---|
| Cuándo | Hasta el domingo 20 de diciembre de 2026, 23:59, o la fecha que fije el docente en el aula virtual | Una sola entrega, hasta el lunes 4 de enero de 2027, 23:59 |
| Qué se entrega | Introducción, secciones 1 a 3 (con la 3.6, decisión preliminar) y anexos A y B | El capítulo completo, corregido con la retroalimentación, con las secciones 4 y 5 y el anexo C, y con el enlace al video de la presentación en la portada |
| Qué se revisa | Que los cuadernos estén bien ejecutados, que cada figura y cada número estén bien leídos y que el equipo decida con criterios explícitos qué modelos usar (habilidad blanda: **resolución de problemas complejos**) | Que el análisis compare los modelos, justifique cuáles usar, atienda las observaciones y que el equipo resuelva un problema nuevo con sus resultados (sección 5.3) |
| Extensión orientativa | 6 a 9 páginas sin portada ni anexos | 12 a 16 páginas sin portada ni anexos |
| Si se pasa de la extensión | No se penaliza por sí mismo; pero un texto que repite o que no lee sus figuras baja en el criterio de forma | Igual |

## Cadena de trabajo

```
Capítulo 1 (observaciones)  →  paso 1: balance de energía  →  pasos 2 y 3: CMIP6 histórico, evaluación y decisión  →  paso 4: downscaling  →  Capítulo 3
                                  (sección 1)                    (secciones 2 y 3)                                    (sección 4)
```

| Paso | Fecha | Cuaderno | Guía del cuaderno | Qué hace | Sección del capítulo |
|---|---|---|---|---|---|
| 1 | Vie 11 dic | `RD3_01_balance_energia`  | [guia_RD3_01](guia_RD3_01.md) | Modelo de balance de energía (TAC) y lluvia extrema | 1 |
| 2 y 3 | Vie 18 dic | `RD3_02_evaluacion_modelos`  | [guia_RD3_02](guia_RD3_02.md) | Paso 2: simulación histórica de CMIP6 frente a la observación. Paso 3: métricas, extremos, El Niño, rankings, incertidumbre y decisión con criterios propios | 2 y 3 |
| 4 | Después del borrador, hasta el 4 ene | `RD3_03_downscaling_sesgo`, con [salidas ya corridas](RD3_03_salidas/README.md) por provincia | [guia_RD3_03](guia_RD3_03.md) | Downscaling y corrección de sesgo en los extremos: se interpreta, no hace falta ejecutarlo | 4 |

Cada cuaderno tiene su guía con el paso a paso, lo que debe ver después de cada celda, cómo leer cada salida y qué hacer si algo sale mal. Los productos de los pasos 1 a 3 quedan en `Mi unidad/CC_Riesgos/practica-3/<provincia>/`.

## Cómo organizar el trabajo del equipo

**Regla 1. Los dos dominan todo.** En los pasos 1 a 3, cada integrante corre los cuadernos en su Drive; para el definitivo no hace falta volver a correrlos ([cuándo sí](guia_sumativa.md#11-cuándo-sí-hay-que-volver-a-correr-un-cuaderno)). La presentación de la sumativa se califica a cada uno, y cada uno explica también un resultado del otro.

**Regla 2. Una sola versión de los resultados.** Acuerden qué Drive es el oficial; las figuras y tablas del capítulo salen de ahí. El registro de simulaciones del anexo A es el del integrante 1 (E0 a E8 y su experimento propio, P1), con el experimento propio del integrante 2 agregado como P2. Si falta P1 o P2, el criterio 1 no supera «Suficiente».

**Regla 3. Escribir por secciones y revisar en cruz.**

| Sección | Redacta | Revisa |
|---|---|---|
| Introducción y 1 | Integrante 1 | Integrante 2 |
| 2 | Integrante 2 | Integrante 1 |
| 3.1, 3.4 y 3.5 | Integrante 1 | Integrante 2 |
| 3.2 y 3.3 (extremos y El Niño) | Integrante 2 | Integrante 1 |
| 3.6 (decisión preliminar) | Los dos, juntos | — |
| 4 *(definitivo)* | Integrante 1 | Integrante 2 |
| 5 *(definitivo)* | Los dos, juntos | — |
| Anexos | Quien tiene la versión oficial | El otro |

## Calendario sugerido

Ajústelo a las fechas del aula virtual: esas son las que valen.

| Día | Tarea | Producto |
|---|---|---|
| Vie 11 dic | Clase: `RD3_01` (balance de energía y lluvia extrema) | Registro de simulaciones; sección 1 en borrador |
| Lun 14 dic | Clase virtual: fuentes de datos y métricas de evaluación | — |
| Vie 18 dic | Clase: `RD3_02` (histórico de CMIP6 y evaluación) | Secciones 2 y 3 en borrador |
| Sáb 19 – dom 20 dic | Sin docente: completar las secciones 1 a 3 y los anexos A y B; revisión cruzada | **Borrador entregado (formativa)** |
| Lun 21 dic | Clase virtual de downscaling | — |
| Desde ya | Sin esperar las observaciones: resolver la sección 5.3 con las tablas de `RD3_02` | Sección 5.3 |
| Al recibir las observaciones (O1, O2, …) | Llenar el anexo C y corregir las secciones 1 a 3 | Secciones 1 a 3 corregidas |
| Hasta el dom 3 ene | Interpretar las salidas de `RD3_03`, escribir las secciones 4 y 5 y grabar el video | Capítulo completo y enlace al video |
| Lun 4 ene, hasta las 23:59 | Revisión final y entrega | **Capítulo definitivo entregado (sumativa)** |

## Estructura y de dónde sale cada parte

| Sección | Contenido | Insumos (en `CC_Riesgos/practica-3/<provincia>/`) | Preguntas que integra | Borrador | Definitivo |
|---|---|---|---|---|---|
| **Introducción** (media página) | La pregunta del capítulo; por qué la gestión del riesgo necesita modelos climáticos; la amenaza del capítulo 1 que sirve de referencia (con sus números: Rx1day, factor de El Niño, CDD); la cadena del análisis | Capítulo 1; sesión 3.1 | — | ✔ | ✔ |
| **1. El modelo más simple** | 1.1 La ecuación del balance de energía y sus términos · 1.2 Qué produce el CO₂ y qué las retroalimentaciones (E2 frente a E3; E4 y E5) · 1.3 La inercia del océano y lo que implica para los plazos de la gestión del riesgo · 1.4 Primera estimación del cambio del Rx1day de 25 años (Clausius-Clapeyron) y sus supuestos | `RD3_01_registro_simulaciones_*.csv`, `RD3_01_rx1day_clausius_clapeyron_*.csv`, gráficas `RD3_01_g1` a `g5` | `RD3_01`, preguntas 1–7 | ✔ | ✔ |
| **2. Los modelos CMIP6 frente a su provincia** | 2.1 Los modelos usados (centro, resolución, sensibilidad) · 2.2 Climatología y ciclo anual 1995–2014 de los modelos frente a ERA5 y la estación del capítulo 1 | Productos de `RD3_02` (primera parte) | `RD3_02` | ✔ | ✔ |
| **3. Evaluación de los modelos para la amenaza** | 3.1 Métricas en las medias, sobre la climatología 1995–2014 (12 valores mensuales del modelo frente a 12 de la observación): sesgo, RMSE, correlación y variabilidad, con su fórmula y su lectura · 3.2 Extremos: Rx1day, R95p y CDD de los modelos frente a ERA5 y CORe 1995–2014 (el capítulo 1 como contraste), recordando que el valor de una celda de 100 a 500 km es un promedio de área: por la escala se esperaría menor que el de ERA5 y que el de una estación; si es mayor, la escala no lo explica · 3.3 El Niño: si cada modelo reproduce el aumento de la lluvia en **sus propios** años de El Niño (factor del modelo frente al observado) · 3.4 Ranking para la amenaza y por qué difiere del ranking en las medias · 3.5 Incertidumbre: por qué los modelos no coinciden (relación con E4 y E5 del paso 1) · 3.6 **Decisión preliminar**: qué modelos usar para proyectar la amenaza, razonada en cinco etapas (problema, alternativas, criterios y comprobación, consecuencias, aplicación); es la evidencia de la habilidad blanda **resolución de problemas complejos** | Productos de `RD3_02` (segunda parte y sección 12) | `RD3_02`, preguntas 3–8 | ✔ | ✔ |
| **4. Downscaling y corrección de sesgo en los extremos** | 4.1 Las tres versiones de los extremos de su provincia: CMIP6 sin ajustar, CORDEX (dinámico) y corrección con las estaciones, o con ERA5 en Galápagos (estadístico); NEX-GDDP como referencia · 4.2 Cuánto cambian el Rx1day y el R95p con cada método · 4.3 Qué método conviene para diseñar medidas y por qué | Productos de `RD3_03` | `RD3_03` | — | ✔ |
| **5. Discusión y conclusiones** | 5.1 Decisión final: qué modelos y qué método usará en la Unidad IV, y por qué (revisa la 3.6) · 5.2 Limitaciones (resolución, extremos de un día, estación única, CMIP5 en CORDEX) y qué implica para las medidas del capítulo 2 · 5.3 **Resolución de un problema complejo** (habilidad blanda, [guía sumativa, sección 4](guia_sumativa.md#4-resolución-de-un-problema-complejo-habilidad-blanda)) · 5.4 Conclusiones: respuesta a la pregunta del capítulo | Todo lo anterior; la 5.3, solo `RD3_02` | — | — | ✔ |
| **Anexo A** | Registro de simulaciones de `RD3_01` (evidencia de la TAC) | `RD3_01_registro_simulaciones_*.csv` | — | ✔ | ✔ |
| **Anexo B** | Tabla completa de métricas por modelo, variable e índice; enlaces a los cuadernos de **los dos integrantes**; lista de archivos; declaración de uso de IA | `RD3_02`, `RD3_03` | — | ✔ | ✔ |
| **Anexo C** | Matriz de atención a las observaciones del borrador | Observaciones del docente | — | — | ✔ |

**Regla de oro:** cada afirmación sobre un modelo lleva **un número y su fuente** (el cuaderno y el archivo de donde sale). «El modelo X es mejor» no se califica; «el modelo X tiene el menor RMSE en la climatología mensual de la precipitación 1995–2014 (___ mm/mes, `RD3_02`)» sí.


## Glosario y fórmulas

Nada de esto se da por sabido: úselo tal como está y cítelo en su texto cuando haga falta.

**Qué se compara.** Las corridas históricas de CMIP6 no copian los años reales: el «1998» de un modelo no es el 1998 observado, porque cada modelo genera su propia variabilidad (sus propios años de El Niño y de La Niña). Por eso **no se comparan años ni meses concretos**. Se compara la **climatología 1995–2014**: el promedio de cada mes del año en esos 20 años, es decir, 12 valores del modelo (enero a diciembre) frente a 12 valores de la observación. M es el modelo, O la observación, M̄ y Ō sus promedios, y el subíndice i va de 1 a 12.

| Término | Qué es | Cómo se calcula | Unidad | Cómo se lee |
|---|---|---|---|---|
| **Sesgo** | Error medio: cuánto se pasa o se queda corto el modelo | M̄ − Ō; en porcentaje, 100·(M̄ − Ō)/Ō | °C o mm/mes; % | Positivo: el modelo sobrestima. Negativo: subestima. 0 es lo ideal |
| **RMSE** (raíz del error cuadrático medio) | Error típico de un mes cualquiera, sin que se cancelen los positivos con los negativos | √[Σ(Mᵢ − Oᵢ)² / 12] | La de la variable | Siempre ≥ 0; cuanto menor, mejor. Incluye el sesgo |
| **Correlación** (r de Pearson) | Si el ciclo anual del modelo sube y baja a la vez que el observado | r entre los 12 valores de M y los 12 de O | Sin unidad (−1 a 1) | 1 = misma forma del ciclo anual. **No dice nada del tamaño del error**: un modelo puede tener r = 0,95 y estar 2 °C corrido |
| **Variabilidad** (cociente de desviaciones) | Si el modelo tiene un ciclo anual tan marcado como el observado | σ_M / σ_O, con σ = desviación estándar poblacional de los 12 meses (÷ 12, como DESVEST.P en Excel) | Sin unidad | 1 es lo ideal; < 1, ciclo anual más plano; > 1, más exagerado |
| **Diagrama de Taylor** | Una sola figura que muestra a la vez la correlación, la variabilidad y el RMSE centrado de cada modelo | Lo dibuja el cuaderno | — | La observación es la estrella; el modelo más cercano a ella reproduce mejor la **forma y la amplitud** del ciclo anual. El diagrama **no muestra el sesgo**: léalo junto con la tabla de métricas |
| **RMSE centrado** | El error que queda después de quitar el sesgo: errores de forma y de amplitud del ciclo anual | √[Σ((Mᵢ − M̄) − (Oᵢ − Ō))² / 12]. Se cumple RMSE² = sesgo² + RMSE centrado² | La de la variable | Es la distancia a la estrella en el diagrama de Taylor (dividida por σ_O) |
| **Media del conjunto** | El promedio de los 12 modelos, mes por mes | Suma de los 12 valores del mes ÷ 12 | La de la variable | Se equivoca menos que la mayoría de los modelos **cuando sus errores van en sentidos distintos** y se compensan; si casi todos se equivocan hacia el mismo lado (por ejemplo, todos llueven de más), hereda ese error. No es un modelo físico |
| **Ranking** | Orden de los modelos de mejor a peor | Para cada métrica se ordenan los modelos (1 = mejor); se suman los puestos; la menor suma va primero | Puestos | Diga siempre con qué variable y qué métricas se hizo: con otra variable el orden puede cambiar |
| **Dispersión entre modelos** | Cuánto difieren los modelos entre sí | Del valor menor al mayor de los modelos (rango) | La de la variable | Es la **incertidumbre de modelo**; no es lo mismo que el sesgo de un modelo |
| **Rx1day** | Lluvia máxima de un día en el año | Máximo anual de la lluvia diaria | mm | Se compara su promedio 1995–2014 del modelo con el de ERA5 y CORe promediados sobre la provincia |
| **R95p** | Lluvia total que cae en los días muy lluviosos | Suma anual de la lluvia de los días que superan el percentil 95 de los días con lluvia (≥ 1 mm) de 1995–2014 | mm/año | Mide cuánta lluvia llega en eventos intensos |
| **CDD** | Racha seca más larga del año | Máximo de días consecutivos con lluvia < 1 mm | días | Indicador de sequía |
| **Factor de El Niño** | Cuánto aumenta la lluvia en años de El Niño | Lluvia de diciembre a mayo en años de El Niño ÷ la de los años neutros, 1981–2014. En la observación (ERA5) se usan los años de El Niño del ONI de NOAA; **en cada modelo, sus propios años de El Niño** (su propio ONI) | Sin unidad | 1 = El Niño no cambia la lluvia; 2 = la duplica. Se compara el factor de cada modelo con el de ERA5 que calcula `RD3_02` (no con el ICEN del capítulo 1) |
| **ONI** | Índice de El Niño de NOAA: anomalía de la temperatura del mar en la región Niño 3.4 (5° S–5° N, 170°–120° O), media de 3 meses | El Niño si es ≥ +0,5 °C durante al menos 5 trimestres seguidos | °C | En los modelos se calcula igual, sin la tendencia de calentamiento |
| **Escala** | El valor de una celda de 100 a 500 km es un promedio sobre su área | — | — | Por la escala se esperaría un Rx1day del modelo menor que el de ERA5 y que el de una estación. Si el modelo da **más**, la escala no lo explica: llueve de más. Nombre la escala como limitación |
| **CMIP6** | Sexta fase del Proyecto de Intercomparación de Modelos Acoplados: el conjunto de modelos globales (GCM) que usó el IPCC en el AR6 | Datos en ESGF y en la nube de Pangeo | — | Celdas de ~100 a 500 km |
| **ECS** | Sensibilidad climática de equilibrio: cuánto se calienta la Tierra al duplicar el CO₂, ya en equilibrio | La de cada modelo viene en `cmip6_modelos.csv` (Zelinka et al., 2020) | °C | La misma idea de E4 y E5 del paso 1; en los 12 modelos va de 2,5 a 5,6 °C |
| **ESGF** | Earth System Grid Federation, la red de servidores que distribuye los datos de CMIP6 y CORDEX | — | — | Se cita como fuente de los datos |
| **ERA5** | Reanálisis del ECMWF (Copernicus): un modelo que asimila observaciones, ~31 km | — | — | Se usa como «observación» de malla; no es una medición directa: dígalo como limitación |
| **CORe** | Reanálisis de NOAA, ~0,7° (~78 km) | — | — | Segunda referencia: si ERA5 y CORe difieren mucho, la observación misma es incierta |
| **CORDEX** | Proyecto de modelos regionales (RCM); el dominio de Sudamérica (SAM) tiene celdas de ~20–50 km | Sus corridas históricas terminan en 2005 y están forzadas por modelos de CMIP5 | — | Downscaling **dinámico**. Por eso se compara 1986–2005 con la observación del mismo periodo |
| **Quantile mapping** (corrección por cuantiles) | Downscaling **estadístico**: ajusta la distribución del modelo para que coincida con la de la observación (las estaciones o ERA5) en el periodo de referencia | Lo hace el cuaderno del paso de downscaling | — | Corrige el sesgo, pero no arregla un ciclo anual mal simulado ni crea fenómenos que el modelo no tiene |
| **NEX-GDDP-CMIP6** | Producto de la NASA con modelos CMIP6 ya corregidos y llevados a ~25 km | — | — | Se usa como referencia de un downscaling estadístico ya hecho |
| **Doble ZCIT** | Error común de los GCM: simulan dos bandas de lluvia tropical, una a cada lado del ecuador, en lugar de una | — | — | Suele dar demasiada lluvia en la costa de Ecuador y Perú en ciertos meses |
| **Región NWS** | Región «noroeste de Sudamérica» del AR6 (incluye la costa y la sierra de Ecuador) | — | — | Es la región que se consulta en el Atlas del IPCC |
| **Alternativa** | En la decisión de la sección 3.6, un conjunto de modelos para proyectar la amenaza (uno solo, tres, los 12…) | La sección 12 de `RD3_02` calcula el error y el rango de cada una | — | Se comparan al menos tres; una alternativa con los mismos modelos que otra no cuenta como distinta |
| **Peso** | Cuánto cuenta un criterio (Rx1day, R95p, CDD, El Niño, ranking en las medias) en la decisión | Se elige de 0 (no cuenta) a 5 (cuenta mucho) según la amenaza prioritaria | — | Cada peso lleva una razón escrita ligada a la amenaza, no a un modelo |
| **Puntaje** | El puesto promedio ponderado de un modelo con los pesos del equipo | Σ (peso × puesto) / Σ pesos; ejemplo: 2.º con peso 3 y 5.º con peso 1 → (6 + 5) / 4 = 2,75 | Puestos | Menor es mejor; 1 = primero en todos los criterios |
| **Decisión robusta** | Una decisión que se mantiene al cambiar los pesos de forma razonable | Se comprueba comparando el criterio del equipo (C2) con la línea base (C1) | — | Si los primeros puestos cambian, la decisión no es robusta en esa parte: se dice como consecuencia |
| **TAC** | Tecnologías del aprendizaje y el conocimiento; aquí, la simulación digital del paso 1 | — | — | Su evidencia es el registro del anexo A |

**Si la estación del capítulo 1 tiene menos de 15 años completos en 1995–2014**, use ERA5 como referencia de la comparación y dígalo en la sección 2. El cuaderno recalcula la observación para 1995–2014: no use la climatología 1981–2024 del capítulo 1 para comparar con los modelos.

## Formato

| Elemento | Indicación |
|---|---|
| Archivo | Un solo PDF por equipo, generado desde Word o Google Docs |
| Nombre | Borrador: `CC-IRD-C3_borrador_<provincia>_<apellido1>-<apellido2>.pdf` · Definitivo: `CC-IRD-C3_final_<provincia>_<apellido1>-<apellido2>.pdf` |
| Portada | Asignatura, título del capítulo, provincia, integrantes y fecha; en el definitivo, el enlace al video |
| Letra | 11 puntos, interlineado 1,15, márgenes de 2,5 cm |
| Figuras y tablas | Numeradas por sección (Figura 2.1, Tabla 3.2), con título, unidad, fuente y lectura en el texto **antes** de que aparezcan |
| Fuente de una figura propia | «Elaboración propia con `RD3_02`, datos de CMIP6 (ESGF) y ERA5» (ajústela a cada figura) |
| Citas | APA 7.ª edición. Los modelos CMIP6 se citan por su nombre y centro (por ejemplo, «MRI-ESM2-0, Meteorological Research Institute, Japón») |
| Respuestas de los cuadernos | Integradas en el texto de cada sección, no como cuestionario aparte |
| Uso de IA | Permitido como apoyo si se declara en el anexo B (herramienta y para qué). Los números, las figuras y su lectura deben ser del equipo y verificables en sus archivos |

## Ejemplos de redacción

| Débil | Bueno |
|---|---|
| «Los modelos simulan bien la temperatura.» | «Los 8 modelos reproducen el ciclo anual de la temperatura (correlación de 0,82 a 0,97), pero 6 la subestiman entre 0,5 y 2,1 °C (Figura 2.2), porque su celda de ~100 km mezcla la costa con las colinas.» *(números ilustrativos)* |
| «El modelo de una caja muestra el calentamiento.» | «Duplicar el CO₂ produce 3,71 W/m²; con la sensibilidad central la Tierra llega a +3,00 °C (E2) y sin retroalimentaciones a +1,11 °C (E3): las retroalimentaciones multiplican por 2,7 el efecto directo.» |
| «Hay incertidumbre en los modelos.» | «El rango entre modelos en la lluvia de febrero (de ___ a ___ mm) es mayor que su sesgo medio: los modelos no coinciden en el clima actual de la provincia, sobre todo por su resolución y sus parametrizaciones de la convección.» Y, para el futuro: «Como en E4 y E5 del paso 1, donde la misma duplicación del CO₂ da de 2,5 a 4 °C, los modelos tampoco coinciden en cuánto se calentará el planeta.» |

*Los números marcados como ilustrativos son ejemplos de forma: use los suyos.*

## Lista de verificación antes de entregar

| Revise | Borrador | Definitivo |
|---|---|---|
| La misma provincia en todos los cuadernos y en el capítulo 1 | ✔ | ✔ |
| Ningún aviso «⚠ Falta…» sin atender en los cuadernos (o explicado en el texto) | ✔ | ✔ |
| El anexo A tiene el registro de simulaciones completo (E0–E8 y los dos experimentos propios, P1 y P2, uno por integrante) | ✔ | ✔ |
| Cada figura y tabla tiene número, título, unidad y fuente, y se lee en el texto | ✔ | ✔ |
| Cada comparación entre modelos lleva un número | ✔ | ✔ |
| Las respuestas de los cuadernos están integradas en las secciones | ✔ | ✔ |
| Los enlaces a los cuadernos se abren (compartidos «cualquier persona con el enlace») | ✔ | ✔ |
| Declaración de uso de IA en el anexo B | ✔ | ✔ |
| La sección 3.6 tiene las cinco etapas y el registro de decisiones tiene la línea base C1 y el criterio del equipo C2 | ✔ | ✔ |
| Secciones 4 y 5, con la 5.3 en cinco etapas | — | ✔ |
| El enlace al video está en la portada y se abre sin pedir permiso | — | ✔ |
| Cada observación del borrador tiene su fila en el anexo C | — | ✔ |

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
