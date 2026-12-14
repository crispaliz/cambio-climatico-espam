# Guía de la evaluación formativa — Capítulo 3 (borrador)

**Cambio Climático · Ingeniería Ambiental · ESPAM MFL** · Guía CC-IAM-C3-F · Versión 1.1 · diciembre de 2026

| | |
|---|---|
| Unidad | Unidad III. Fundamentos del modelado de sistemas climáticos |
| Resultado de aprendizaje | **RA C.** Comparar los fundamentos, alcances y limitaciones de los principales modelos climáticos utilizados en la simulación de escenarios de cambio climático |
| Contenidos que evalúa | 3.1 Tipos de modelos y parametrizaciones · 3.2 Escenarios e incertidumbre · 3.4 Fuentes de datos para la modelación y evaluación de modelos (el 3.3, downscaling, se evalúa en el definitivo) |
| Habilidad blanda evaluada | **Resolución de problemas complejos** (criterio 4): la decisión preliminar de qué modelos usar para proyectar el clima de su provincia, razonada en cinco etapas (sección 3.5 del capítulo) |
| Práctica que la sustenta | Práctica 3, pasos 1 a 3: `IA3_01_balance_energia` (paso 1), `IA3_02_historico_cmip6` (paso 2) e `IA3_03_evaluacion_modelos` (paso 3), cada uno con su guía: [guia_IA3_01](guia_IA3_01.md), [guia_IA3_02](guia_IA3_02.md) y [guia_IA3_03](guia_IA3_03.md) |
| Producto | **Borrador del trabajo final** de la unidad: el capítulo 3 con la introducción, las secciones 1 a 3 (incluida la 3.5) y los anexos A y B, según la [plantilla](capitulo-3_plantilla.md) |
| Trabajo | Individual, la misma provincia de las prácticas 1 y 2 |
| Tipo | Formativa: revisión preliminar con retroalimentación para el capítulo definitivo |
| Valor | **2,00 puntos**: 5 criterios de 0,40, con 5 niveles de logro |
| Entrega | Hasta el **domingo 27 de diciembre de 2026, 23:59**, en el aula virtual, o la fecha que fije el docente allí. Si un cuaderno de la práctica se publica después de la clase prevista, el plazo del borrador se corre hasta 5 días después de su publicación, y el aula virtual lo anuncia |
| Retroalimentación | Nota por criterio y observaciones numeradas (O1, O2, …) el martes 29 de diciembre |
| Docente | Ing. Cristian Omar Paliz Acosta, MSc. |

## 1. Para qué sirve esta evaluación

El capítulo 3 responde una pregunta: **¿Qué modelos climáticos representan mejor el clima de mi provincia, cuánto se equivocan y cuáles conviene usar para estudiar sus impactos ambientales en la Unidad IV?**

El borrador es la **primera versión del trabajo final de la unidad**. No busca un texto pulido. Es una revisión preliminar que comprueba cinco cosas:
1. Que ejecutó bien los cuadernos de la Práctica 3 (la misma provincia, sin avisos pendientes) y que cada número se puede rastrear (criterio 5).
2. Que **entiende el modelo más simple**: de dónde sale el calentamiento y por qué los modelos no coinciden (criterio 1).
3. Que **compara los modelos con números**: cuánto se equivoca cada uno, en qué variable y en qué meses (criterios 2 y 3).
4. Que **lee cada figura correctamente** y no confunde las métricas ni el error con la incertidumbre (criterios 2 y 3).
5. Que **resuelve un problema complejo con sus resultados**: decide qué modelos usar con criterios explícitos, compara alternativas, anticipa consecuencias y dice cómo se aplicaría (habilidad blanda, criterio 4).

El docente devuelve observaciones numeradas (O1, O2, …). Atenderlas es un criterio de la [evaluación sumativa](guia_sumativa.md) (criterio 7, 1 punto). La habilidad blanda se vuelve a calificar en la sumativa con un caso nuevo (criterio 6, 1 punto): la retroalimentación de la sección 3.5 sirve para llegar preparado.

## 2. Qué se entrega

| Elemento | Detalle |
|---|---|
| Archivo | **Un solo PDF**, generado desde Word o Google Docs |
| Nombre | `CC-IAM-C3_borrador_<provincia>_<apellido>.pdf` (ejemplo: `CC-IAM-C3_borrador_manabi_mendoza.pdf`) |
| Portada | Asignatura, título del capítulo, provincia, estudiante y fecha |
| Contenido | Introducción, secciones 1 a 3 de la plantilla (con la **3.5, decisión preliminar**) con sus figuras y tablas, las **respuestas a las preguntas de los cuadernos integradas en el texto**, y los anexos A y B |
| Extensión | 6 a 9 páginas sin portada ni anexos (la sección 3.5, hasta 1,5 páginas de texto, sin contar su tabla y su figura); letra de 11 puntos, interlineado 1,15 |
| No se entrega aún | Secciones 4 (downscaling) y 5 (discusión y conclusiones) y anexo C: van en el definitivo. El borrador se califica **solo con los pasos 1 a 3** de la práctica; el paso 4 (`IA3_04`, downscaling y corrección de sesgo) se ejecuta después y se califica en la [sumativa](guia_sumativa.md) |
| Uso de IA | Permitido como apoyo si se declara en el anexo B (herramienta y para qué). Los números, las figuras, su lectura y **la decisión de la sección 3.5** deben ser suyos |

## 3. Cómo armar el borrador, paso a paso

### 3.1 Calendario sugerido

| Cuándo | Qué hace | Resultado |
|---|---|---|
| Hasta el mié 16 dic | Paso 1 terminado (`IA3_01`) y sección 1 en borrador | Registro de simulaciones con su experimento propio (P1) |
| Mié 16 dic, clase | `IA3_02` con el docente, incluido el Atlas del IPCC | Figuras `g1` a `g3` de `IA3_02` y resumen del Atlas |
| Hasta el dom 20 dic | Sección 2 en borrador | Sección 2 con sus figuras leídas |
| Mié 23 dic, clase | `IA3_03`, secciones 1 a 8, con el docente | Métricas, Taylor, ranking e incertidumbre |
| Mié 23 dic, sin docente | `IA3_03`, sección 9 (C1, sus pesos por escrito, C2) y guardar | Registro de decisiones, alternativas y `g3` |
| Jue 24 a sáb 26 dic | Redacta las secciones 3.1 a 3.5 y la introducción | Primera versión completa |
| Dom 27 dic, mañana | Revisión con la lista del apartado 3.5 de esta guía («Revisión antes de exportar») | Versión corregida |
| Dom 27 dic, hasta las 23:59 | Anexos, PDF y entrega en el aula virtual | **Borrador entregado** |

### 3.2 Antes de escribir: verifique sus corridas

| Revise | Dónde lo ve | Si no está bien |
|---|---|---|
| La misma provincia en todos los cuadernos y en el capítulo 1 | Celda 1 de cada cuaderno y nombre de la carpeta `practica-3/<provincia>` | Vuelva a ejecutar con la provincia correcta; no mezcle productos de provincias distintas |
| Registro de simulaciones completo | `IA3_01_registro_simulaciones_<provincia>.csv`: filas E0 a E8 y al menos una propia (P1) con su «por qué» | Ejecute de nuevo las secciones 4 y 5 de `IA3_01` |
| Cambios de uso del suelo con fuente | `IA3_01_uso_suelo_<provincia>.csv` y `IA3_01_metadatos.json` | Complete la sección 7 de `IA3_01`: el área y la fuente de cada cambio |
| Los modelos y el periodo de la comparación | `IA3_02` | El cuaderno recalcula la observación para 1995–2014; no compare con la climatología 1981–2024 del capítulo 1. Si su estación tiene menos de 15 años completos en 1995–2014, se usa ERA5 y se dice |
| El resumen del Atlas del IPCC completo | `IA3_02`, sección 8: sin el aviso «⚠ Falta completar» | Escriba los seis números con punto decimal y ejecute de nuevo |
| **Al menos dos juegos de pesos** en la sección 9 de `IA3_03` | `IA3_03_registro_decisiones_<provincia>.csv`: al menos una fila C1 y una fila C2 | Ejecute la sección 9 otra vez con otro `NOMBRE_CRITERIO` |
| Avisos «⚠ …» | Salida de cada celda | Atienda cada aviso o explíquelo en el texto |

### 3.3 El esqueleto del documento

Copie estos títulos en su documento antes de escribir. Debajo de cada uno está lo que va, de dónde sale y qué guía lo explica.

```
Portada
Introducción                                        ← capítulos 1 y 2; sesión 3.1
1. El modelo más simple                             ← IA3_01 · guia_IA3_01
   1.1 La ecuación del balance de energía
   1.2 CO₂ y retroalimentaciones (E2, E3, E4, E5)
   1.3 El albedo planetario y el del uso del suelo de su provincia
   1.4 Lo que el modelo no tiene
2. Los modelos CMIP6 frente a su provincia          ← IA3_02 · guia_IA3_02
   2.1 Los modelos usados                            (Tabla 2.1)
   2.2 Climatología y ciclo anual 1995–2014          (Figuras 2.1 y 2.2)
   2.3 Lo que dice el Atlas del IPCC para la región  (Tabla 2.2)
3. Evaluación de los modelos                        ← IA3_03 · guia_IA3_03, secciones 4 y 5
   3.1 Métricas                                      (Tabla 3.1)
   3.2 Diagrama de Taylor                            (Figuras 3.1 y 3.2)
   3.3 Ranking                                       (Tabla 3.2)
   3.4 Incertidumbre: error común y desacuerdo       (Tabla 3.3)
   3.5 Decisión preliminar: qué modelos usar para proyectar el clima de la provincia
       3.5.1 El problema   3.5.2 Alternativas   3.5.3 Criterios y decisión
       3.5.4 Consecuencias y limitaciones   3.5.5 Cómo se aplica   (Tabla 3.4, Figura 3.3)
Referencias (APA 7)
Anexo A. Registro de simulaciones (IA3_01)
Anexo B. Tablas completas, registro de decisiones, enlaces, archivos y declaración de IA
```

### 3.4 Cómo escribir cada parte

| Parte | Cómo se escribe | Extensión |
|---|---|---|
| **Introducción** | Tres párrafos: (1) la pregunta del capítulo y para quién se responde (quien gestiona el sitio del capítulo 2); (2) el clima observado del capítulo 1 que sirve de referencia, **con sus números** (temperatura media, lluvia anual, temporada lluviosa), y el uso o la amenaza priorizada en el capítulo 2; (3) la cadena del análisis: modelo simple → 12 modelos CMIP6 → métricas → decisión | Media página |
| **Sección 1** | Según la [guia_IA3_01](guia_IA3_01.md), con los números del registro | 1,5 a 2 páginas |
| **Secciones 2 y 3.1 a 3.4** | Para cada figura o tabla, un párrafo con la estructura **dato → lectura → causa o consecuencia**: el número que se ve, qué significa y por qué ocurre o qué implica. Las frases modelo y los ejemplos están en la sección 4 de la [guia_IA3_02](guia_IA3_02.md) y de la [guia_IA3_03](guia_IA3_03.md#4-cómo-leer-cada-salida). Cada figura se cita en el texto **antes** de aparecer | 3,5 a 5 páginas |
| **Sección 3.5** | Cinco subtítulos, uno por etapa, como en la sección 5 de la [guia_IA3_03](guia_IA3_03.md#5-la-decisión-resolución-de-problemas-complejos) (ejemplo resuelto en la 5.5). La Tabla 3.4 es la tabla de alternativas del criterio elegido; la Figura 3.3, la `g3` de ese criterio. Los pesos se copian del registro de decisiones con su razón | Hasta 1,5 páginas de texto |
| **Anexo A** | La tabla del registro de simulaciones de `IA3_01`, completa | — |
| **Anexo B** | (1) Las tablas completas de métricas y el ranking; (2) el registro de decisiones completo (todas las filas, también las que no eligió); (3) los enlaces a sus tres cuadernos (compartidos «cualquier persona con el enlace»); (4) la lista de archivos de la carpeta; (5) la declaración de uso de IA | — |

**Regla de oro:** cada afirmación sobre un modelo lleva **un número y su fuente**. «El modelo X es mejor» no se califica; «el modelo X tiene el menor RMSE en la climatología mensual de la lluvia 1995–2014 (76,0 mm/mes, `IA3_03`)» sí.

### 3.5 Revisión antes de exportar

Lea su borrador con esta lista y marque lo que falta:

- [ ] Cada figura y tabla tiene número, título, unidad y fuente, y se lee en el texto antes de aparecer.
- [ ] Cada comparación entre modelos lleva un número (mm/mes, %, °C, r) y dice frente a qué observación.
- [ ] La sección 3.1 tiene las cuatro métricas con su fórmula y su unidad; la 3.2 dice que el Taylor no muestra el sesgo.
- [ ] La sección 3.4 tiene un número del error común y otro del desacuerdo.
- [ ] La sección 3.5 tiene los cinco subtítulos, al menos tres alternativas distintas con números, los pesos con su razón y dos juegos de pesos en el registro.
- [ ] Los números del texto coinciden con los CSV (revise al azar tres).
- [ ] Las respuestas a las preguntas de los tres cuadernos están en el texto (`IA3_01`, `IA3_02` y `IA3_03`: 1 a 8).

### 3.6 Exportar y entregar

1. En Word: **Archivo › Guardar como › PDF**. En Google Docs: **Archivo › Descargar › Documento PDF**.
2. Abra el PDF y revise que las figuras se vean y que las tablas no estén cortadas.
3. Nómbrelo `CC-IAM-C3_borrador_<provincia>_<apellido>.pdf`, sin tildes ni espacios.
4. Súbalo a la tarea del aula virtual y compruebe que quedó subido (debe ver el nombre del archivo en la entrega).
5. Si hay cortes de energía o de internet, la regla de contingencia está en la sección 6.

## 4. Qué debe mostrar cada sección

Esta tabla repite los elementos de «Logrado» de la rúbrica. Las definiciones y fórmulas de cada término están en el [glosario de la plantilla](capitulo-3_plantilla.md#glosario-y-fórmulas).

| Sección | Lo mínimo que se revisa | Criterio | Preguntas que integra |
|---|---|---|---|
| **Introducción** | La pregunta del capítulo; qué datos del capítulo 1 sirven de referencia (variables, periodo y fuente) y qué uso o amenaza priorizó el capítulo 2 | 5 | — |
| **1. El modelo más simple** | La ecuación con cada término explicado; E2 frente a E3 con números; E4 y E5 como incertidumbre de modelo; el albedo planetario y el del uso del suelo de su provincia (local frente a global); qué no tiene el modelo | 1 | `IA3_01`, preguntas 1–8 |
| **2. Los modelos CMIP6 frente a su provincia** | Tabla de modelos usados (nombre, centro, resolución); figuras del ciclo anual y de la climatología de los modelos frente a ERA5 y la estación, leídas con números (qué meses y cuánto se equivocan); una causa física; lo que dice el Atlas del IPCC para la región | 2 | `IA3_02` |
| **3.1 a 3.4. Evaluación de los modelos** | (a) las cuatro métricas con su fórmula y su unidad; (b) el diagrama de Taylor leído; (c) el ranking explicado por la métrica o la variable que lo decide; (d) un modelo bueno en una variable y malo en otra, con sus números; (e) el error común frente al desacuerdo entre modelos, con un número de cada uno, y su origen | 3 | `IA3_03`, preguntas 1–7 |
| **3.5. Decisión preliminar** (habilidad blanda) | Las cinco etapas: problema con datos, tres alternativas distintas o más con números, criterios y pesos con su razón y su comprobación frente a C1, consecuencias y dos limitaciones, y cómo se aplica y se comunica la incertidumbre | 4 | `IA3_03`, pregunta 8 |
| **Anexo A** | Registro de simulaciones completo | 5 | — |
| **Anexo B** | Tablas completas; registro de decisiones; enlaces a los cuadernos; lista de archivos; declaración de IA | 5 | — |

## 5. Rúbrica (2,00 puntos)

Cinco criterios de **0,40 puntos** cada uno, con cinco niveles de logro. La nota se obtiene **sumando los cinco criterios**.

| Criterio | Logrado (0,40) | Suficiente (0,30) | En proceso (0,20) | Inicial (0,10) | No presenta (0) |
|---|---|---|---|---|---|
| **1. El modelo más simple** (sección 1; `IA3_01`) | (a) explica cada término de la ecuación y el equilibrio; (b) usa los números del registro para separar el efecto del CO₂ (E3) del de las retroalimentaciones (E2); (c) interpreta E4 y E5 como incertidumbre de modelo; (d) distingue el albedo planetario del de superficie y el efecto local del global en su provincia, sin concluir que deforestar enfría; (e) nombra lo que el modelo no tiene | Falta uno de los elementos (a) a (e) | Faltan dos o tres, o presenta el 3,00 °C de E2 como un descubrimiento del modelo | Faltan más de tres: copia la ecuación o las gráficas sin explicarlas | No presenta la sección |
| **2. Los modelos CMIP6 frente a su provincia** (sección 2; `IA3_02`) | (a) tabla de modelos con nombre, centro y resolución; (b) ciclo anual y climatología 1995–2014 de los modelos frente a ERA5 y la estación, leídos con números (qué meses, cuánto y en qué dirección se equivocan); (c) una causa física del error (resolución, relieve, costa, doble ZCIT); (d) el Atlas del IPCC para su región resumido (mediana y rango) con su fuente | Falta uno de los elementos, o la lectura es general («subestiman la lluvia») sin meses ni cifras | Faltan dos o más, o compara periodos distintos sin advertirlo | Solo la lista de modelos | No presenta la sección |
| **3. Evaluación de los modelos: métricas, ranking e incertidumbre** (secciones 3.1 a 3.4; `IA3_03`) | (a) las cuatro métricas (sesgo, RMSE, correlación, variabilidad) sobre la climatología 1995–2014, por modelo y variable, cada una **con su fórmula y su unidad**; (b) el diagrama de Taylor leído (qué modelo está más cerca de la observación y por qué), sin olvidar que no muestra el sesgo; (c) el ranking explicado por la métrica o la variable que lo decide, con su referencia; (d) al menos un modelo bueno en una variable y malo en otra, nombrado con sus números; (e) distingue el error común de los modelos del desacuerdo entre ellos, con un número de cada uno, y explica su origen (resolución y parametrizaciones hoy; retroalimentaciones, E4 y E5, en el futuro) | Falta uno de los elementos (a) a (e), o uno está sin interpretar | Faltan dos o tres elementos; o lee una correlación alta como «sin error»; o compara años concretos del modelo con los observados; o llama «incertidumbre» al sesgo de un modelo | Faltan más de tres: solo la tabla o el ranking copiados | No presenta la sección |
| **4. Habilidad blanda: resolución de problemas complejos** (sección 3.5; `IA3_03`, sección 9) | Sigue las cinco etapas con sus datos: (a) **define el problema**: la decisión, el uso o la amenaza ambiental prioritaria y la variable que lo representa, y la restricción que hace difícil la decisión, con un número; (b) **compara al menos tres alternativas distintas** con los números de la tabla de alternativas (sesgo, RMSE o r, y rango); (c) **decide con criterios explícitos**: pesos con una razón ligada al uso, la alternativa elegida y la **comprobación** frente a la línea base C1 (el registro de decisiones tiene C1 y C2; si hay varias ejecuciones de C2, explica por qué cambiaron los pesos); (d) **anticipa consecuencias**: qué rasgo del clima reproducen mal los modelos elegidos, qué parte de la proyección es por eso menos creíble, a quién o a qué afecta, y al menos dos limitaciones de su comparación; (e) **dice cómo se aplica**: quién usa el resultado, en qué instrumento y cómo comunica la incertidumbre (un rango, no un solo número) | Falta una de las etapas, o una es débil (por ejemplo, una alternativa con los mismos modelos que otra, o consecuencias genéricas) | Faltan dos o tres etapas; o decide sin criterios explícitos; o los pesos del texto no están en el registro; o elige «el mejor modelo» sin usar su análisis; o presenta como acierto un sesgo pequeño que es una compensación | Respuesta general que serviría para cualquier provincia, sin números propios | No presenta la sección 3.5 |
| **5. Forma, reproducibilidad y evidencia de la TAC** (todo el documento; anexos A y B) | (a) figuras y tablas numeradas, con título, unidad y fuente, citadas antes de aparecer; (b) respuestas de los cuadernos integradas; (c) citas APA 7; (d) anexo A con el registro completo; (e) anexo B con las tablas, el registro de decisiones, los enlaces a los cuadernos, la lista de archivos y la declaración de IA; (f) los números coinciden con los archivos | Falta uno de los elementos (a) a (f) | Faltan dos o tres, o varias figuras sin fuente o unidad | No se puede rastrear de dónde sale cada número | Sin anexos y sin formato mínimo |

**Cómo se asigna el nivel.** Se asigna un solo nivel por criterio. Los elementos de «Logrado» están numerados (a), (b), (c)… para poder contarlos: *Logrado*, cumple todos; *Suficiente*, falta uno; *En proceso*, faltan dos o tres, o comete uno de los errores de esa columna; *Inicial*, faltan más de tres; *No presenta*, la parte no existe. Si coinciden un error y omisiones, vale el nivel más bajo de los dos. Un elemento «sin interpretar» (la figura o el número está, pero no se lee en el texto) cuenta como faltante. Un elemento que agrupa varias partes (por ejemplo, 3(a): fórmula **y** unidad **y** las dos variables; o 3(e): un número del error común **y** uno del desacuerdo **y** su origen) cuenta solo si tiene todas sus partes. En el criterio 4, una etapa **débil** (genérica, sin números propios, o con una alternativa repetida) cuenta como faltante; si las cinco etapas están pero todas son generales, el nivel es *Inicial*.

**Cada falta se califica una sola vez.** Que el registro de decisiones tenga C1 y C2 y que los pesos del texto coincidan con él se revisa solo en el criterio 4, elemento (c). El criterio 5 revisa solo que el registro esté completo en el anexo B.

**La decisión no se califica por el modelo elegido**, sino por cómo se llegó a ella. Dos estudiantes de la misma provincia pueden elegir modelos distintos y los dos tener «Logrado» si justifican con sus números. Las alternativas A, B, C y D del cuaderno cuentan como distintas aunque compartan algunos modelos; dos alternativas con exactamente los mismos modelos cuentan como una. Las cinco etapas son las mismas que la sumativa pide en el caso (criterio 6); en el borrador se piden además dos limitaciones, porque aquí la decisión es sobre su propia comparación.

**Penalizaciones** (se descuentan del total del borrador; la nota mínima es 0):

- Entrega fuera de plazo sin justificación: 0,20 por día. No se reciben borradores después de la devolución de observaciones. En la modalidad de contingencia, el plazo se cuenta desde que se restablece el servicio, con la justificación correspondiente.
- Productos de una provincia distinta a la declarada: el criterio afectado se califica como «Inicial».
- Registro de simulaciones sin experimento propio (P1): el criterio 1 no supera «Suficiente».

## 6. Contingencia

Si hay cortes de energía, de internet o inundaciones que impidan trabajar, avise al docente por el aula virtual o por el correo institucional en cuanto pueda. El plazo se cuenta desde que se restablece el servicio, con la justificación correspondiente. `IA3_02` necesita internet para traer los modelos (unos 3 MB) y para el Atlas del IPCC; `IA3_03` solo para abrir Colab y el código del curso. El paso 1 se puede hacer sin internet con el [simulador](../../comun/simulador/).

## 7. Ejemplos de lo que distingue cada nivel

**Criterio 1, el modelo más simple.**

- *Inicial:* «El CO₂ calienta la Tierra.»
- *En proceso:* «Al duplicar el CO₂ el modelo calcula que la Tierra se calienta 3 °C.» (Presenta como resultado lo que es una calibración.)
- *Logrado:* «Duplicar el CO₂ añade 3,71 W/m². Sin retroalimentaciones, la Tierra solo se calienta 1,11 °C (E3); con la sensibilidad central del IPCC, 3,00 °C (E2). Ese 3,00 °C no lo descubre el modelo: se calibra con la sensibilidad elegida. Lo que sí muestra es que el mismo forzamiento da de 2,50 a 4,00 °C según las retroalimentaciones (E4 y E5), y esa es la razón principal por la que los modelos CMIP6 no coinciden en **cuánto se calentará el planeta** (en CMIP6 la sensibilidad va de 1,8 a 5,6 °C). Los errores en el clima actual de mi provincia, en cambio, se deben sobre todo a la resolución y a las parametrizaciones (sección 2).»

**Criterio 3, la lectura de una métrica.** *(Manabí, ejecución del 13 de diciembre de 2026)*

- *Inicial:* «EC-Earth3 tiene correlación 0,82, así que es de los mejores.»
- *En proceso:* «EC-Earth3 tiene una correlación alta (0,82) y poco error.»
- *Logrado:* «EC-Earth3 reproduce la forma del ciclo anual de la lluvia (r = 0,82), pero en su climatología 1995–2014 llueve el triple que ERA5 (sesgo +266 mm/mes, +207 %). Una correlación alta indica que **los meses suben y bajan a la vez** que en la observación, no que los valores sean correctos: por eso su RMSE (273 mm/mes) es más del triple que el de CESM2 (76 mm/mes), que tiene r = 0,87 y un sesgo de +31 %.»

**Criterio 4, la decisión (habilidad blanda).** *(Santa Elena; el ejemplo completo está en la sección 5.5 de la [guia_IA3_03](guia_IA3_03.md#55-ejemplo-resuelto-santa-elena))*

- *Inicial:* «Se recomienda usar los modelos que mejor representan el clima de la provincia, considerando la incertidumbre.» (Serviría para cualquier provincia.)
- *En proceso:* «Usaré MRI-ESM2-0 porque es el primero en el ranking.» (Una sola alternativa, sin criterios propios ni consecuencias.)
- *Suficiente:* Tiene los cinco subtítulos, compara cuatro alternativas con números y comprueba con dos juegos de pesos, pero las consecuencias son genéricas («podría afectar a los agricultores»).
- *Logrado (extracto de las etapas 3 y 4):* «Antes de ejecutar C2 fijé Cantidad de lluvia 3, porque el riego depende del volumen de agua del año; Meses de la lluvia 3, porque la junta planifica las siembras según cuándo empieza la época seca; Contraste estacional 2; Temperatura 1; y descarté los modelos con el ciclo de la lluvia al revés. Elegí MRI-ESM2-0, NorESM2-MM y CESM2; frente a la línea base (C1), los dos primeros se mantienen. […] El sesgo de su promedio en la lluvia (−11 %) es pequeño porque se compensan NorESM2-MM (−56 %) y CESM2 (+45 %): el rango, 102 %, muestra que discrepan. Por eso entregaré a la junta el rango de los cambios que proyecten los tres modelos y no su promedio: el reservorio del capítulo 2 debe funcionar con el cambio más desfavorable.»

## 8. Cómo se devuelve la retroalimentación

El docente devuelve el borrador el martes 29 de diciembre, con la nota de cada criterio y observaciones numeradas por sección (O1, O2, …). Cada observación se responde en el **anexo C** del capítulo definitivo: qué se cambió y dónde, o por qué no se cambió, argumentado con los datos (ver la [guía sumativa](guia_sumativa.md#4-atención-a-las-observaciones-del-borrador)). La decisión de la sección 3.5 se revisa en la sección 5 del definitivo, ya con los resultados del downscaling.

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
