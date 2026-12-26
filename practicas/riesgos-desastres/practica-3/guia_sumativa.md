# Guía de la evaluación sumativa — Capítulo 3 (definitivo, caso y presentación)

**Cambio Climático · Ingeniería en Riesgos de Desastres · ESPAM MFL** · Guía CC-IRD-C3-S · Versión 1.1 · diciembre de 2026

| | |
|---|---|
| Unidad y resultado de aprendizaje | Unidad III · **RA C**: comparar los fundamentos, alcances y limitaciones de los principales modelos climáticos utilizados en la simulación de escenarios de cambio climático |
| Qué se califica | Las **correcciones** del borrador y el capítulo completo, la resolución de un caso y la presentación |
| Habilidad blanda evaluada | **Resolución de problemas complejos** (criterio 6, 1 punto) |
| Prácticas que la sustentan | Las de la formativa (pasos 1 a 3: `RD3_01` y `RD3_02`), corregidas con las observaciones, **más el paso 4: `RD3_03_downscaling_sesgo`** (downscaling y corrección de sesgo aplicados a los extremos), que se ejecuta después del borrador (sección 1 de esta guía) |
| Producto | Capítulo 3 completo según la [plantilla](capitulo-3_plantilla.md), con el anexo C; nota técnica del caso; presentación oral |
| Trabajo | En equipo de dos, la misma provincia de las prácticas 1 y 2; la presentación se califica a cada integrante |
| Valor | **8 puntos**: 8 criterios de 1,00, con 5 niveles de logro |
| Entrega | Capítulo definitivo hasta el **domingo 17 de enero de 2027, 23:59**; presentación el **lunes 18 de enero de 2027, 10:00–12:00 (virtual)**; caso publicado ese mismo día a las 08:00 y nota técnica hasta el **martes 19 de enero de 2027, 23:59** (o en la modalidad de contingencia, sección 6) |

## 1. Qué prácticas sostienen cada evaluación

El capítulo 3 se construye con **cuatro pasos de práctica**. La formativa (borrador) se calificó con los tres primeros; **la sumativa necesita, además, el paso 4**, que se ejecuta después de entregar el borrador. Sin el paso 4 no se puede escribir la sección 4 ni cerrar la sección 5.

| Paso | Cuaderno y guía | Qué hace | Cuándo | Formativa (borrador) | Sumativa (definitivo) |
|---|---|---|---|---|---|
| 1 | `RD3_01_balance_energia` · [guia_RD3_01](guia_RD3_01.md) | Modelo de balance de energía y primera estimación del cambio del Rx1day | Vie 11 dic | ✔ Sección 1 | ✔ Sección 1, corregida |
| 2 y 3 | `RD3_02_evaluacion_modelos` · [guia_RD3_02](guia_RD3_02.md) | CMIP6 histórico frente a la observación; métricas, extremos, El Niño, rankings, incertidumbre y decisión preliminar | Vie 18 dic | ✔ Secciones 2 y 3 (con la 3.6) | ✔ Secciones 2 y 3, corregidas |
| **4** | **`RD3_03_downscaling_sesgo`** · guia_RD3_03 (**en preparación**: los dos se publican juntos en esta carpeta) | **Downscaling y corrección de sesgo aplicados a los extremos** (Rx1day y R95p) de su provincia: CMIP6 sin ajustar, CORDEX del dominio Sudamérica (downscaling dinámico, forzado por CMIP5, comparado en 1986–2005), corrección con la estación por *quantile mapping* (downscaling estadístico) y NEX-GDDP-CMIP6 como referencia | Teoría: lun 21 dic (clase virtual). Práctica: vie 25 dic (feriado, sin docente, con la guía) | — | ✔ **Sección 4 (nueva)**, y base de la sección 5, del caso y de la presentación |

**Qué debe hacer con el paso 4:**
1. Ejecutarlo con **la misma provincia** y en el mismo Drive oficial del borrador: usa los archivos `cmip6_*` que dejó `RD3_02` en `CC_datos/<provincia>/` y la estación del capítulo 1.
2. Seguir su guía (`guia_RD3_03`) celda por celda, igual que en los pasos anteriores; los dos integrantes lo ejecutan.
3. Escribir la **sección 4** con sus productos (las versiones de los extremos y cuánto cambia cada una frente a la observación).
4. **Volver a la decisión preliminar (sección 3.6)** con esos resultados: en la sección 5, decir si mantiene o cambia los modelos y qué método de downscaling usará en la Unidad IV, y por qué.
5. Agregar al anexo B los enlaces a los cuadernos `RD3_03` de los dos integrantes y la lista de sus archivos.

**Si no ejecuta el paso 4:** el criterio 3 se califica «No presenta», y los criterios 4 y 6 no superan «En proceso», porque la decisión final y el caso piden comparar los métodos de downscaling. Si el cuaderno `RD3_03` se publica después de lo previsto, el aula virtual anunciará el ajuste de fechas.

## 2. Qué cambia respecto del borrador

El borrador comprobó que los cuadernos estuvieran bien ejecutados y sus salidas bien leídas ([guía formativa](guia_formativa.md)). El definitivo **compara y decide**:

1. **Corrige** lo que señalaron las observaciones del borrador (O1, O2, …) y lo documenta en el anexo C.
2. **Completa** la sección 4 (downscaling y corrección de sesgo, con el paso 4 de la práctica, `RD3_03`) y la sección 5 (discusión y conclusiones).
3. **Decide** qué modelos y qué método usará en la Unidad IV, y lo justifica con sus métricas: revisa la decisión preliminar de la sección 3.6 del borrador con los resultados del downscaling y dice si la mantiene o la cambia, y por qué.
4. **Demuestra** que puede usar su análisis para resolver un problema nuevo (el caso) y **comunicarlo** (la presentación).

## 3. Qué se entrega

| Entregable | Formato | Nombre del archivo |
|---|---|---|
| Capítulo 3 definitivo: introducción, secciones 1 a 5 y anexos A, B y C | PDF, 10 a 14 páginas sin portada ni anexos | `CC-IRD-C3_final_<provincia>_<apellido1>-<apellido2>.pdf` |
| Nota técnica del caso (sección 4 de esta guía) | PDF, 2 páginas como máximo, con una figura | `CC-IRD-C3_caso_<provincia>_<apellido1>-<apellido2>.pdf` |
| Diapositivas de la presentación | PDF, 6 a 8 diapositivas | `CC-IRD-C3_presentacion_<provincia>_<apellido1>-<apellido2>.pdf` |

**Contenido adicional al borrador:**

- **Sección 4, downscaling y corrección de sesgo** (productos de `RD3_03`): las tres versiones del clima de la provincia (extremos: Rx1day y R95p), cuánto cambia cada una frente a la observación y qué gana y arriesga cada método.
- **Sección 5, discusión y conclusiones:** qué modelos y qué método usará en la Unidad IV y por qué (con sus métricas); limitaciones de su comparación (periodo, una estación, el reanálisis como «observación», CORDEX forzado por modelos de CMIP5, con corridas históricas que terminan en 2005, por lo que se compara 1986–2005); qué implica para la amenaza y las medidas del capítulo 2; respuesta a la pregunta del capítulo.
- **Anexo C, atención a las observaciones** del borrador (sección 5 de esta guía).

## 4. El caso de resolución de problemas (habilidad blanda)

El día de la sumativa, el docente entrega a cada equipo una **tarjeta de caso** para su provincia. Todas tienen la misma estructura: una situación, una restricción y una pregunta de decisión. Ejemplos del tipo de caso:

| Situación | Restricción | Pregunta de decisión |
|---|---|---|
| La unidad de gestión de riesgos debe actualizar la lluvia de diseño (Rx1day de 25 años) de un puente para los próximos 30 años | El modelo con mejor desempeño en las medias es de los peores en los extremos | ¿Qué modelo o modelos usa, con qué método de la sección 4, y qué riesgo corre con la decisión? |
| El Comité Nacional ERFEN (INOCAR e INAMHI) declara alerta de El Niño costero y el GAD pregunta si los modelos sirven para anticipar cómo serán los próximos eventos | La mitad de los modelos no reproduce el aumento de la lluvia en años de El Niño | ¿Qué responde al GAD, con qué modelos y qué advertencia da? |
| La SNGR pide al equipo un solo número del cambio del Rx1day para su provincia | Los métodos de la sección 4 dan valores distintos (CMIP6 sin ajustar, CORDEX, corrección con la estación) | ¿Entrega un número, un rango o una recomendación? Justifíquelo y explique cómo comunicaría la incertidumbre |

**Reglas del caso.** El equipo puede consultar sus propios archivos y volver a ejecutar sus cuadernos; no puede usar IA ni pedir ayuda fuera del equipo. La figura puede ser una ya generada en sus cuadernos o una nueva.

**Cómo se resuelve (hasta las 23:59 del día siguiente), en cinco etapas explícitas.** La nota técnica sigue estas cinco etapas, con un subtítulo para cada una (son las mismas de la sección 3.6 del borrador):

1. **Defina el problema con sus datos.** Qué decisión hay que tomar, para qué variable o índice, en qué provincia y con qué restricción. Cite su tabla de métricas y de extremos (`RD3_02`) y sus versiones de los extremos (`RD3_03`).
2. **Genere al menos tres alternativas.** Por ejemplo: el mejor modelo, el promedio de los tres mejores, el conjunto completo con su rango, o una versión con downscaling.
3. **Decida con criterios explícitos.** Escriba los criterios (qué métrica, qué variable, qué peso) **antes** de elegir. Para comprobar la decisión, vuelva a ordenar los modelos en `RD3_02` con el criterio que exige el caso (por ejemplo, solo el Rx1day o solo la respuesta a El Niño) y compare el orden con el de su capítulo.
4. **Anticipe las consecuencias.** Qué pasa si se equivoca (subestimar o sobrestimar), quién se vería afectado y qué advertencia debe acompañar al resultado.
5. **Diga cómo se aplica.** Quién usa el resultado, en qué instrumento (plan de reducción de riesgos, PDOT, norma de diseño) y cómo comunica la incertidumbre.

**La figura** de la nota técnica es la comparación que sostiene la decisión: el ranking con el criterio del caso, o las versiones del clima de la alternativa elegida.

## 5. Atención a las observaciones del borrador

Cada observación del docente (O1, O2, …) se responde en una fila del anexo C:

| N.º | Observación del docente | Qué se cambió | Dónde (sección y página) |
|---|---|---|---|
| O1 | El ciclo anual de la lluvia se describe sin cifras | Se agregaron los meses y el sesgo de cada modelo en febrero y marzo, con la Tabla 2.2 | 2.2, p. 5 |
| O2 | El 3,00 °C de E2 se presenta como un resultado del modelo | Se explicó que es la calibración y se agregó la comparación con E3, E4 y E5 | 1.2, p. 3 |

*Ejemplos ilustrativos.* **Cuenta como atendida** una observación cuyo cambio está en la sección y página que indica la fila, o cuya discrepancia está argumentada con un dato de sus archivos. Si no está de acuerdo con una observación, dígalo en la fila y argumente así. Si el borrador recibió menos de 3 observaciones, el criterio 7 vale Logrado si están todas atendidas e Inicial si no. Si no entregó el borrador, no tiene observaciones que atender y el criterio 7 vale 0.

## 6. Presentación y modalidad de contingencia

| Aspecto | Presencial o virtual | Contingencia (sin clase por inundación, cortes de energía o fuerza mayor) |
|---|---|---|
| Caso | Se publica en el aula virtual a las 08:00 del día de la sumativa; la nota técnica se sube hasta las 23:59 del día siguiente | Se publica igual; la nota técnica se sube en 24 horas desde que se restablece el servicio |
| Presentación | 8 minutos por equipo (4 por integrante) y 3 de preguntas, en la sesión de 10:00 a 12:00, en el orden que publica el docente | Un video de 4 minutos por integrante (con el teléfono basta) y una llamada breve de preguntas que el docente agenda; si no hay conexión, respuestas escritas a 3 preguntas enviadas por el docente |
| Estructura sugerida | El modelo más simple y la amenaza (1,5 min) · los modelos frente a la provincia: medias, extremos y El Niño (3 min) · downscaling de los extremos (2 min) · qué modelos y qué método usarán en la Unidad IV (1,5 min) | La misma, repartida entre los dos videos |
| Apoyo visual | 6 a 8 diapositivas, una idea y una figura por diapositiva | Las mismas diapositivas, mostradas en el video |

## 7. Rúbrica (8,00 puntos)

Ocho criterios de **1,00 punto** cada uno, con cinco niveles de logro. La nota se obtiene **sumando los ocho criterios**. Los criterios 1 a 7 son del equipo; el criterio 8 es individual. Se asigna el nivel con la misma regla de la [guía formativa](guia_formativa.md#5-rúbrica-200-puntos): *Logrado*, cumple todos los elementos (a), (b), (c)…; *Suficiente*, falta uno; *En proceso*, faltan dos o tres o comete uno de los errores de esa columna; *Inicial*, faltan más de tres.

| Criterio | Logrado (1,00) | Suficiente (0,75) | En proceso (0,50) | Inicial (0,25) | No presenta (0) |
|---|---|---|---|---|---|
| **1. Fundamento y simulación histórica** (introducción y secciones 1 y 2) | (a) el modelo más simple explicado con los números del registro (CO₂, retroalimentaciones, inercia y Rx1day con sus supuestos); (b) los modelos CMIP6 descritos (centro, resolución); (c) su ciclo anual y su climatología 1995–2014 comparados con la observación con números; (d) una causa física de los errores | Falta uno, o la lectura es general sin cifras | Faltan dos o tres, o figuras sin lectura, o presenta el 3,00 °C de E2 como un descubrimiento | Solo figuras o tablas copiadas | No se presenta |
| **2. Evaluación de los modelos** (sección 3) | (a) las métricas en las medias (sesgo, RMSE, correlación) sobre la climatología 1995–2014, con su fórmula y su unidad; (b) los extremos (Rx1day, R95p, CDD) de los modelos comparados con ERA5 y CORe en 1995–2014, con números y con la advertencia de escala (celda frente a estación); (c) el factor de El Niño de cada modelo, calculado con **sus propios** años de El Niño, frente al observado; (d) el ranking para la amenaza explicado y contrastado con el de las medias; (e) distingue el error de un modelo de la dispersión entre modelos, con un número de cada uno | Falta uno de los elementos (a) a (e), o uno está sin interpretar | Faltan dos o tres elementos (por ejemplo, solo las medias); o lee una correlación alta como «sin error»; o usa los años de El Niño observados para el modelo | Solo la tabla o el ranking | No se presenta |
| **3. Downscaling y corrección de sesgo** (sección 4; `RD3_03`, paso 4 de la práctica) | (a) las tres versiones (CMIP6 sin ajustar, CORDEX y corrección con la estación) y NEX-GDDP comparadas con la observación, con números, en el Rx1day y el R95p; (b) explica qué hace cada método; (c) qué gana y qué arriesga cada uno (por ejemplo, que la corrección de sesgo no arregla un ciclo anual mal simulado); (d) advierte que CORDEX está forzado por modelos de CMIP5 y que sus corridas históricas terminan en 2005 (se compara 1986–2005) | Falta uno: por ejemplo, un método sin interpretar o sin la advertencia sobre CORDEX | Faltan dos o tres, o presenta las versiones sin decir cuál se parece más a la observación ni por qué | Solo las figuras | No se presenta |
| **4. Discusión, selección de modelos y conclusiones** (sección 5) | (a) elige los modelos y el método para la Unidad IV con criterios explícitos y sus métricas; (b) discute al menos tres limitaciones de su análisis; (c) explica qué implica para la amenaza y las medidas del capítulo 2; (d) las conclusiones responden la pregunta del capítulo | Falta uno (por ejemplo, sin limitaciones o sin el vínculo con el capítulo 2) | Faltan dos o tres, o las conclusiones repiten resultados sin decidir | Afirmaciones generales sin vínculo con su análisis | No se presenta |
| **5. Forma, reproducibilidad y evidencia de la TAC** (todo el documento; anexos A y B) | (a) figuras y tablas numeradas, con título, unidad y fuente, leídas en el texto; (b) respuestas de los cuadernos integradas; (c) citas APA 7; (d) anexo A con el registro completo; (e) anexo B con métricas, enlaces a los cuadernos de los dos integrantes, lista de archivos y declaración de IA; (f) los números coinciden con los archivos | Falta uno | Faltan dos o tres, o varias figuras sin fuente o unidad | No se puede rastrear de dónde sale cada número | Sin anexos y sin formato mínimo |
| **6. Habilidad blanda: resolución de problemas complejos** (nota técnica del caso) | Sigue las cinco etapas: (a) define el problema con sus datos; (b) genera al menos tres alternativas; (c) decide con criterios escritos antes de elegir y lo comprueba con su cuaderno; (d) anticipa consecuencias (qué pasa si se equivoca y a quién afecta); (e) dice quién lo aplica, en qué instrumento y cómo comunica la incertidumbre | Falta una de las etapas, o una es débil (por ejemplo, alternativas que no son reales) | Faltan dos o tres etapas, o decide sin criterios explícitos o sin usar su análisis | Respuesta general que serviría para cualquier provincia | No presenta la nota técnica |
| **7. Atención a las observaciones del borrador** (anexo C) | Todas las observaciones atendidas | 75 % o más atendidas | Al menos la mitad atendidas | Menos de la mitad, o matriz sin cambios verificables | Sin matriz o sin borrador previo |
| **8. Presentación** (oral; individual: cada integrante recibe su propia nota) | (a) termina en 4 ± 0,5 min; (b) las diapositivas tienen una idea y una figura cada una, con su fuente; (c) responde las 2 preguntas del docente con un número de su provincia, incluida una sobre la parte del otro integrante; (d) distingue el error de un modelo de la incertidumbre entre modelos | Falta uno: por ejemplo, hasta 2 min de exceso, o una respuesta sin número | Faltan dos o tres, o lee el texto de las diapositivas más de la mitad del tiempo | No responde ninguna pregunta | No se presenta |

**Penalizaciones** (se descuentan del total; la nota mínima es 0): documento fuera de plazo sin justificación, 0,50 por día; números que no corresponden a los productos de los cuadernos de la provincia declarada, el criterio afectado se califica como «Inicial»; texto copiado sin cita, según el reglamento de la ESPAM MFL. En la modalidad de contingencia, los plazos se cuentan desde que se restablece el servicio, con la justificación correspondiente.

**Nota de cada integrante** = criterios 1 a 7 (comunes al equipo) + su criterio 8. Si un integrante no aportó, el docente puede calificar el caso (criterio 6) por separado, a partir de las preguntas de la presentación.

## 8. Qué discutir según la región de su provincia

Es un punto de partida: contrástelo **con sus resultados**.

| Región | Puntos de partida para la discusión |
|---|---|
| Costa | La doble zona de convergencia intertropical (doble ZCIT) de muchos modelos y su efecto en la lluvia de la costa; el papel de El Niño, que los modelos reproducen de forma desigual; la franja costera mezclada con el mar en celdas de ~100 km |
| Sierra | El relieve que los modelos globales suavizan: valles y laderas quedan en la misma celda, con sesgos de temperatura de varios grados; ahí el downscaling cambia más el resultado |
| Amazonía | Lluvia convectiva casi todo el año; los modelos suelen fallar en la estacionalidad y en la intensidad diaria; pocas estaciones para verificar |
| Galápagos | Las islas son más pequeñas que una celda de modelo: casi todo es océano; la comparación con una estación debe hacerse con mucho cuidado y declararlo |

## 9. Antes de entregar

Revise la [lista de verificación](capitulo-3_plantilla.md#lista-de-verificación-antes-de-entregar) de la plantilla, columna «Definitivo», y que cada observación del borrador tenga su fila en el anexo C.

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
