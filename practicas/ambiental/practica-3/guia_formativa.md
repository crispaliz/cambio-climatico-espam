# Guía de la evaluación formativa — Capítulo 3 (borrador)

**Cambio Climático · Ingeniería Ambiental · ESPAM MFL** · Guía CC-IAM-C3-F · Versión 1.0 · diciembre de 2026

| | |
|---|---|
| Unidad | Unidad III. Fundamentos del modelado de sistemas climáticos |
| Resultado de aprendizaje | **RA C.** Comparar los fundamentos, alcances y limitaciones de los principales modelos climáticos utilizados en la simulación de escenarios de cambio climático |
| Contenidos que evalúa | 3.1 Tipos de modelos y parametrizaciones · 3.2 Escenarios e incertidumbre · 3.4 Fuentes de datos para la modelación y evaluación de modelos (el 3.3, downscaling, se evalúa en el definitivo) |
| Práctica que la sustenta | Práctica 3, pasos 1 a 3: `IA3_01_balance_energia`, `IA3_02_historico_cmip6`, `IA3_03_evaluacion_modelos`, cada uno con su guía |
| Producto | Borrador del capítulo 3: introducción, secciones 1 a 3 y anexos A y B, según la [plantilla](capitulo-3_plantilla.md) |
| Trabajo | Individual, la misma provincia de las prácticas 1 y 2 |
| Tipo | Formativa: revisión preliminar con retroalimentación para el capítulo definitivo |
| Valor | **2,00 puntos**: 5 criterios de 0,40, con 5 niveles de logro |
| Entrega | Hasta el **domingo 27 de diciembre de 2026, 23:59**, o la fecha que fije el docente en el aula virtual. Si un cuaderno de la práctica se publica después de la clase prevista, el plazo del borrador se corre hasta 5 días después de su publicación, y el aula virtual lo anuncia |
| Retroalimentación | Observaciones numeradas (O1, O2, …) el martes 29 de diciembre |
| Docente | Ing. Cristian Omar Paliz Acosta, MSc. |

## 1. Para qué sirve esta evaluación

El capítulo 3 responde una pregunta: **¿Qué modelos climáticos representan mejor el clima de mi provincia, cuánto se equivocan y cuáles conviene usar para estudiar sus impactos ambientales en la Unidad IV?**

El borrador no busca un texto pulido. Es una **revisión preliminar** que comprueba cuatro cosas:
1. Que ejecutó bien los cuadernos de la Práctica 3 (la misma provincia, sin avisos pendientes).
2. Que **entiende el modelo más simple**: de dónde sale el calentamiento y por qué los modelos no coinciden.
3. Que **compara los modelos con números**: cuánto se equivoca cada uno, en qué variable y en qué meses.
4. Que **lee cada figura correctamente** y no confunde las métricas.

El docente devuelve observaciones numeradas (O1, O2, …). Atenderlas es un criterio de la [evaluación sumativa](guia_sumativa.md) (criterio 7, 1 punto).

## 2. Qué se entrega

| Elemento | Detalle |
|---|---|
| Archivo | **Un solo PDF**, generado desde Word o Google Docs |
| Nombre | `CC-IAM-C3_borrador_<provincia>_<apellido>.pdf` (ejemplo: `CC-IAM-C3_borrador_manabi_mendoza.pdf`) |
| Portada | Asignatura, título del capítulo, provincia, estudiante y fecha |
| Contenido | Introducción, secciones 1 a 3 de la plantilla con sus figuras y tablas, las **respuestas a las preguntas de los cuadernos integradas en el texto**, y los anexos A y B |
| Extensión | 6 a 9 páginas sin portada ni anexos; letra de 11 puntos, interlineado 1,15 |
| No se entrega aún | Secciones 4 (downscaling) y 5 (discusión y conclusiones) y anexo C: van en el definitivo |
| Uso de IA | Permitido como apoyo si se declara en el anexo B (herramienta y para qué). Los números y su lectura deben ser suyos |

## 3. Antes de escribir: verifique sus corridas

| Revise | Dónde lo ve | Si no está bien |
|---|---|---|
| La misma provincia en todos los cuadernos y en el capítulo 1 | Celda 1 de cada cuaderno y nombre de la carpeta `practica-3/<provincia>` | Vuelva a ejecutar con la provincia correcta; no mezcle productos de provincias distintas |
| Registro de simulaciones completo | `IA3_01_registro_simulaciones_<provincia>.csv`: filas E0 a E8 y al menos una propia (P1) con su «por qué» | Ejecute de nuevo las secciones 4 y 5 de `IA3_01` |
| Cambios de uso del suelo con fuente | `IA3_01_uso_suelo_<provincia>.csv` y `IA3_01_metadatos.json` | Complete la sección 7 de `IA3_01`: el área y la fuente de cada cambio |
| Avisos «⚠ Falta…» | Salida de cada celda de los cuadernos | Atienda cada aviso o explíquelo en el texto |
| Los modelos y el periodo de la comparación | Cuaderno `IA3_02` | El cuaderno recalcula la observación para 1995–2014; no compare con la climatología 1981–2024 del capítulo 1. Si su estación tiene menos de 15 años completos en 1995–2014, use ERA5 y dígalo |


## 4. Qué debe mostrar cada sección

Esta tabla repite los elementos de «Logrado» de la rúbrica. Las definiciones y fórmulas de cada término están en el [glosario de la plantilla](capitulo-3_plantilla.md#glosario-y-fórmulas).

| Sección | Lo mínimo que se revisa | Preguntas que integra |
|---|---|---|
| **Introducción** | La pregunta del capítulo; qué datos del capítulo 1 sirven de referencia (variables, periodo y fuente) | — |
| **1. El modelo más simple** | La ecuación con cada término explicado; E2 frente a E3 con números; E4 y E5 como incertidumbre de modelo; el albedo planetario y el del uso del suelo de su provincia (local frente a global); qué no tiene el modelo | `IA3_01`, preguntas 1–8 |
| **2. Los modelos CMIP6 frente a su provincia** | Tabla de modelos usados (nombre, centro, resolución); figuras del ciclo anual y de la climatología de los modelos frente a ERA5 y la estación, leídas con números (qué meses y cuánto se equivocan); lo que dice el Atlas del IPCC para la región NWS | `IA3_02` |
| **3. Evaluación de los modelos: métricas y ranking** | (a) las cuatro métricas (sesgo, RMSE, correlación, variabilidad) sobre la climatología 1995–2014, por modelo y variable, cada una **con su fórmula y su unidad**; (b) el diagrama de Taylor leído (qué modelo está más cerca de la observación y por qué); (c) el ranking explicado por la métrica o la variable que lo decide; (d) al menos un modelo bueno en una variable y malo en otra, nombrado con sus números | `IA3_03` |
| **3.4 Incertidumbre** (criterio 4) | Por qué los modelos no coinciden; la diferencia entre el sesgo de un modelo y la dispersión entre modelos; dos limitaciones de su comparación | Sección 1 (E4 y E5) |
| **Anexo A** | Registro de simulaciones completo | — |
| **Anexo B** | Tabla de métricas; enlaces a los cuadernos; lista de archivos; declaración de IA | — |

## 5. Rúbrica (2,00 puntos)

Cinco criterios de **0,40 puntos** cada uno, con cinco niveles de logro. La nota se obtiene **sumando los cinco criterios**.

| Criterio | Logrado (0,40) | Suficiente (0,30) | En proceso (0,20) | Inicial (0,10) | No presenta (0) |
|---|---|---|---|---|---|
| **1. El modelo más simple** (sección 1; `IA3_01`) | (a) explica cada término de la ecuación y el equilibrio; (b) usa los números del registro para separar el efecto del CO₂ (E3) del de las retroalimentaciones (E2); (c) interpreta E4 y E5 como incertidumbre de modelo; (d) distingue el albedo planetario del de superficie y el efecto local del global en su provincia, sin concluir que deforestar enfría; (e) nombra lo que el modelo no tiene | Falta uno de los elementos (a) a (e) | Faltan dos o tres, o presenta el 3,00 °C de E2 como un descubrimiento del modelo | Faltan más de tres: copia la ecuación o las gráficas sin explicarlas | No presenta la sección |
| **2. Los modelos CMIP6 frente a su provincia** (sección 2; `IA3_02`) | (a) tabla de modelos con nombre, centro y resolución; (b) ciclo anual y climatología 1995–2014 de los modelos frente a ERA5 y la estación, leídos con números (qué meses, cuánto y en qué dirección se equivocan); (c) una causa física del error (resolución, relieve, costa, doble ZCIT); (d) el Atlas del IPCC para la región NWS resumido (mediana y rango) con su fuente | Falta uno de los elementos, o la lectura es general («subestiman la lluvia») sin meses ni cifras | Faltan dos o más, o compara periodos distintos sin advertirlo | Solo la lista de modelos | No presenta la sección |
| **3. Evaluación de los modelos: métricas y ranking** (sección 3; `IA3_03`) | (a) las cuatro métricas (sesgo, RMSE, correlación, variabilidad) sobre la climatología 1995–2014, por modelo y variable, cada una **con su fórmula y su unidad**; (b) el diagrama de Taylor leído (qué modelo está más cerca de la observación y por qué); (c) el ranking explicado por la métrica o la variable que lo decide; (d) al menos un modelo bueno en una variable y malo en otra, nombrado con sus números | Falta uno de los elementos (a) a (d), o uno está sin interpretar | Faltan dos o tres elementos, o confunde las métricas (por ejemplo, lee una correlación alta como «sin error», o compara años concretos del modelo con los observados) | Faltan más de tres: solo la tabla o el ranking copiados | No presenta la sección |
| **4. Incertidumbre y limitaciones** (sección 3.4, con apoyo de la sección 1) | (a) explica por qué los modelos no coinciden: en el clima actual, por resolución y parametrizaciones; en el calentamiento futuro, por las retroalimentaciones (E4 y E5 del paso 1); (b) distingue el error de un modelo (sesgo) de la dispersión entre modelos, con un número de cada uno; (c) nombra al menos dos limitaciones de su propia comparación (periodo, una estación, reanálisis como «observación», resolución) | Falta uno de los elementos, o la incertidumbre está explicada en general, sin sus números | Menciona «incertidumbre» sin explicar su origen | Afirma que un modelo es «el correcto» sin matices | No aborda la incertidumbre |
| **5. Forma, reproducibilidad y evidencia de la TAC** (todo el documento; anexos A y B) | (a) figuras y tablas numeradas, con título, unidad y fuente, citadas antes de aparecer; (b) respuestas de los cuadernos integradas; (c) citas APA 7; (d) anexo A con el registro completo; (e) anexo B con la tabla de métricas, los enlaces a los cuadernos, la lista de archivos y la declaración de IA; (f) los números coinciden con los archivos | Falta uno de los elementos (a) a (f) | Faltan dos o tres, o varias figuras sin fuente o unidad | No se puede rastrear de dónde sale cada número | Sin anexos y sin formato mínimo |


**Cómo se asigna el nivel.** Se asigna un solo nivel por criterio. Los elementos de «Logrado» están numerados (a), (b), (c)… para poder contarlos: *Logrado*, cumple todos; *Suficiente*, falta uno; *En proceso*, faltan dos o tres, o comete uno de los errores de esa columna; *Inicial*, faltan más de tres; *No presenta*, la parte no existe. Si coinciden un error y omisiones, vale el nivel más bajo de los dos. Un elemento «sin interpretar» (la figura o el número está, pero no se lee en el texto) cuenta como faltante.

**Penalizaciones** (se descuentan del total del borrador; la nota mínima es 0):

- Entrega fuera de plazo sin justificación: 0,20 por día. No se reciben borradores después de la devolución de observaciones. En la modalidad de contingencia, el plazo se cuenta desde que se restablece el servicio, con la justificación correspondiente.
- Productos de una provincia distinta a la declarada: el criterio afectado se califica como «Inicial».
- Registro de simulaciones sin experimento propio (P1): el criterio 1 no supera «Suficiente».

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

El docente devuelve el borrador el martes 29 de diciembre, con la nota de cada criterio y observaciones numeradas por sección (O1, O2, …). Cada observación se responde en el **anexo C** del capítulo definitivo: qué se cambió y dónde, o por qué no se cambió, argumentado con los datos (ver la [guía sumativa](guia_sumativa.md#4-atención-a-las-observaciones-del-borrador)).

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
