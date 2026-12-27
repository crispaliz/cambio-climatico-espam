# Guía de la evaluación formativa — Capítulo 3 (borrador)

**Cambio Climático · Ingeniería en Riesgos de Desastres · ESPAM MFL** · Guía CC-IRD-C3-F · Versión 1.1 · diciembre de 2026

| | |
|---|---|
| Unidad | Unidad III. Fundamentos del modelado de sistemas climáticos |
| Resultado de aprendizaje | **RA C.** Comparar los fundamentos, alcances y limitaciones de los principales modelos climáticos utilizados en la simulación de escenarios de cambio climático |
| Contenidos que evalúa | 3.1 Tipos de modelos y parametrizaciones · 3.2 Escenarios e incertidumbre · 3.4 Fuentes de datos para la modelación y evaluación de modelos (el 3.3, downscaling, se evalúa en el definitivo) |
| Habilidad blanda evaluada | **Resolución de problemas complejos** (criterio 4): la decisión preliminar de qué modelos usar para proyectar la amenaza, razonada en cinco etapas (sección 3.6 del capítulo) |
| Práctica que la sustenta | Práctica 3, pasos 1 a 3: `RD3_01_balance_energia` (paso 1) y `RD3_02_evaluacion_modelos` (pasos 2 y 3), cada uno con su guía: [guia_RD3_01](guia_RD3_01.md) y [guia_RD3_02](guia_RD3_02.md) |
| Producto | **Borrador del trabajo final** de la unidad: el capítulo 3 con la introducción, las secciones 1 a 3 (incluida la 3.6) y los anexos A y B, según la [plantilla](capitulo-3_plantilla.md) |
| Trabajo | En equipo de dos, la misma provincia de las prácticas 1 y 2 |
| Tipo | Formativa: revisión preliminar con retroalimentación para el capítulo definitivo |
| Valor | **2,00 puntos**: 5 criterios de 0,40, con 5 niveles de logro |
| Entrega | Hasta el **domingo 20 de diciembre de 2026, 23:59**, en el aula virtual. Si un cuaderno de la práctica se publica después de la clase prevista, el plazo del borrador se corre hasta 5 días después de su publicación, y el aula virtual lo anuncia |
| Retroalimentación | Nota por criterio y observaciones numeradas (O1, O2, …), por el aula virtual |
| Docente | Ing. Cristian Omar Paliz Acosta, MSc. |

## 1. Para qué sirve esta evaluación

El capítulo 3 responde una pregunta: **¿Qué modelos climáticos reproducen mejor la amenaza de mi provincia (lluvia, extremos y El Niño), cuánto se equivocan y cuáles conviene usar para proyectarla en la Unidad IV?**

El borrador es la **primera versión del trabajo final de la unidad**. No busca un texto pulido. Es una revisión preliminar que comprueba cinco cosas:
1. Que el equipo ejecutó bien los cuadernos de la Práctica 3 (la misma provincia, sin avisos pendientes) y que cada número se puede rastrear (criterio 5).
2. Que **entiende el modelo más simple**: de dónde sale el calentamiento y por qué los modelos no coinciden (criterio 1).
3. Que **compara los modelos con números**: cuánto se equivoca cada uno, en qué variable, en qué meses y en qué extremos (criterios 2 y 3).
4. Que **lee cada figura correctamente** y no confunde las métricas ni el error con la incertidumbre (criterios 2 y 3).
5. Que **resuelve un problema complejo con sus resultados**: decide qué modelos usar con criterios explícitos, compara alternativas, anticipa consecuencias y dice cómo se aplicaría (habilidad blanda, criterio 4).

El docente devuelve observaciones numeradas (O1, O2, …). Atenderlas es un criterio de la [evaluación sumativa](guia_sumativa.md) (criterio 7, 1 punto). La habilidad blanda se vuelve a calificar en la sumativa con un problema nuevo, dentro del capítulo (sección 5.3; criterio 6, 1 punto): la retroalimentación de la sección 3.6 sirve para llegar preparados.

## 2. Qué se entrega

| Elemento | Detalle |
|---|---|
| Archivo | **Un solo PDF por equipo**, generado desde Word o Google Docs |
| Nombre | `CC-IRD-C3_borrador_<provincia>_<apellido1>-<apellido2>.pdf` (ejemplo: `CC-IRD-C3_borrador_manabi_mendoza-zambrano.pdf`) |
| Portada | Asignatura, título del capítulo, provincia, integrantes y fecha |
| Contenido | Introducción, secciones 1 a 3 de la plantilla (con la **3.6, decisión preliminar**) con sus figuras y tablas, las **respuestas a las preguntas de los cuadernos integradas en el texto**, y los anexos A y B |
| Extensión | 6 a 9 páginas sin portada ni anexos (la sección 3.6, hasta 1,5 páginas de texto, sin contar su tabla y su figura); letra de 11 puntos, interlineado 1,15 |
| No se entrega aún | Secciones 4 (downscaling) y 5 (discusión y conclusiones) y anexo C: van en el definitivo. El borrador se califica **solo con los pasos 1 a 3** de la práctica; el paso 4 (`RD3_03`, downscaling y corrección de sesgo de los extremos) se trabaja después, con salidas ya corridas, y se califica en la [sumativa](guia_sumativa.md#1-qué-prácticas-sostienen-cada-evaluación) |
| Uso de IA | Permitido como apoyo si se declara en el anexo B (herramienta y para qué). Los números, las figuras, su lectura y **la decisión de la sección 3.6** deben ser del equipo |

## 3. Cómo armar el borrador, paso a paso

### 3.1 Calendario sugerido

| Cuándo | Qué hacen | Resultado |
|---|---|---|
| Hasta el vie 18 dic | Paso 1 terminado (`RD3_01`) y sección 1 en borrador | Registro de simulaciones con P1 y P2 |
| Vie 18 dic, clase | `RD3_02`, secciones 1 a 9, con el docente | Figuras `g1` a `g6` |
| Vie 18 dic, sin docente | `RD3_02`, secciones 10 a 12 (C1 y C2) y guardar | Rankings, registro de decisiones, `g7` |
| Sáb 19 dic | Cada integrante redacta sus secciones (reparto de la [plantilla](capitulo-3_plantilla.md#cómo-organizar-el-trabajo-del-equipo)); juntos, la sección 3.6 | Primera versión completa |
| Dom 20 dic, mañana | Revisión cruzada con la lista de la sección 3.5 de esta guía | Versión corregida |
| Dom 20 dic, hasta las 23:59 | Anexos, PDF y entrega en el aula virtual | **Borrador entregado** |

### 3.2 Antes de escribir: verifiquen sus corridas

| Revisen | Dónde lo ven | Si no está bien |
|---|---|---|
| La misma provincia en todos los cuadernos y en el capítulo 1 | Celda 1 de cada cuaderno y nombre de la carpeta `practica-3/<provincia>` | Ejecuten de nuevo con la provincia correcta; no mezclen productos de provincias distintas |
| Registro de simulaciones completo | `RD3_01_registro_simulaciones_<provincia>.csv`: filas E0 a E8 y una propia de cada integrante (P1 y P2) con su «por qué» | Ejecuten de nuevo las secciones 4 y 5 de `RD3_01` |
| Rx1day del capítulo 1 con fuente | `RD3_01_rx1day_clausius_clapeyron_<provincia>.csv` y `RD3_01_metadatos.json` | Completen la sección 7 de `RD3_01` |
| Los 12 modelos y el factor de El Niño observado | Secciones 4 y 9 de `RD3_02` | Si falta el ONI, ejecuten de nuevo la sección 9 con conexión: sin él, el ranking para la amenaza queda incompleto |
| El periodo de la comparación | `RD3_02` | El cuaderno recalcula la observación para 1995–2014; no comparen con la climatología 1981–2024 del capítulo 1. Si la estación tiene menos de 15 años completos en 1995–2014, se usa ERA5 y se dice |
| **Al menos dos juegos de pesos** en la sección 12 | `RD3_02_registro_decisiones_<provincia>.csv`: dos filas o más (C1, C2, …) | Ejecuten la sección 12 otra vez con otro `NOMBRE_CRITERIO` |
| Avisos «⚠ …» | Salida de cada celda | Atiendan cada aviso o explíquenlo en el texto |
| Los dos integrantes obtienen lo mismo | Comparen la tabla de modelos y los rankings en los dos Drive | Copien la versión oficial a las dos carpetas |

### 3.3 El esqueleto del documento

Copien estos títulos en su documento antes de escribir. Debajo de cada uno está lo que va, de dónde sale y qué guía lo explica.

```
Portada
Introducción                                        ← capítulos 1 y 2; sesión 3.1
1. El modelo más simple                             ← RD3_01 · guia_RD3_01, sección 5
   1.1 La ecuación del balance de energía
   1.2 CO₂ y retroalimentaciones (E2, E3, E4, E5)
   1.3 La inercia del océano y los plazos de la gestión del riesgo
   1.4 Primera estimación del cambio del Rx1day (Clausius-Clapeyron) y sus supuestos
2. Los modelos CMIP6 frente a su provincia          ← RD3_02, secciones 4 a 6 · guia_RD3_02, 4.1 a 4.3
   2.1 Los modelos usados                            (Tabla 2.1)
   2.2 Climatología y ciclo anual 1995–2014          (Figuras 2.1 y 2.2)
3. Evaluación de los modelos para la amenaza        ← RD3_02, secciones 7 a 12 · guia_RD3_02, 4.4 a 5
   3.1 Métricas en las medias                        (Tabla 3.1, Figura 3.1 Taylor)
   3.2 Extremos: Rx1day, R95p y CDD                  (Tabla 3.2, Figura 3.2)
   3.3 El Niño                                       (Figura 3.3)
   3.4 Ranking para la amenaza y ranking en las medias (Tabla 3.3)
   3.5 Incertidumbre: error común y desacuerdo       (Tabla 3.4)
   3.6 Decisión preliminar: qué modelos usar para proyectar la amenaza
       3.6.1 El problema   3.6.2 Alternativas   3.6.3 Criterios y decisión
       3.6.4 Consecuencias y limitaciones   3.6.5 Cómo se aplica   (Tabla 3.5, Figura 3.4)
Referencias (APA 7)
Anexo A. Registro de simulaciones (RD3_01)
Anexo B. Tablas completas, registro de decisiones, enlaces, archivos y declaración de IA
```

### 3.4 Cómo escribir cada parte

| Parte | Cómo se escribe | Extensión |
|---|---|---|
| **Introducción** | Tres párrafos: (1) la pregunta del capítulo y para quién se responde (la unidad de gestión de riesgos del GAD); (2) la amenaza del capítulo 1 que sirve de referencia, **con sus números** (Rx1day, CDD, efecto de El Niño) y la amenaza priorizada en el capítulo 2; (3) la cadena del análisis: modelo simple → 12 modelos CMIP6 → métricas → decisión | Media página |
| **Sección 1** | Según la [guia_RD3_01](guia_RD3_01.md#5-qué-entregar-en-el-capítulo-3-sección-1), con los números del registro | 1,5 a 2 páginas |
| **Secciones 2 y 3.1 a 3.5** | Para cada figura o tabla, un párrafo con la estructura **dato → lectura → causa o consecuencia**: el número que se ve, qué significa y por qué ocurre o qué implica para la amenaza. Las frases modelo y los ejemplos están en la sección 4 de la [guia_RD3_02](guia_RD3_02.md#4-cómo-leer-cada-salida). Cada figura se cita en el texto **antes** de aparecer | 3,5 a 5 páginas |
| **Sección 3.6** | Cinco subtítulos, uno por etapa, como en la sección 5 de la [guia_RD3_02](guia_RD3_02.md#5-la-decisión-resolución-de-problemas-complejos) (ejemplo resuelto en la 5.5). La Tabla 3.5 es la tabla de alternativas del criterio elegido, con las columnas de su amenaza; la Figura 3.4, la `g7` de ese criterio. Los pesos se copian del registro de decisiones con su razón | Hasta 1,5 páginas de texto |
| **Anexo A** | La tabla del registro de simulaciones de `RD3_01`, completa | — |
| **Anexo B** | (1) Las tablas completas de métricas, extremos, El Niño y rankings; (2) el registro de decisiones completo (todas las filas, también las que no eligieron); (3) los enlaces a los cuadernos de **los dos integrantes** (compartidos «cualquier persona con el enlace»); (4) la lista de archivos de la carpeta; (5) la declaración de uso de IA | — |

**Regla de oro:** cada afirmación sobre un modelo lleva **un número y su fuente**. «El modelo X es mejor» no se califica; «el modelo X tiene el menor RMSE en la climatología mensual de la lluvia 1995–2014 (76,0 mm/mes, `RD3_02`)» sí.

### 3.5 Revisión cruzada antes de exportar

Cada integrante lee las secciones del otro con esta lista y marca lo que falta:

- [ ] Cada figura y tabla tiene número, título, unidad y fuente, y se lee en el texto antes de aparecer.
- [ ] Cada comparación entre modelos lleva un número (mm, %, °C, r, factor) y dice frente a qué observación.
- [ ] No hay frases copiadas de las salidas del cuaderno (las «frases de partida» de la sección 6.1).
- [ ] La sección 3.2 dice la advertencia de escala; la 3.3 explica por qué se usan los años de El Niño de cada modelo.
- [ ] La sección 3.5 tiene un número del error común y otro del desacuerdo.
- [ ] La sección 3.6 tiene los cinco subtítulos, al menos tres alternativas con números, los pesos con su razón y dos juegos de pesos en el registro.
- [ ] Los números del texto coinciden con los CSV (revisen al azar tres).
- [ ] Las respuestas a las preguntas de los dos cuadernos están en el texto (RD3_01: 1 a 7; RD3_02: 1 a 8).

### 3.6 Exportar y entregar

1. En Word: **Archivo › Guardar como › PDF**. En Google Docs: **Archivo › Descargar › Documento PDF**.
2. Abran el PDF y revisen que las figuras se vean y que las tablas no estén cortadas.
3. Nómbrenlo `CC-IRD-C3_borrador_<provincia>_<apellido1>-<apellido2>.pdf`, sin tildes ni espacios.
4. **Un integrante** lo sube a la tarea del aula virtual; el otro comprueba que quedó subido.
5. Si hay cortes de energía o de internet, la regla de contingencia está en la sección 6.

## 4. Qué debe mostrar cada sección

Esta tabla repite los elementos de «Logrado» de la rúbrica. Las definiciones y fórmulas de cada término están en el [glosario de la plantilla](capitulo-3_plantilla.md#glosario-y-fórmulas).

| Sección | Lo mínimo que se revisa | Criterio | Preguntas que integra |
|---|---|---|---|
| **Introducción** | La pregunta del capítulo; qué datos del capítulo 1 sirven de referencia (variables, periodo y fuente) y qué amenaza priorizó el capítulo 2 | 5 | — |
| **1. El modelo más simple** | La ecuación con cada término explicado; E2 frente a E3 con números; E4 y E5 como incertidumbre de modelo; la inercia del océano y su implicación para los plazos; el Rx1day escalado con sus supuestos; qué no tiene el modelo | 1 | `RD3_01`, preguntas 1–7 |
| **2. Los modelos CMIP6 frente a su provincia** | Tabla de modelos usados (nombre, centro, resolución); figuras del ciclo anual y de la climatología de los modelos frente a ERA5 y la estación, leídas con números (qué meses y cuánto se equivocan); una causa física | 2 | `RD3_02`, preguntas 1–2 |
| **3.1 a 3.5. Evaluación para la amenaza** | (a) las métricas en las medias con su fórmula y su unidad; (b) los extremos frente a ERA5 y CORe con la advertencia de escala; (c) el factor de El Niño de cada modelo con **sus propios** años de El Niño; (d) los dos rankings contrastados; (e) el error común frente al desacuerdo entre modelos, con un número de cada uno, y su origen (resolución y parametrizaciones hoy; retroalimentaciones, E4 y E5, en el futuro) | 3 | `RD3_02`, preguntas 3–7 |
| **3.6. Decisión preliminar** (habilidad blanda) | Las cinco etapas: problema con datos, tres alternativas o más con números, criterios y pesos con su razón y su comprobación frente a C1, consecuencias y dos limitaciones, y cómo se aplica y se comunica la incertidumbre | 4 | `RD3_02`, pregunta 8 |
| **Anexo A** | Registro de simulaciones completo | 5 | — |
| **Anexo B** | Tablas completas; registro de decisiones; enlaces a los cuadernos de los dos integrantes; lista de archivos; declaración de IA | 5 | — |

## 5. Rúbrica (2,00 puntos)

Cinco criterios de **0,40 puntos** cada uno, con cinco niveles de logro. La nota se obtiene **sumando los cinco criterios**. La nota es del equipo.

| Criterio | Logrado (0,40) | Suficiente (0,30) | En proceso (0,20) | Inicial (0,10) | No presenta (0) |
|---|---|---|---|---|---|
| **1. El modelo más simple** (sección 1; `RD3_01`) | (a) explica cada término de la ecuación y el equilibrio; (b) usa los números del registro para separar el efecto del CO₂ (E3) del de las retroalimentaciones (E2); (c) interpreta E4 y E5 como incertidumbre de modelo; (d) explica la inercia del océano y presenta el Rx1day escalado con sus supuestos (línea base, ΔT global, solo efecto termodinámico); (e) nombra lo que el modelo no tiene; el anexo A tiene P1 y P2 | Falta uno de los elementos (a) a (e) | Faltan dos o tres, o presenta el 3,00 °C de E2 como un descubrimiento del modelo | Faltan más de tres: copia la ecuación o las gráficas sin explicarlas | No presenta la sección |
| **2. Los modelos CMIP6 frente a su provincia** (sección 2; `RD3_02`) | (a) tabla de modelos con nombre, centro y resolución; (b) ciclo anual y climatología 1995–2014 de los modelos frente a ERA5 y la estación, leídos con números (qué meses, cuánto y en qué dirección se equivocan); (c) una causa física del error (resolución, relieve, costa, doble ZCIT) | Falta uno de los elementos, o la lectura es general («subestiman la lluvia») sin meses ni cifras | Faltan dos o más, o compara periodos distintos sin advertirlo | Solo la lista de modelos | No presenta la sección |
| **3. Evaluación para la amenaza: medias, extremos, El Niño e incertidumbre** (secciones 3.1 a 3.5; `RD3_02`) | (a) las métricas en las medias (sesgo, RMSE, correlación) sobre la climatología 1995–2014, con su fórmula y su unidad; (b) los extremos (Rx1day, R95p, CDD) de los modelos comparados con ERA5 y CORe en 1995–2014, con números y con la advertencia de escala (celda frente a estación); (c) el factor de El Niño de cada modelo, calculado con **sus propios** años de El Niño, frente al observado; (d) el ranking para la amenaza explicado y contrastado con el de las medias; (e) distingue el error común de los modelos del desacuerdo entre ellos, con un número de cada uno, y explica su origen (resolución y parametrizaciones; retroalimentaciones, E4 y E5) | Falta uno de los elementos (a) a (e), o uno está sin interpretar | Faltan dos o tres elementos (por ejemplo, solo las medias); o lee una correlación alta como «sin error»; o usa los años de El Niño observados para el modelo; o llama «incertidumbre» al sesgo de un modelo | Faltan más de tres: solo la tabla o el ranking copiados | No presenta la sección |
| **4. Habilidad blanda: resolución de problemas complejos** (sección 3.6; `RD3_02`, sección 12) | Sigue las cinco etapas con sus datos: (a) **define el problema**: la decisión, la amenaza prioritaria y su índice, y la restricción que la hace difícil, con un número; (b) **compara al menos tres alternativas reales** con los números de la tabla de alternativas (error y rango); (c) **decide con criterios explícitos**: pesos con una razón ligada a la amenaza, la alternativa elegida y la **comprobación** frente a la línea base C1 (el registro de decisiones tiene C1 y C2; si hay varias ejecuciones de C2, se explica por qué cambiaron los pesos); (d) **anticipa consecuencias**: qué rasgo de la amenaza reproducen mal los modelos elegidos, qué parte de la proyección es por eso menos creíble, a quién afecta, y al menos dos limitaciones de su comparación; (e) **dice cómo se aplica**: quién usa el resultado, en qué instrumento y cómo comunica la incertidumbre (un rango, no un solo número) | Falta una de las etapas, o una es débil (por ejemplo, una alternativa propia con los mismos modelos que otra, o consecuencias genéricas) | Faltan dos o tres etapas; o decide sin criterios explícitos; o los pesos del texto no están en el registro; o elige «el mejor modelo» sin usar su análisis | Respuesta general que serviría para cualquier provincia, sin números propios | No presenta la sección 3.6 |
| **5. Forma, reproducibilidad y evidencia de la TAC** (todo el documento; anexos A y B) | (a) figuras y tablas numeradas, con título, unidad y fuente, citadas antes de aparecer; (b) respuestas de los cuadernos integradas; (c) citas APA 7; (d) anexo A con el registro completo; (e) anexo B con las tablas, el registro de decisiones, los enlaces a los cuadernos de los dos integrantes, la lista de archivos y la declaración de IA; (f) los números coinciden con los archivos | Falta uno de los elementos (a) a (f), o el anexo B tiene los cuadernos de un solo integrante | Faltan dos o tres, o varias figuras sin fuente o unidad | No se puede rastrear de dónde sale cada número | Sin anexos y sin formato mínimo |

**Cómo se asigna el nivel.** Se asigna un solo nivel por criterio. Los elementos de «Logrado» están numerados (a), (b), (c)… para poder contarlos: *Logrado*, cumple todos; *Suficiente*, falta uno; *En proceso*, faltan dos o tres, o comete uno de los errores de esa columna; *Inicial*, faltan más de tres; *No presenta*, la parte no existe. Si coinciden un error y omisiones, vale el nivel más bajo de los dos. Un elemento «sin interpretar» (la figura o el número está, pero no se lee en el texto) cuenta como faltante.

**La decisión no se califica por el modelo elegido**, sino por cómo se llegó a ella. Dos equipos de la misma región pueden elegir modelos distintos y los dos tener «Logrado» si justifican con sus números. Las alternativas A, B, C y D del cuaderno cuentan como distintas aunque compartan modelos. Las cinco etapas son las mismas que la sumativa pide en la sección 5.3 (criterio 6); en el borrador se piden además dos limitaciones, porque aquí la decisión es sobre su propia comparación.

**Penalizaciones** (se descuentan del total del borrador; la nota mínima es 0):

- Entrega fuera de plazo sin justificación: 0,20 por día. No se reciben borradores después de la devolución de observaciones. En la modalidad de contingencia, el plazo se cuenta desde que se restablece el servicio, con la justificación correspondiente.
- Productos de una provincia distinta a la declarada: el criterio afectado se califica como «Inicial».
- Registro de simulaciones sin experimento propio (P1 y P2, uno por integrante): el criterio 1 no supera «Suficiente».
- Registro de decisiones sin la línea base C1 o sin el criterio del equipo (C2): el criterio 4 no supera «Suficiente».

## 6. Contingencia

Si hay cortes de energía, de internet o inundaciones que impidan trabajar, avisen al docente por el aula virtual o por el correo institucional en cuanto puedan. El plazo se cuenta desde que se restablece el servicio, con la justificación correspondiente. Si solo uno de los dos tiene servicio, ese integrante ejecuta los cuadernos y comparte la carpeta; el otro los ejecuta cuando vuelva (la sección 7 de la [guia_RD3_02](guia_RD3_02.md#7-si-no-hay-internet-o-no-hay-energía) explica qué parte necesita internet).

## 7. Ejemplos de lo que distingue cada nivel

**Criterio 1, el modelo más simple.**

- *Inicial:* «El CO₂ calienta la Tierra.»
- *En proceso:* «Al duplicar el CO₂ el modelo calcula que la Tierra se calienta 3 °C.» (Presenta como resultado lo que es una calibración.)
- *Logrado:* «Duplicar el CO₂ añade 3,71 W/m². Sin retroalimentaciones, la Tierra solo se calienta 1,11 °C (E3); con la sensibilidad central del IPCC, 3,00 °C (E2). Ese 3,00 °C no lo descubre el modelo: se calibra con la sensibilidad elegida. Lo que sí muestra es que el mismo forzamiento da de 2,50 a 4,00 °C según las retroalimentaciones (E4 y E5), y esa es la razón principal por la que los modelos CMIP6 no coinciden en **cuánto se calentará el planeta** (en CMIP6 la sensibilidad va de 1,8 a 5,6 °C). Los errores en el clima actual de mi provincia, en cambio, se deben sobre todo a la resolución y a las parametrizaciones (sección 2).»

**Criterio 3, la lectura de una métrica.** *(Manabí, ejecución del 13 de diciembre de 2026)*

- *Inicial:* «EC-Earth3 tiene correlación 0,82, así que es de los mejores.»
- *En proceso:* «EC-Earth3 tiene una correlación alta (0,82) y poco error.»
- *Logrado:* «EC-Earth3 reproduce la forma del ciclo anual de la lluvia (r = 0,82), pero en su climatología 1995–2014 llueve el triple que ERA5 (sesgo +266 mm/mes, +207 %). Una correlación alta indica que **los meses suben y bajan a la vez** que en la observación, no que los valores sean correctos: por eso su RMSE (273 mm/mes) es más del triple que el de CESM2 (76 mm/mes), que tiene r = 0,87 y un sesgo de +31 %.»

**Criterio 4, la decisión (habilidad blanda).** *(Santa Elena, provincia que no tiene ningún equipo; el ejemplo completo está en la sección 5.5 de la [guia_RD3_02](guia_RD3_02.md#55-ejemplo-resuelto-santa-elena))*

- *Inicial:* «Se recomienda usar los modelos que mejor representan el clima de la provincia, considerando la incertidumbre.» (Serviría para cualquier provincia.)
- *En proceso:* «Usaremos MRI-ESM2-0 porque es el primero en los dos rankings.» (Una sola alternativa, sin criterios propios ni consecuencias.)
- *Suficiente:* Tiene los cinco subtítulos, compara cuatro alternativas con números y comprueba con dos juegos de pesos, pero las consecuencias son genéricas («podría haber problemas en las obras»).
- *Logrado (extracto de las etapas 3 y 4):* «Antes de ejecutar C2 fijamos Rx1day 3, porque el drenaje se diseña con la lluvia de un día; El Niño 3, porque las inundaciones de la provincia ocurren en esos años; R95p 2; ranking en las medias 1; CDD 0, porque no evaluamos la sequía; y descartamos los modelos con el ciclo anual al revés. Elegimos MRI-ESM2-0, CESM2 y MPI-ESM1-2-HR. Frente a la línea base (C1), dos de los tres se mantienen. […] El punto débil es El Niño: estos modelos aumentan la lluvia en sus años de El Niño de 1,18 a 1,55 veces, frente a 1,96 en la observación; su señal de cambio para esos años será la menos creíble, y los barrios bajos inundables del capítulo 2 dependen justamente de ella.»

## 8. Cómo se devuelve la retroalimentación

El docente devuelve el borrador por el aula virtual, con la nota de cada criterio y observaciones numeradas por sección (O1, O2, …). Cada observación se responde en el **anexo C** del capítulo definitivo: qué se cambió y dónde, o por qué no se cambió, argumentado con los datos (ver la [guía sumativa](guia_sumativa.md#5-atención-a-las-observaciones-del-borrador)). La decisión de la sección 3.6 se revisa en la sección 5 del definitivo, ya con los resultados del downscaling.

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
