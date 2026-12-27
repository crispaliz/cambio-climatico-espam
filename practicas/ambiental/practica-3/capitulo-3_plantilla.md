# Capítulo 3 — Modelos climáticos y su evaluación para la provincia

**Cambio Climático · Ingeniería Ambiental · ESPAM MFL** · Plantilla CC-IAM-C3 · Versión 1.1 · diciembre de 2026

Evidencia el **RA C** de la Unidad III: *comparar los fundamentos, alcances y limitaciones de los principales modelos climáticos utilizados en la simulación de escenarios de cambio climático*. Es el tercer capítulo del proyecto, que se defiende en la Unidad IV, y usa como referencia las observaciones del capítulo 1. En esta práctica se aplica la **TAC** (simulación digital): su evidencia es el registro de simulaciones del anexo A. Trabajo individual, la misma provincia de las prácticas 1 y 2.

Se escribe para un lector externo: **la unidad de gestión ambiental del GAD provincial o una consultora ambiental**, que necesita saber qué modelos climáticos puede usar para estudiar los impactos en su provincia y con qué cuidado.

**Pregunta del capítulo.** ¿Qué modelos climáticos representan mejor el clima de mi provincia, cuánto se equivocan y cuáles conviene usar para estudiar sus impactos ambientales en la Unidad IV?

## Dos entregas, un mismo documento

| | Borrador (formativa, 2 pts) · [guía y rúbrica](guia_formativa.md) | Capítulo definitivo (sumativa, 8 pts) · [guía y rúbrica](guia_sumativa.md) |
|---|---|---|
| Cuándo | Hasta el martes 29 de diciembre de 2026, 23:59 | Capítulo, con el enlace a la presentación en video, hasta el martes 5 de enero de 2027, 23:59 |
| Qué se entrega | Introducción, secciones 1 a 3 (con la 3.5, decisión preliminar) y anexos A y B | El capítulo completo, corregido con la retroalimentación, con las secciones 4 y 5 y el anexo C; además, el enlace a la presentación en video (10 minutos como máximo) en la portada |
| Qué se revisa | Que los cuadernos estén bien ejecutados, que cada figura y cada número estén bien leídos y que el estudiante tome una decisión preliminar de qué modelos usar con criterios explícitos (habilidad blanda: resolución de problemas complejos) | Que el análisis compare los modelos, justifique cuáles usar, atienda las observaciones y que el estudiante resuelva un problema nuevo con sus resultados |
| Extensión orientativa | 6 a 9 páginas sin portada ni anexos | 12 a 16 páginas sin portada ni anexos |
| Si se pasa de la extensión | No se penaliza por sí mismo; pero un texto que repite o que no lee sus figuras baja en el criterio de forma | Igual |

## Cadena de trabajo

```
Capítulo 1 (observaciones)  →  paso 1: balance de energía  →  paso 2: CMIP6 histórico  →  paso 3: evaluación  →  paso 4: downscaling  →  Capítulo 3
                                  (sección 1)                    (sección 2)                (sección 3)            (sección 4)
```

| Paso | Fecha | Cuaderno | Guía del cuaderno | Qué hace | Sección del capítulo |
|---|---|---|---|---|---|
| 1 | Mié 9 dic | `IA3_01_balance_energia`  | [guia_IA3_01](guia_IA3_01.md) | Modelo de balance de energía (TAC) | 1 |
| 2 | Mié 16 dic | `IA3_02_historico_cmip6`  | [guia_IA3_02](guia_IA3_02.md) | Simulación histórica de CMIP6 frente al capítulo 1; Atlas del IPCC | 2 |
| 3 | Mié 23 dic | `IA3_03_evaluacion_modelos`  | [guia_IA3_03](guia_IA3_03.md) | Métricas, diagrama de Taylor, ranking de modelos y decisión con criterios propios | 3 |
| 4 | Mié 30 dic | `IA3_04_downscaling_sesgo` ([salidas ya corridas](IA3_04_salidas/README.md)) | [guia_IA3_04](guia_IA3_04.md) | Downscaling y corrección de sesgo en las medias | 4 |

Cada cuaderno tiene su guía con el paso a paso, lo que debe ver después de cada celda, cómo leer cada salida y qué hacer si algo sale mal. Todos los productos quedan en `Mi unidad/CC_Ambiental/practica-3/<provincia>/`.

## Calendario sugerido

Ajústelo a las fechas del aula virtual: esas son las que valen.

| Día | Tarea | Producto |
|---|---|---|
| Mié 9 dic | Clase: `IA3_01` (balance de energía) | Registro de simulaciones; sección 1 en borrador |
| Mié 16 dic | Clase: `IA3_02` (histórico de CMIP6 y Atlas del IPCC) | Sección 2 en borrador |
| Mié 23 dic | Clase: `IA3_03` (evaluación de modelos); sin docente, su sección 9 (decisión) | Sección 3 en borrador, con la 3.5 |
| Jue 24 – mar 29 dic, 23:59 | Completar las secciones 1 a 3 y los anexos A y B | **Borrador entregado (formativa)** |
| Mié 30 dic | Clase: `IA3_04` (downscaling y corrección de sesgo) | Sección 4 en borrador |
| Jue 31 dic | El docente devuelve las observaciones (O1, O2, …) | Retroalimentación |
| 31 dic – 3 ene | Sin docente: atender las observaciones (anexo C) y terminar la sección 4 | Avance del definitivo |
| Hasta el mar 5 ene, 23:59 | Terminar la sección 5 y los anexos; grabar el video y pegar su enlace en la portada; revisar y exportar | **Capítulo definitivo entregado, con el video** |
| 4 – 15 ene | Vacaciones (la entrega del capítulo cae en estos días) | — |

## Estructura y de dónde sale cada parte

| Sección | Contenido | Insumos (en `CC_Ambiental/practica-3/<provincia>/`) | Preguntas que integra | Borrador | Definitivo |
|---|---|---|---|---|---|
| **Introducción** (media página) | La pregunta del capítulo; qué es un modelo climático y para qué lo necesita un estudio ambiental; qué datos del capítulo 1 sirven de referencia (variables, periodo, fuente); la cadena del análisis | Capítulo 1; sesión 3.1 | — | ✔ | ✔ |
| **1. El modelo más simple** | 1.1 La ecuación del balance de energía y sus términos · 1.2 Qué produce el CO₂ y qué las retroalimentaciones (E2 frente a E3; E4 y E5) · 1.3 El albedo planetario y el del uso del suelo de su provincia · 1.4 Por qué un modelo de una caja no basta: lo que no tiene | `IA3_01_registro_simulaciones_*.csv`, `IA3_01_uso_suelo_*.csv`, gráficas `IA3_01_g1` a `g4` | `IA3_01`, preguntas 1–8 | ✔ | ✔ |
| **2. Los modelos CMIP6 frente a su provincia** | 2.1 Los modelos usados (centro, resolución, sensibilidad) · 2.2 Climatología y ciclo anual 1995–2014 de los modelos frente a ERA5 y la estación del capítulo 1 · 2.3 Lo que dice el Atlas del IPCC para la región del noroeste de Sudamérica (NWS), siguiendo los pasos del glosario | Productos de `IA3_02` | `IA3_02` | ✔ | ✔ |
| **3. Evaluación de los modelos** | 3.1 Métricas sobre la climatología 1995–2014 (los 12 valores mensuales del modelo frente a los 12 de la observación): sesgo, error cuadrático medio (RMSE), correlación y variabilidad, con su fórmula y su lectura · 3.2 Diagrama de Taylor · 3.3 Ranking de modelos y qué variable decide el orden · 3.4 Incertidumbre: por qué los modelos no coinciden (relación con E4 y E5 del paso 1) · 3.5 **Decisión preliminar**: qué modelos usar para proyectar el clima de la provincia, en cinco etapas (problema, alternativas, criterios y decisión, consecuencias y limitaciones, cómo se aplica); aquí se califica la habilidad blanda | Productos de `IA3_03`, incluidos el registro de decisiones y la tabla de alternativas | `IA3_03`, preguntas 1–8 | ✔ | ✔ |
| **4. Downscaling y corrección de sesgo** | 4.1 Las cuatro versiones del clima de su provincia: CMIP6 sin ajustar, CORDEX (dinámico) y corrección con ERA5 y con estaciones (estadístico), y NEX-GDDP (estadístico, ya hecho por la NASA) · 4.2 Cuánto cambian las medias y el ciclo anual · 4.3 Qué gana y qué arriesga cada método | Productos de `IA3_04` | `IA3_04` | — | ✔ |
| **5. Discusión y conclusiones** | 5.1 Decisión final: qué modelos usará en la Unidad IV y por qué (revisa la decisión preliminar de la sección 3.5 con los resultados del downscaling); con qué método (sin ajustar, dinámico o estadístico) · 5.2 Limitaciones (resolución, periodo, estación única, CMIP5 en CORDEX) y qué implica para los impactos ambientales de su provincia · 5.3 **Resolución de un problema complejo** en cinco pasos, con las tablas ya guardadas por `IA3_02` e `IA3_03` (habilidad blanda; [sección 3 de la guía sumativa](guia_sumativa.md#3-resolución-de-un-problema-complejo-habilidad-blanda)) · 5.4 Conclusiones: respuesta a la pregunta del capítulo | Todo lo anterior | — | — | ✔ |
| **Anexo A** | Registro de simulaciones de `IA3_01` (evidencia de la TAC) | `IA3_01_registro_simulaciones_*.csv` | — | ✔ | ✔ |
| **Anexo B** | Tabla completa de métricas por modelo y variable; registro de decisiones completo (todas las ejecuciones de la sección 9 de `IA3_03`); enlaces a sus cuadernos; lista de archivos; declaración de uso de IA | `IA3_03`, `IA3_04` | — | ✔ | ✔ |
| **Anexo C** | Matriz de atención a las observaciones del borrador | Observaciones del docente | — | — | ✔ |

**Regla de oro:** cada afirmación sobre un modelo lleva **un número y su fuente** (el cuaderno y el archivo de donde sale). «El modelo X es mejor» no se califica; «el modelo X tiene el menor RMSE en la climatología mensual de la precipitación 1995–2014 (___ mm/mes, `IA3_03`)» sí.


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
| **Media del conjunto** | El promedio de los 12 modelos, mes por mes | Suma de los 12 valores del mes ÷ 12 | La de la variable | Puede equivocarse menos que muchos modelos, porque los errores de unos compensan los de otros; pero si casi todos se equivocan hacia el mismo lado, el promedio hereda ese error (en Manabí, 5 de los 12 modelos tienen un RMSE de lluvia menor que la media del conjunto). No es un modelo físico |
| **Ranking** | Orden de los modelos de mejor a peor | Para cada métrica se ordenan los modelos (1 = mejor); se suman los puestos; la menor suma va primero | Puestos | Diga siempre con qué variable y qué métricas se hizo: con otra variable el orden puede cambiar |
| **Dispersión entre modelos** | Cuánto difieren los modelos entre sí | Del valor menor al mayor de los modelos (rango) | La de la variable | Es la **incertidumbre de modelo**; no es lo mismo que el sesgo de un modelo |
| **Uso prioritario** | El uso o la amenaza ambiental del sitio del capítulo 2 que más depende del clima (agua para riego, un humedal, un cultivo, un embalse…) | Lo escribe el estudiante en la sección 9 de `IA3_03` | — | Decide qué rasgo del clima pesa más en la decisión |
| **Alternativa** | Un conjunto de modelos para proyectar el clima: uno solo, tres, los 12… | La tabla de alternativas promedia, mes a mes, los modelos de cada una y la compara con ERA5 | — | Se lee el sesgo **junto con el rango**: un sesgo pequeño con un rango grande es una compensación, no un acierto |
| **Peso** | Cuánto cuenta un criterio en la decisión | Un número de 0 (no cuenta) a 5 (cuenta mucho), con una razón escrita | — | Se fija según el uso prioritario, antes de ejecutar |
| **Puntaje** | El puesto promedio ponderado de un modelo con los pesos elegidos | Σ (peso × puesto) / Σ pesos | Puestos | 1 = primero en todos los criterios; menor es mejor |
| **Decisión robusta** | Una decisión que se mantiene cuando se cambian los pesos de forma razonable | Se comprueba comparando el criterio elegido (C2) con la línea base (C1, pesos iguales) | — | Si cambia, no está mal: hay que decir qué parte no es robusta |
| **Registro de decisiones** | La lista de todas las ejecuciones de la sección 9 de `IA3_03`, con la hora de Ecuador | Lo guarda el cuaderno; nunca se borra una fila | — | Es la evidencia de cómo se decidió: va completo al anexo B |
| **CMIP6** | Sexta fase del Proyecto de Intercomparación de Modelos Acoplados: el conjunto de modelos globales (GCM) que usó el IPCC en el AR6 | Datos en ESGF y en la nube de Pangeo | — | Celdas de ~100 a 500 km |
| **ECS** | Sensibilidad climática de equilibrio: cuánto se calienta la Tierra al duplicar el CO₂, ya en equilibrio | La de cada modelo viene en `cmip6_modelos.csv` (Zelinka et al., 2020) | °C | La misma idea de E4 y E5 del paso 1; en los 12 modelos va de 2,5 a 5,6 °C |
| **ESGF** | Earth System Grid Federation, la red de servidores que distribuye los datos de CMIP6 y CORDEX | — | — | Se cita como fuente de los datos |
| **ERA5** | Reanálisis del ECMWF (Copernicus): un modelo que asimila observaciones, ~31 km | — | — | Se usa como «observación» de malla; no es una medición directa: dígalo como limitación |
| **CORe** | Reanálisis de NOAA, ~0,7° (~78 km) | — | — | Segunda referencia: si ERA5 y CORe difieren mucho, la observación misma es incierta |
| **CORDEX** | Proyecto de modelos regionales (RCM); el dominio de Sudamérica (SAM) tiene celdas de ~20–50 km | Sus corridas históricas terminan en 2005 y están forzadas por modelos de CMIP5 | — | Downscaling **dinámico**. Por eso se compara 1986–2005 con la observación del mismo periodo |
| **Corrección de sesgo** (con ERA5 o con estaciones) | Downscaling **estadístico**: acerca las medias del modelo a las de la observación, mes por mes | Temperatura: T modelo + Δ, con Δ = T obs − T modelo. Lluvia: P modelo × f, con f = P obs ÷ P modelo. Δ y f se calculan con 1981–1994 y se comprueban en 1995–2014 | °C; f no tiene unidad | Corrige el sesgo, pero no arregla un ciclo anual mal simulado ni crea fenómenos que el modelo no tiene, y copia los errores de la observación con que se ajustó |
| **Quantile mapping** (ajuste por cuantiles) | Corrección que ajusta toda la distribución (días secos, normales y extremos), no solo la media | La usa NEX-GDDP; `IA3_04` no la calcula | — | Mismo límite: copia a su referencia |
| **NEX-GDDP-CMIP6** | Producto de la NASA con modelos CMIP6 ya corregidos y llevados a ~25 km | — | — | Se usa como referencia de un downscaling estadístico ya hecho |
| **Doble ZCIT** | Error común de los GCM: simulan dos bandas de lluvia tropical, una a cada lado del ecuador, en lugar de una | — | — | Suele dar demasiada lluvia en la costa de Ecuador y Perú en ciertos meses |
| **Región NWS** | Región «noroeste de Sudamérica» del AR6 (incluye la costa y la sierra de Ecuador) | — | — | Es la región que se consulta en el Atlas del IPCC |
| **TAC** | Tecnologías del aprendizaje y el conocimiento; aquí, la simulación digital del paso 1 | — | — | Su evidencia es el registro del anexo A |

**Si la estación del capítulo 1 tiene menos de 15 años completos en 1995–2014**, use ERA5 como referencia de la comparación y dígalo en la sección 2. El cuaderno recalcula la observación para 1995–2014: no use la climatología 1981–2024 del capítulo 1 para comparar con los modelos.

**Cómo consultar el Atlas del IPCC (sección 2.3).** 1) Abra interactive-atlas.ipcc.ch. 2) Elija el conjunto **CMIP6** (los nombres de los menús pueden variar un poco entre versiones). 3) Elija la variable: temperatura media (T) o precipitación total (PR). 4) Elija el escenario **SSP2-4.5** y el periodo **2041–2060**, con cambio respecto de **1995–2014**. 5) En «Regions», elija **NWS** (North-Western South America); para **Galápagos**, que NWS no incluye, elija **EPO** (Equatorial Pacific Ocean). 6) Anote la **mediana** y el **rango** (percentiles 10 y 90) que muestra el resumen regional. 7) Cite: IPCC (2021). *Interactive Atlas* (Gutiérrez et al.). Cambridge University Press. Diga que es la región entera, no su provincia.

## Formato

| Elemento | Indicación |
|---|---|
| Archivo | Un solo PDF, generado desde Word o Google Docs |
| Nombre | Borrador: `CC-IAM-C3_borrador_<provincia>_<apellido>.pdf` · Definitivo: `CC-IAM-C3_final_<provincia>_<apellido>.pdf` |
| Portada | Asignatura, título del capítulo, provincia, estudiante y fecha |
| Letra | 11 puntos, interlineado 1,15, márgenes de 2,5 cm |
| Figuras y tablas | Numeradas por sección (Figura 2.1, Tabla 3.2), con título, unidad, fuente y lectura en el texto **antes** de que aparezcan |
| Fuente de una figura propia | «Elaboración propia con `IA3_03`, datos de CMIP6 (ESGF) y ERA5» (ajústela a cada figura) |
| Citas | APA 7.ª edición. Los modelos CMIP6 se citan por su nombre y centro (por ejemplo, «MRI-ESM2-0, Meteorological Research Institute, Japón») |
| Respuestas de los cuadernos | Integradas en el texto de cada sección, no como cuestionario aparte |
| Uso de IA | Permitido como apoyo si se declara en el anexo B (herramienta y para qué). Los números, las figuras y su lectura deben ser suyos y verificables en sus archivos |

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
| El anexo A tiene el registro de simulaciones completo (E0–E8 y al menos un experimento propio) | ✔ | ✔ |
| La sección 3.5 tiene las cinco etapas, y el registro de decisiones del anexo B tiene C1 y C2 | ✔ | ✔ |
| Cada figura y tabla tiene número, título, unidad y fuente, y se lee en el texto | ✔ | ✔ |
| Cada comparación entre modelos lleva un número | ✔ | ✔ |
| Las respuestas de los cuadernos están integradas en las secciones | ✔ | ✔ |
| Los enlaces a los cuadernos se abren (compartidos «cualquier persona con el enlace») | ✔ | ✔ |
| Declaración de uso de IA en el anexo B | ✔ | ✔ |
| Secciones 4 y 5, con la 5.3 resuelta en cinco pasos | — | ✔ |
| Cada observación del borrador tiene su fila en el anexo C | — | ✔ |
| El enlace al video está en la portada y se abre sin pedir permiso | — | ✔ |

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
