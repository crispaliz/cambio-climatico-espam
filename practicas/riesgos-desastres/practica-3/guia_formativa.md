# Guía de la evaluación formativa — Capítulo 3 (borrador)

**Cambio Climático · Ingeniería en Riesgos de Desastres · ESPAM MFL** · Guía CC-IRD-C3-F · Versión 1.0 · diciembre de 2026

| | |
|---|---|
| Unidad | Unidad III. Fundamentos del modelado de sistemas climáticos |
| Resultado de aprendizaje | **RA C.** Comparar los fundamentos, alcances y limitaciones de los principales modelos climáticos utilizados en la simulación de escenarios de cambio climático |
| Contenidos que evalúa | 3.1 Tipos de modelos y parametrizaciones · 3.2 Escenarios e incertidumbre · 3.4 Fuentes de datos para la modelación y evaluación de modelos (el 3.3, downscaling, se evalúa en el definitivo) |
| Práctica que la sustenta | Práctica 3, pasos 1 a 2: `RD3_01_balance_energia`, `RD3_02_evaluacion_modelos`, cada uno con su guía |
| Producto | Borrador del capítulo 3: introducción, secciones 1 a 3 y anexos A y B, según la [plantilla](capitulo-3_plantilla.md) |
| Trabajo | En equipo de dos, la misma provincia de las prácticas 1 y 2 |
| Tipo | Formativa: revisión preliminar con retroalimentación para el capítulo definitivo |
| Valor | **2,00 puntos**: 5 criterios de 0,40, con 5 niveles de logro |
| Entrega | Hasta el **domingo 20 de diciembre de 2026, 23:59**, o la fecha que fije el docente en el aula virtual. Si un cuaderno de la práctica se publica después de la clase prevista, el plazo del borrador se corre hasta 5 días después de su publicación, y el aula virtual lo anuncia |
| Retroalimentación | Observaciones numeradas (O1, O2, …) el lunes 21 de diciembre |
| Docente | Ing. Cristian Omar Paliz Acosta, MSc. |

## 1. Para qué sirve esta evaluación

El capítulo 3 responde una pregunta: **¿Qué modelos climáticos reproducen mejor la amenaza de mi provincia (lluvia, extremos y El Niño), cuánto se equivocan y cuáles conviene usar para proyectarla en la Unidad IV?**

El borrador no busca un texto pulido. Es una **revisión preliminar** que comprueba cuatro cosas:
1. Que el equipo ejecutó bien los cuadernos de la Práctica 3 (la misma provincia, sin avisos pendientes).
2. Que **entiende el modelo más simple**: de dónde sale el calentamiento y por qué los modelos no coinciden.
3. Que **compara los modelos con números**: cuánto se equivoca cada uno, en qué variable y en qué meses.
4. Que **lee cada figura correctamente** y no confunde las métricas.

El docente devuelve observaciones numeradas (O1, O2, …). Atenderlas es un criterio de la [evaluación sumativa](guia_sumativa.md) (criterio 7, 1 punto).

## 2. Qué se entrega

| Elemento | Detalle |
|---|---|
| Archivo | **Un solo PDF por equipo**, generado desde Word o Google Docs |
| Nombre | `CC-IRD-C3_borrador_<provincia>_<apellido1>-<apellido2>.pdf` (ejemplo: `CC-IRD-C3_borrador_manabi_mendoza-zambrano.pdf`) |
| Portada | Asignatura, título del capítulo, provincia, integrantes y fecha |
| Contenido | Introducción, secciones 1 a 3 de la plantilla con sus figuras y tablas, las **respuestas a las preguntas de los cuadernos integradas en el texto**, y los anexos A y B |
| Extensión | 6 a 9 páginas sin portada ni anexos; letra de 11 puntos, interlineado 1,15 |
| No se entrega aún | Secciones 4 (downscaling) y 5 (discusión y conclusiones) y anexo C: van en el definitivo |
| Uso de IA | Permitido como apoyo si se declara en el anexo B (herramienta y para qué). Los números y su lectura deben ser del equipo |

## 3. Antes de escribir: verifique sus corridas

| Revise | Dónde lo ve | Si no está bien |
|---|---|---|
| La misma provincia en todos los cuadernos y en el capítulo 1 | Celda 1 de cada cuaderno y nombre de la carpeta `practica-3/<provincia>` | Vuelva a ejecutar con la provincia correcta; no mezcle productos de provincias distintas |
| Registro de simulaciones completo | `RD3_01_registro_simulaciones_<provincia>.csv`: filas E0 a E8 y al menos una propia (P1) con su «por qué» | Ejecute de nuevo las secciones 4 y 5 de `RD3_01` |
| Rx1day del capítulo 1 con fuente | `RD3_01_rx1day_clausius_clapeyron_<provincia>.csv` y `RD3_01_metadatos.json` | Complete la sección 7 de `RD3_01`: el valor de `RD1_02` y su fuente |
| Avisos «⚠ Falta…» | Salida de cada celda de los cuadernos | Atienda cada aviso o explíquelo en el texto |
| Los modelos y el periodo de la comparación | Cuaderno `RD3_02` | El cuaderno recalcula la observación para 1995–2014; no compare con la climatología 1981–2024 del capítulo 1. Si su estación tiene menos de 15 años completos en 1995–2014, use ERA5 y dígalo |
| Los dos integrantes obtienen lo mismo | Compare los CSV de los dos Drive | Copien la versión oficial a las dos carpetas |

## 4. Qué debe mostrar cada sección

Esta tabla repite los elementos de «Logrado» de la rúbrica. Las definiciones y fórmulas de cada término están en el [glosario de la plantilla](capitulo-3_plantilla.md#glosario-y-fórmulas).

| Sección | Lo mínimo que se revisa | Preguntas que integra |
|---|---|---|
| **Introducción** | La pregunta del capítulo; qué datos del capítulo 1 sirven de referencia (variables, periodo y fuente) | — |
| **1. El modelo más simple** | La ecuación con cada término explicado; E2 frente a E3 con números; E4 y E5 como incertidumbre de modelo; la inercia del océano y su implicación para los plazos; el Rx1day escalado con sus supuestos; qué no tiene el modelo | `RD3_01`, preguntas 1–7 |
| **2. Los modelos CMIP6 frente a su provincia** | Tabla de modelos usados (nombre, centro, resolución); figuras del ciclo anual y de la climatología de los modelos frente a ERA5 y la estación, leídas con números (qué meses y cuánto se equivocan) | `RD3_02` |
| **3. Evaluación para la amenaza: medias, extremos y El Niño** | (a) las métricas en las medias (sesgo, RMSE, correlación) sobre la climatología 1995–2014, con su fórmula y su unidad; (b) los extremos (Rx1day, R95p, CDD) de los modelos comparados con ERA5 y CORe en 1995–2014, con números y con la advertencia de escala (celda frente a estación); (c) el factor de El Niño de cada modelo, calculado con **sus propios** años de El Niño, frente al observado; (d) el ranking para la amenaza explicado y contrastado con el de las medias | `RD3_02` |
| **3.5 Incertidumbre** (criterio 4) | Por qué los modelos no coinciden; la diferencia entre el sesgo de un modelo y la dispersión entre modelos; dos limitaciones de su comparación | Sección 1 (E4 y E5) |
| **Anexo A** | Registro de simulaciones completo | — |
| **Anexo B** | Tabla de métricas; enlaces a los cuadernos de los dos integrantes; lista de archivos; declaración de IA | — |

## 5. Rúbrica (2,00 puntos)

Cinco criterios de **0,40 puntos** cada uno, con cinco niveles de logro. La nota se obtiene **sumando los cinco criterios**. La nota es del equipo.

| Criterio | Logrado (0,40) | Suficiente (0,30) | En proceso (0,20) | Inicial (0,10) | No presenta (0) |
|---|---|---|---|---|---|
| **1. El modelo más simple** (sección 1; `RD3_01`) | (a) explica cada término de la ecuación y el equilibrio; (b) usa los números del registro para separar el efecto del CO₂ (E3) del de las retroalimentaciones (E2); (c) interpreta E4 y E5 como incertidumbre de modelo; (d) explica la inercia del océano y presenta el Rx1day escalado con sus supuestos (línea base, ΔT global, solo efecto termodinámico); (e) nombra lo que el modelo no tiene; el anexo A tiene P1 y P2 | Falta uno de los elementos (a) a (e) | Faltan dos o tres, o presenta el 3,00 °C de E2 como un descubrimiento del modelo | Faltan más de tres: copia la ecuación o las gráficas sin explicarlas | No presenta la sección |
| **2. Los modelos CMIP6 frente a su provincia** (sección 2; `RD3_02`) | (a) tabla de modelos con nombre, centro y resolución; (b) ciclo anual y climatología 1995–2014 de los modelos frente a ERA5 y la estación, leídos con números (qué meses, cuánto y en qué dirección se equivocan); (c) una causa física del error (resolución, relieve, costa, doble ZCIT) | Falta uno de los elementos, o la lectura es general («subestiman la lluvia») sin meses ni cifras | Faltan dos o más, o compara periodos distintos sin advertirlo | Solo la lista de modelos | No presenta la sección |
| **3. Evaluación para la amenaza: medias, extremos y El Niño** (sección 3; `RD3_02`) | (a) las métricas en las medias (sesgo, RMSE, correlación) sobre la climatología 1995–2014, con su fórmula y su unidad; (b) los extremos (Rx1day, R95p, CDD) de los modelos comparados con ERA5 y CORe en 1995–2014, con números y con la advertencia de escala (celda frente a estación); (c) el factor de El Niño de cada modelo, calculado con **sus propios** años de El Niño, frente al observado; (d) el ranking para la amenaza explicado y contrastado con el de las medias | Falta uno de los elementos (a) a (d), o uno está sin interpretar | Faltan dos o tres elementos (por ejemplo, solo las medias); o lee una correlación alta como «sin error»; o usa los años de El Niño observados para el modelo | Faltan más de tres: solo la tabla o el ranking copiados | No presenta la sección |
| **4. Incertidumbre y limitaciones** (sección 3.5, con apoyo de la sección 1) | (a) explica por qué los modelos no coinciden: en el clima actual, por resolución y parametrizaciones; en el calentamiento futuro, por las retroalimentaciones (E4 y E5 del paso 1); (b) distingue el error de un modelo (sesgo) de la dispersión entre modelos, con un número de cada uno; (c) nombra al menos dos limitaciones de su propia comparación (periodo, una estación, reanálisis como «observación», resolución, escala de los extremos) | Falta uno de los elementos, o la incertidumbre está explicada en general, sin sus números | Menciona «incertidumbre» sin explicar su origen | Afirma que un modelo es «el correcto» sin matices | No aborda la incertidumbre |
| **5. Forma, reproducibilidad y evidencia de la TAC** (todo el documento; anexos A y B) | (a) figuras y tablas numeradas, con título, unidad y fuente, citadas antes de aparecer; (b) respuestas de los cuadernos integradas; (c) citas APA 7; (d) anexo A con el registro completo; (e) anexo B con la tabla de métricas, los enlaces a los cuadernos de los dos integrantes, la lista de archivos y la declaración de IA; (f) los números coinciden con los archivos | Falta uno de los elementos (a) a (f), o el anexo B tiene los cuadernos de un solo integrante | Faltan dos o tres, o varias figuras sin fuente o unidad | No se puede rastrear de dónde sale cada número | Sin anexos y sin formato mínimo |


**Cómo se asigna el nivel.** Se asigna un solo nivel por criterio. Los elementos de «Logrado» están numerados (a), (b), (c)… para poder contarlos: *Logrado*, cumple todos; *Suficiente*, falta uno; *En proceso*, faltan dos o tres, o comete uno de los errores de esa columna; *Inicial*, faltan más de tres; *No presenta*, la parte no existe. Si coinciden un error y omisiones, vale el nivel más bajo de los dos. Un elemento «sin interpretar» (la figura o el número está, pero no se lee en el texto) cuenta como faltante.

**Penalizaciones** (se descuentan del total del borrador; la nota mínima es 0):

- Entrega fuera de plazo sin justificación: 0,20 por día. No se reciben borradores después de la devolución de observaciones. En la modalidad de contingencia, el plazo se cuenta desde que se restablece el servicio, con la justificación correspondiente.
- Productos de una provincia distinta a la declarada: el criterio afectado se califica como «Inicial».
- Registro de simulaciones sin experimento propio (P1 y P2, uno por integrante): el criterio 1 no supera «Suficiente».

## 6. Ejemplos de lo que distingue cada nivel

**Criterio 1, el modelo más simple.**

- *Inicial:* «El CO₂ calienta la Tierra.»
- *En proceso:* «Al duplicar el CO₂ el modelo calcula que la Tierra se calienta 3 °C.» (Presenta como resultado lo que es una calibración.)
- *Logrado:* «Duplicar el CO₂ añade 3,71 W/m². Sin retroalimentaciones, la Tierra solo se calienta 1,11 °C (E3); con la sensibilidad central del IPCC, 3,00 °C (E2). Ese 3,00 °C no lo descubre el modelo: se calibra con la sensibilidad elegida. Lo que sí muestra es que el mismo forzamiento da de 2,50 a 4,00 °C según las retroalimentaciones (E4 y E5), y esa es la razón principal por la que los modelos CMIP6 no coinciden en **cuánto se calentará el planeta** (en CMIP6 la sensibilidad va de 1,8 a 5,6 °C). Los errores en el clima actual de mi provincia, en cambio, se deben sobre todo a la resolución y a las parametrizaciones (sección 2).»

**Criterio 3, la lectura de una métrica.** *(números ilustrativos)*

- *Inicial:* «El modelo A tiene correlación 0,95, así que es el mejor.»
- *En proceso:* «El modelo A tiene la correlación más alta (0,95) y el menor error.»
- *Logrado:* «El modelo A reproduce la forma del ciclo anual de la lluvia (correlación 0,95), pero en su climatología 1995–2014 subestima la lluvia de febrero y marzo en 110 mm/mes (sesgo −38 %). Una correlación alta indica que **los meses suben y bajan a la vez** que en la observación, no que los valores sean correctos: por eso su RMSE (72 mm/mes) es mayor que el del modelo B (48 mm/mes), que tiene correlación 0,90 y casi no tiene sesgo.»

## 7. Cómo se devuelve la retroalimentación

El docente devuelve el borrador el lunes 21 de diciembre, con la nota de cada criterio y observaciones numeradas por sección (O1, O2, …). Cada observación se responde en el **anexo C** del capítulo definitivo: qué se cambió y dónde, o por qué no se cambió, argumentado con los datos (ver la [guía sumativa](guia_sumativa.md#4-atención-a-las-observaciones-del-borrador)).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
