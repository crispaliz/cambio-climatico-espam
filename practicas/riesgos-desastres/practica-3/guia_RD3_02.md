# Guía del equipo — RD3_02 · Los modelos CMIP6 frente a la amenaza de su provincia

**Cambio Climático · Ingeniería en Riesgos de Desastres · ESPAM MFL** · Guía CC-IRD-P3-02-G · Versión 1.1 · diciembre de 2026

| | |
|---|---|
| Cuaderno | [`RD3_02_evaluacion_modelos`](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_02_evaluacion_modelos.ipynb) (versión 1.1) |
| Pasos de la práctica | **Paso 2** (simulación histórica de CMIP6 frente a la observación: secciones 1 a 6 del cuaderno) y **paso 3** (métricas, extremos, El Niño, rankings, incertidumbre y decisión: secciones 7 a 12) |
| Pregunta que responde | ¿Qué modelos reproducen mejor la amenaza de mi provincia (lluvia, extremos y El Niño), cuánto se equivocan y cuáles conviene usar para proyectarla? |
| Cuándo | Viernes 18 de diciembre de 2026: práctica de 11:00 a 13:00 con el docente y 2 horas sin docente. El lunes 14 (clase virtual) se repasan las fuentes de datos y las métricas |
| Necesita | La provincia de las prácticas 1 y 2; haber ejecutado **CR01 y CR02** con esa provincia y **con la serie diaria**; su capítulo 1 (el Rx1day, el CDD y el efecto de El Niño de `RD1_01` y `RD1_02`) y su capítulo 2 (la amenaza y las medidas priorizadas) |
| Deja en su Drive | En `Mi unidad/CC_datos/<provincia>/`: los 4 archivos `cmip6_*` (se reutilizan en el paso de downscaling). En `Mi unidad/CC_Riesgos/practica-3/<provincia>/`: 10 tablas CSV, los metadatos y 7 figuras o más (una `g7` por criterio) (lista completa en el anexo B de esta guía) |
| Va al capítulo 3 | Sección 2 (2.1 modelos, 2.2 ciclo anual) y sección 3 (3.1 métricas, 3.2 extremos, 3.3 El Niño, 3.4 rankings, 3.5 incertidumbre y **3.6 decisión preliminar**, donde se califica la habilidad blanda) |
| Trabajo en equipo | Los **dos** integrantes ejecutan el cuaderno, cada uno en su Drive; la sección 12 se hace junta, en el Drive oficial (sección 1 de esta guía) |
| Nivel | Básico en lo técnico: no hay que programar, solo completar formularios, ejecutar y leer resultados. Exigente en la lectura: cada frase lleva un número |

**Cómo usar esta guía.** La sección 3 dice qué hacer en cada celda del cuaderno y qué debe salir. La sección 4 explica cómo leer cada tabla y cada figura, con frases modelo para completar. La sección 5 explica la decisión de la sección 12 del cuaderno (resolución de problemas), con un ejemplo resuelto. La sección 6 dice qué va en cada parte del capítulo. Los ejemplos de las secciones 3 y 4 son de **Manabí** (ejecución del 13 de diciembre de 2026); el ejemplo de la decisión es de **Santa Elena**, una provincia que no tiene ningún equipo. **Sus números serán otros**: usen los ejemplos para ver la forma, no para copiar.

## 1. Antes de empezar

- [ ] En `Mi unidad/CC_datos/<provincia>/` están `serie_mensual_<provincia>.csv` **y** `serie_diaria_<provincia>.csv`. Si falta la diaria, ejecuten de nuevo CR01 (con `CORE_DIARIO` marcado) y CR02.
- [ ] Leyeron el **glosario y las fórmulas** de la [plantilla del capítulo 3](capitulo-3_plantilla.md#glosario-y-fórmulas): sesgo, RMSE, correlación, Taylor, ranking, Rx1day, R95p, CDD, factor de El Niño y la advertencia de escala.
- [ ] Tienen a mano, del capítulo 1: el Rx1day, el CDD y cuánto aumenta la lluvia en años de El Niño en su provincia. Del capítulo 2: **qué amenaza priorizaron** (inundación, deslizamiento, sequía) y qué medidas propusieron. Lo necesitan en la sección 12.
- [ ] Repasaron la sesión 3.1 (resolución, parametrizaciones, doble ZCIT) y la sesión 3.2 (fuentes de datos, métricas, extremos y El Niño en CMIP6; protocolo de lectura).
- [ ] Tienen una calculadora (la del teléfono sirve) para comprobar el cálculo de la sección 7.1.

**Decimales:** Python escribe con punto (52.86) y esta guía con coma (52,86). Es el mismo número. En el capítulo, escriban con coma.

**Reparto del trabajo.** Los dos ejecutan todo; las lecturas se reparten así (es el mismo reparto de la [plantilla](capitulo-3_plantilla.md#cómo-organizar-el-trabajo-del-equipo)):

| Tarea | Integrante 1 | Integrante 2 |
|---|---|---|
| Ejecutar el cuaderno completo (secciones 1 a 12) | ✔ | ✔ |
| Comprobar con la calculadora el cálculo de la sección 7.1 | ✔ (con `MRI-ESM2-0` u otro) | ✔ (con otro modelo) |
| Redactar | 3.1 métricas, 3.4 rankings, 3.5 incertidumbre | 2 (modelos y ciclo anual), 3.2 extremos, 3.3 El Niño |
| Sección 12 y sección 3.6 del capítulo (decisión) | **Los dos, juntos, en el Drive oficial**: ejecutan C1 (línea base); cada uno propone sus pesos con una razón; acuerdan C2 y lo ejecutan (sección 5.4 de esta guía) | |
| Revisión cruzada | Lee lo del integrante 2 | Lee lo del integrante 1 |

**Comparen sus resultados.** Al terminar la sección 4 del cuaderno, comparen la tabla de 12 modelos. Al terminar la sección 10, comparen los tres primeros de cada ranking. Si coinciden, las figuras del capítulo salen del Drive que elijan como oficial. Si no coinciden, revisen que los dos eligieron la misma provincia y la misma estación.

## 2. Cuatro ideas que deben tener claras antes de ejecutar

1. **Una simulación histórica no copia los años reales.** Cada modelo tiene su propio tiempo y sus propios años de El Niño. Por eso se comparan **promedios de 20 años** (la climatología y los índices medios de 1995–2014) y, para El Niño, **los años de El Niño de cada modelo**, no los observados. Si escriben «el modelo no reprodujo el invierno de 1998», el error es de ustedes, no del modelo.
2. **Ninguna métrica sola dice si un modelo es bueno.** El sesgo mide el tamaño del error medio; la correlación, solo la forma del ciclo anual; el RMSE, el error típico de un mes. Un modelo puede tener una correlación de 0,90 y llover el doble.
3. **El mejor modelo para la lluvia media no es necesariamente el mejor para la amenaza.** Por eso hay dos rankings. Para la gestión del riesgo importan los extremos y El Niño.
4. **La escala importa en los extremos.** El valor de una celda de 100 a 500 km es un promedio de área: por la escala, **se esperaría** que su Rx1day fuera menor que el de ERA5 (~31 km) y que el de una estación (un punto). Si un modelo da **más** que ERA5, la escala no lo explica: el modelo llueve de más.

## 3. Paso a paso, celda por celda

Cada sección del cuaderno tiene un recuadro **«Qué debe ver»**. Después de ejecutar cada celda, compárenlo con lo que salió. Si no coincide, busquen la fila «Si algo sale mal».

**Plan de la clase del viernes 18 (2 h con el docente):** secciones 1 a 6 (40 min) · sección 7 con la calculadora (35 min) · sección 8 (25 min) · sección 9 (20 min). **Sin docente (2 h):** secciones 10, 11 y 12, guardar, y el borrador de las secciones 2 y 3.

### Paso 2 de la práctica: los modelos frente a la observación (secciones 1 a 6)

**Sección 1. Datos del equipo** · *Escriba aquí*

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| Escriben los dos nombres en `INTEGRANTE_1` e `INTEGRANTE_2`, eligen la provincia en `PROVINCIA` (la misma de las prácticas 1 y 2). En `ARCHIVO_ESTACION` dejan el texto vacío: el cuaderno elige la estación del curso con más años completos en 1995–2014. Si quieren la estación de su capítulo 1, escriben su archivo (por ejemplo `inamhi/manabi/m0164.csv`); si no quieren estación, escriben `ninguna` | `Equipo: Ana Pérez y Luis Mora · provincia de Manabí` | Si cambian algo después, ejecuten de nuevo **todas** las celdas siguientes |

**Sección 2. Preparar el entorno**

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| Ejecutan. Aparece una ventana de Google: aceptan el permiso de Drive **con la cuenta del curso** | `Mounted at /content/drive` y dos rutas que terminan en su provincia sin tildes (`…/CC_datos/manabi` y `…/CC_Riesgos/practica-3/manabi`) | Si la ventana no aparece, revisen que el navegador no bloquee ventanas emergentes. Si sale un error de permiso, ejecuten de nuevo |

**Sección 3. Qué es una simulación histórica** · Solo leer. Contiene la tabla «Se puede comparar / No se puede comparar»: léanla en voz alta entre los dos.

**Sección 4. Traer los modelos CMIP6 de su provincia**

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| Ejecutan y **esperan sin cerrar la pestaña**. Primero intenta la versión de datos publicada del curso (segundos); si no está, extrae los 12 modelos del archivo público de CMIP6 en Google Cloud (3 a 10 minutos) | Una tabla de 12 filas (ACCESS-CM2 … UKESM1-0-LL) con centro, país, resolución, ECS y celdas, y la línea `12 modelos · 1981-01 a 2014-12`. En Manabí: resoluciones de 100 a 500 km, de 3 a 9 celdas por modelo | «El release no respondió»: es normal, esperen la extracción. Si se corta la conexión, ejecuten de nuevo la celda: la extracción empieza otra vez. Si dice «⚠ … 1 o 2 celdas», no es un error: anótenlo como limitación |

**Sección 5. La observación de referencia**

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| Ejecutan | Una línea con la estación elegida y sus años completos, y una tabla con 20 años para ERA5 y CORe. En Manabí: «Manta Aeropuerto Eloy Alfaro (METAR): 7 años completos de temperatura y 20 de lluvia… La temperatura no se usa (menos de 15 años)» | «Faltan datos… ejecute CR01/CR02»: no encontró las series de la práctica 1. Ejecuten CR01 y CR02 con la misma provincia y vuelvan aquí. Si la estación tiene menos de 15 años en las dos variables, se usa solo ERA5 y CORe: díganlo en la sección 2 |

**Sección 6. Climatología 1995–2014**

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| Ejecutan y, **antes de seguir**, responden por escrito las cuatro preguntas de lectura (forma, tamaño, dirección, observación; sección 4.2 de esta guía) | Dos figuras (`g1` temperatura, `g2` precipitación) con 12 líneas de color, una roja gruesa (media del conjunto), una negra (ERA5), una negra discontinua (CORe) y cuadrados grises (estación); y dos tablas de 12 meses | Si los modelos se separan muchísimo en la lluvia, **no es un error del cuaderno**: es el resultado (en Manabí, de 75 a 706 mm/mes de promedio) |

**Sección 6.1. Lectura guiada**

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| Ejecutan, eligen **3 o 4 modelos** que les parezcan interesantes (el mejor, el peor, uno con el ciclo al revés) y escriben la causa física de su error con la tabla «Causas físicas frecuentes» del cuaderno | 12 frases de temperatura, 12 de precipitación, una tabla de 2 filas × 12 meses y dos líneas que comparan las dos observaciones con los modelos | Las frases son un punto de partida: **no las copien**. El docente reconoce las frases del cuaderno |

### Paso 3 de la práctica: métricas, extremos, El Niño y decisión (secciones 7 a 12)

**Sección 7.1. Las métricas, a mano con un modelo** · *Escriba aquí*

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| Eligen un modelo en `MODELO_EJEMPLO` (cada integrante uno distinto), ejecutan y **comprueban con la calculadora**: (1) suman la columna `M − O` y dividen entre 12: es el sesgo; (2) suman la columna `(M − O)²`, dividen entre 12 y sacan raíz: es el RMSE | Una tabla de 12 meses y cuatro columnas, y cuatro líneas de cálculo. Con MRI-ESM2-0 en Manabí: sesgo 64,5 mm/mes (+50 %), RMSE 81,6 mm/mes, r 0,87, cociente 0,85, y la comprobación 81,6² = 64,5² + 50,1² (6661 = 4155 + 2507) | Si su calculadora da otra cosa, revisen que dividieron entre 12 y no entre 11. Diferencias de pocas unidades son de redondeo: el cuaderno usa los valores sin redondear (64,46² = 4155), y con los redondeados se obtiene 6659 frente a 6670 |

**Sección 7.2. Métricas de los 12 modelos** · Ejecutan. Deben ver dos tablas de 13 filas (12 modelos y la media del conjunto), una de temperatura y otra de precipitación con el sesgo en %.

**Sección 7.3. Diagrama de Taylor** · Ejecutan. Deben ver dos diagramas (`g3` temperatura, `g4` precipitación) con 12 marcas y una estrella «Obs» en el radio 1, y dos líneas con los tres modelos más cercanos. Si algún modelo tiene r negativa, el diagrama es un **semicírculo** y ese modelo queda a la izquierda, marcado «(r < 0)»: no es un error.

**Sección 8. Extremos**

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| Ejecutan | Una tabla de 14 o 15 filas (12 modelos, ERA5, CORe y quizá la estación) con el Rx1day, el R95p, el CDD, el percentil 95, los años y tres columnas de error en %; y la figura `g5` de tres paneles (barras azules los modelos, negras ERA5 y CORe, línea discontinua ERA5) | Si la estación no aparece, tiene menos de 15 años de lluvia en 1995–2014: es correcto |

**Sección 9. El Niño**

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| Ejecutan (necesita internet: descarga el ONI de NOAA) | Una tabla con los años de El Niño y neutros de cada modelo, la lluvia de diciembre a mayo y el factor; una línea con el factor observado y los modelos a menos de 0,15; la figura `g6` | «⚠ No se pudo descargar el ONI»: ejecuten de nuevo con conexión. Sin el ONI no hay factor observado y el ranking para la amenaza queda sin El Niño: **no sigan** hasta resolverlo |

**Sección 10. Dos rankings** · Ejecutan. Deben ver la tabla del ranking para la amenaza (cuatro puestos y la suma), una tabla que compara los dos puestos de cada modelo y tres líneas: los tres primeros de cada ranking y cuántos coinciden.

**Sección 11. Incertidumbre** · Ejecutan. Deben ver una tabla de tres filas (lluvia media, Rx1day y factor de El Niño) con la observación, la media de los modelos y el menor y el mayor modelo.

**Sección 12. Decidir con sus criterios** · *Escriba aquí* · Es la base de la sección 3.6 del capítulo. **Antes de ejecutar, lean la sección 5 de esta guía** (en especial la 5.4).

| Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|
| En el Drive oficial y los dos juntos: (1) escriben su amenaza prioritaria en `AMENAZA_PRIORITARIA` y ejecutan **sin cambiar nada más** (`C1`, pesos 1, 1, 1, 1, 0): es la línea base. (2) Cada integrante escribe en papel su juego de pesos con una razón por peso. (3) Acuerdan un juego, lo escriben en el borrador, ponen `NOMBRE_CRITERIO = "C2"`, los pesos y, si lo justifican, los descartes, y ejecutan. (4) Si quieren, un tercero (`C3`) para comprobar; al final, vuelvan a ejecutar el criterio elegido | Tres líneas (criterio, pesos, descartados); la tabla del ranking con sus pesos; los tres primeros y cuántos coinciden con la sección 10 (con C1, **3 de 3**); la tabla de alternativas A a D (y E si escribieron una); la figura `g7_<criterio>`; dos archivos guardados y una línea con cuántas ejecuciones tiene el registro | «Ningún criterio disponible tiene peso»: den peso a un criterio (sin el ONI, El Niño no cuenta). «⚠ Estos nombres no son de la lista»: copien los nombres exactos de la tabla de la sección 4 (por ejemplo `CNRM-CM6-1`, no `CNRM`; las mayúsculas no importan). En `FACTOR_EL_NINO_MINIMO`, escriban el decimal con punto (`1.15`), no con coma. Si con C1 no coinciden 3 de 3, cambiaron algo: vuelvan a los valores de fábrica |

**Guardar los productos** · Ejecutan. Deben ver la lista de archivos `RD3_02_*` de su carpeta (anexo B de esta guía). Compártanlos «cualquier persona con el enlace» para el anexo B del capítulo.

**Los avisos «⚠ …»** no son errores de Python: avisan de una limitación o de un dato que falta. El cuaderno sigue, pero el capítulo debe nombrar la limitación o resolver el dato.

## 4. Cómo leer cada salida

Para cada salida: **qué muestra**, **cómo se lee** (con una frase modelo para completar), el **ejemplo de Manabí** y el **error frecuente** que baja la nota.

### 4.1 Tabla de modelos (sección 4) → capítulo, sección 2.1

**Qué muestra:** de cada modelo, el centro que lo desarrolla, el país, la resolución nominal (el lado de una celda), la sensibilidad climática de equilibrio (ECS) y cuántas celdas del modelo tocan su provincia.
**Frase modelo:** «Los 12 modelos tienen celdas de ___ a ___ km; su provincia cae en ___ a ___ celdas. Eso significa que el valor de un modelo es un promedio sobre ___ (un área más grande que la provincia / la provincia y parte del mar / …), por lo que sus extremos serán ___.»
**Ejemplo (Manabí):** «Las celdas van de 100 km (CESM2, EC-Earth3, MRI-ESM2-0 y otros) a 500 km (CanESM5); Manabí cae en 3 celdas de CanESM5 y en 9 de EC-Earth3. Con 3 celdas de 500 km, CanESM5 promedia la provincia con el mar y con la sierra.»
**Error frecuente:** describir los modelos sin decir qué implica la resolución para la lluvia de un día.

### 4.2 Ciclo anual, figuras `g1` y `g2` (sección 6) → sección 2.2

**Qué muestra:** el promedio de cada mes de 1995–2014 en cada modelo y en las observaciones.
**Cómo se lee, en cuatro preguntas** (respondan cada una con un número de la tabla):

| Pregunta | Qué mirar | Ejemplo (Manabí, lluvia) |
|---|---|---|
| **Forma:** ¿la temporada lluviosa cae en los mismos meses? | Los meses del máximo y del mínimo de cada línea frente a la negra | ERA5 tiene la temporada de enero a abril (máximo en febrero, 323 mm) y el mínimo en agosto (28 mm). ACCESS-CM2 llueve más en julio y agosto que en febrero: su ciclo va al revés |
| **Tamaño:** ¿cuánto se equivoca en el mes más lluvioso? | La diferencia en mm y en % en el mes del máximo observado | CESM2 da en marzo 129 mm (45 %) más que ERA5 |
| **Dirección:** ¿la mayoría sobrestima o subestima? ¿En qué meses? | Cuántas líneas quedan arriba o abajo de la negra | 11 de 12 modelos sobrestiman la lluvia anual; solo NorESM2-MM subestima (−42 %), sobre todo en enero y febrero |
| **Observación:** ¿ERA5 y CORe coinciden? | La distancia entre la línea negra y la discontinua | ERA5 y CORe difieren 27 mm/mes en promedio; los modelos, 650 mm/mes entre sí: el problema es de los modelos, no de la observación |

**Frase modelo:** «En ___ (provincia), ERA5 ubica la temporada lluviosa de ___ a ___ (máximo de ___ mm en ___). ___ de los 12 modelos reproducen esos meses; ___ (modelo) la desplaza a ___ y ___ (modelo) llueve todo el año (___ mm en ___, el mes más seco observado), un síntoma de ___ (causa física).»
**Error frecuente:** decir «los modelos subestiman la lluvia» sin meses ni cifras, o comparar con la climatología 1981–2024 del capítulo 1 (otro periodo).

### 4.3 Lectura guiada y las dos observaciones (sección 6.1) → secciones 2.2 y 3.5

**Qué muestra:** el error medio de cada modelo y sus dos meses peores, y si la diferencia entre ERA5 y CORe es comparable al error de los modelos.
**Ejemplo (Manabí):** «En temperatura, ERA5 está 0,9 °C por encima de CORe y la media de los modelos, 0,8 °C por debajo de ERA5: las dos observaciones difieren tanto como el sesgo de los modelos, así que no se puede afirmar que los modelos sean más fríos sin decir frente a cuál observación.» «En lluvia, CanESM5 sobrestima +578 mm/mes en promedio y +888 mm en diciembre (+828 %): llueve mucho en la época seca. Es un error de los que la sesión 3.1 asocia al Pacífico oriental demasiado cálido de los modelos (lengua fría débil) y a la doble ZCIT; con estos datos no se puede saber cuál de los dos pesa más.»
**Error frecuente:** copiar las 24 frases. Elijan 3 o 4 modelos y den la causa física.

### 4.4 Cálculo a mano (sección 7.1) → sección 3.1

**Qué muestra:** el cálculo del sesgo, el RMSE, r y el cociente de desviaciones para un modelo, mes por mes.
**Cómo se lee:** el sesgo es el promedio de los 12 errores (los positivos y los negativos se cancelan); el RMSE eleva cada error al cuadrado antes de promediar (no se cancelan); por eso RMSE² = sesgo² + RMSE centrado², y el RMSE nunca es menor que el sesgo sin signo.
**Ejemplo (Manabí, MRI-ESM2-0):** «El sesgo es de +64,5 mm/mes (+50 % de 128,9 mm/mes): MRI-ESM2-0 llueve la mitad más que ERA5. Su RMSE, 81,6 mm/mes, se reparte en el sesgo (64,5² = 4155) y el error de forma y amplitud (RMSE centrado 50,1; 50,1² = 2507): la mayor parte de su error es un exceso parejo de lluvia, no un ciclo mal dibujado.»
**Error frecuente:** poner la fórmula sin la unidad (mm/mes) o sin decir qué significa el número.

### 4.5 Tabla de métricas (sección 7.2) → sección 3.1 y anexo B

**Qué muestra:** sesgo, RMSE, r y cociente de desviaciones de los 12 modelos y de la media del conjunto, en temperatura y en lluvia.
**Cómo se lee:** busquen tres casos y descríbanlos con sus números: (1) el modelo con **menor RMSE**; (2) un modelo con **r alta y sesgo grande** (forma buena, tamaño malo); (3) un modelo con **r negativa** (ciclo al revés). Comparen la media del conjunto con los modelos.
**Ejemplo (Manabí, lluvia):** «CESM2 tiene el menor RMSE (76,0 mm/mes; sesgo +31 %, r 0,87). EC-Earth3 reproduce la forma (r 0,82) pero llueve el triple (sesgo +207 %, RMSE 273 mm/mes): una correlación alta no garantiza un buen modelo. ACCESS-CM2 (r −0,74) y UKESM1-0-LL (r −0,51) tienen el ciclo al revés. La media del conjunto (sesgo +136 %, RMSE 191 mm/mes) no mejora mucho: cinco modelos tienen un RMSE menor, porque casi todos se equivocan hacia el mismo lado y los errores no se compensan.»
**Ejemplo (Manabí, temperatura):** «El ciclo anual observado de la temperatura varía poco (menos de 2 °C entre el mes más cálido y el más frío), por eso r es poco confiable: CanESM5 tiene r −0,65 con un error de solo −1,1 °C. En temperatura conviene leer el sesgo y el RMSE: MPI-ESM1-2-HR (sesgo +0,13 °C, RMSE 0,50 °C) y MRI-ESM2-0 (+0,07 °C, 0,55 °C) son los más cercanos.»
**Error frecuente:** «el modelo con mayor r es el mejor». La r no mide el tamaño del error.

### 4.6 Diagrama de Taylor, figuras `g3` y `g4` (sección 7.3) → sección 3.1

**Qué muestra:** en una sola figura, la correlación (ángulo), el cociente de desviaciones (distancia al centro) y el RMSE centrado (distancia a la estrella).
**Cómo se lee:** cuanto más cerca de la estrella, mejor reproduce el modelo la **forma y la amplitud** del ciclo anual. Un modelo dentro del arco de radio 1 tiene un ciclo más plano que el observado; fuera, más exagerado. **El diagrama no muestra el sesgo:** léanlo siempre con la tabla.
**Ejemplo (Manabí, lluvia):** «Los más cercanos a la estrella son MRI-ESM2-0, NorESM2-MM y EC-Earth3. Pero EC-Earth3, junto a la estrella por su forma, llueve el triple (sesgo +207 %): el diagrama de Taylor no lo muestra.»
**Error frecuente:** usar solo el Taylor para decir cuál es el mejor modelo.

### 4.7 Extremos, figura `g5` (sección 8) → sección 3.2

**Qué muestra:** el promedio 1995–2014 del Rx1day, el R95p y el CDD de cada modelo, de ERA5, de CORe y de la estación, y el error en % frente a ERA5.
**Cómo se lee, en tres pasos:**
1. **¿Cuánto difieren las dos observaciones?** Si ERA5 y CORe difieren mucho, la observación misma es incierta.
2. **¿Cuántos modelos dan más que ERA5 y cuántos menos?** Más: la escala no lo explica, el modelo llueve de más. Menos: parte puede ser escala.
3. **¿Qué pasa con el CDD?** Un CDD muy corto quiere decir que el modelo llueve un poco casi todos los días.

**Ejemplo (Manabí):** «ERA5 da un Rx1day medio de 52,9 mm y CORe, con celdas de ~0,7°, 27,4 mm: las dos observaciones difieren un 48 %, en buena parte por escala y método. Ocho de los 12 modelos dan **más** que ERA5 (CanESM5, 123,6 mm, +134 %): ese exceso no se explica por la escala, el modelo llueve de más. NorESM2-MM da 28,8 mm (−46 %): parte de esa diferencia puede ser de escala. En el CDD, ERA5 da 24 días; la mayoría de los modelos da menos de 12 días (EC-Earth3, 1,8 días), porque llueve un poco casi a diario, un error típico de la parametrización de la convección.»
**Advertencia que deben escribir:** el valor de una celda es un promedio de área. La estación del ejemplo (Manta, METAR) da un CDD de 113 días y un R95p de 90 mm: es un punto en la zona más seca de la provincia, y la lluvia de los reportes METAR puede estar incompleta. No es comparable con un promedio provincial; se muestra solo como contraste.
**Error frecuente:** comparar el Rx1day del modelo con el de la estación y concluir que el modelo «falla por 50 %» sin hablar de la escala.

### 4.8 El Niño, figura `g6` (sección 9) → sección 3.3

**Qué muestra:** cuántos años de El Niño tuvo cada modelo en 1981–2014 según **su propio** ONI, la lluvia de diciembre a mayo en esos años y en los neutros, y el **factor** (cociente). La barra negra y la línea discontinua son ERA5.
**Cómo se lee:** factor 1 = El Niño no cambia la lluvia; 1,5 = la aumenta en un 50 %. Un modelo con factor cercano a 1, en una provincia donde el observado es mayor, **no reproduce la respuesta a El Niño**: no sirve para estudiar las lluvias de El Niño futuras, aunque su lluvia media sea buena.
**Frase modelo:** «En ERA5 (1981–2014, ___ temporadas de El Niño y ___ neutras), la temporada de El Niño tiene ___ veces la lluvia de los años neutros. ___ de los 12 modelos quedan a menos de 0,15 de ese valor (___); ___ (modelo) da ___ y casi no responde a El Niño.»
**Ejemplo (Manabí):** «En ERA5 el factor es 1,45 (10 temporadas de El Niño y 12 neutras); en CORe, 1,63. CESM2 (1,59), CNRM-CM6-1 (1,48), MRI-ESM2-0 (1,38) y NorESM2-MM (1,35) quedan a menos de 0,15 de ERA5; UKESM1-0-LL (1,03), MPI-ESM1-2-HR (1,07), ACCESS-CM2 y GFDL-ESM4 (1,08) casi no responden.»
**Tres cosas que deben decir:** (1) por qué se usan los años propios: el modelo no sabe que 1997–98 fue un El Niño muy fuerte, tiene los suyos; (2) la muestra es pequeña: cada modelo tiene entre 6 y 15 años de El Niño, y su factor puede cambiar si se agrega o se quita un evento; (3) se usa el ONI (Niño 3.4, Pacífico central) y no el ICEN (Niño 1+2, frente a la costa) del capítulo 1, para aplicar el mismo índice a modelos y observación; El Niño costero puede dar lluvias que el ONI no anticipa.
**Error frecuente:** comparar la lluvia del modelo en 1998 con la observada.

### 4.9 Dos rankings (sección 10) → sección 3.4

**Qué muestra:** el ranking en las medias (sesgo, RMSE, r y cociente de la lluvia mensual; a igual suma, el de menor RMSE) y el ranking para la amenaza (error en Rx1day, R95p, CDD y factor de El Niño; a igual suma, el de menor error en el Rx1day), y cuántos de los tres primeros coinciden.
**Cómo se lee:** comparen los dos puestos de cada modelo y busquen los que más cambian: ahí está la lección. Para la gestión del riesgo manda el ranking para la amenaza, pero **miren por qué** un modelo sube: ¿por un criterio o por todos?
**Ejemplo (Manabí):** «Coinciden 2 de 3: CESM2 y MRI-ESM2-0 están en los dos. CNRM-CM6-1 es séptimo en las medias pero segundo para la amenaza, porque es el mejor en el CDD y en El Niño; sin embargo, su ciclo anual de la lluvia va al revés (r −0,36) y sobrestima el Rx1day en 58 %. GFDL-ESM4 hace lo contrario: quinto en las medias y undécimo para la amenaza.»
**Error frecuente:** tomar el primer puesto sin mirar en qué criterio falla. Esa pregunta es la entrada a la sección 12.

### 4.10 Incertidumbre (sección 11) → sección 3.5

**Qué muestra:** para la lluvia media, el Rx1day y el factor de El Niño: la observación, la media de los modelos, el menor y el mayor modelo.
**Cómo se lee:** la **diferencia entre la media de los modelos y ERA5** es el **error común** (todos se equivocan hacia el mismo lado). El **rango entre el menor y el mayor** es el **desacuerdo** (incertidumbre de modelo). Los dos importan: un error común grande dice que todos los modelos fallan en lo mismo (y promediarlos no lo arregla); un desacuerdo grande dice que elegir un solo modelo es apostar a uno de muchos resultados posibles.
**Ejemplo (Manabí):** «En la lluvia media, el error común es de +175 mm/mes (303,7 frente a 128,9 mm/mes) y el desacuerdo, de 632 mm/mes (de 74,9 a 706,4): los modelos no coinciden ni en el clima actual. En el Rx1day, el error común es de +15 mm (67,8 frente a 52,9) y el desacuerdo, de 95 mm (de 28,8 a 123,6). En el futuro se suma otra fuente: como en E4 y E5 del paso 1, la ECS de estos 12 modelos va de 2,5 a 5,6 °C.»
**Error frecuente:** llamar «incertidumbre» al sesgo de un modelo. El sesgo es un error; la incertidumbre de modelo es el desacuerdo entre ellos.

## 5. La decisión: resolución de problemas complejos

Esta sección explica la sección 12 del cuaderno y cómo se escribe la sección 3.6 del capítulo. Para no confundirlas con los **pasos** de la práctica (1 a 4), las partes de la decisión se llaman **etapas** (1 a 5).

### 5.1 Por qué es un problema complejo

En la Unidad IV tendrán que proyectar la amenaza de su provincia con algunos de estos 12 modelos. No hay una respuesta única: el modelo que mejor reproduce la lluvia media no es el que mejor reproduce los extremos; el que acierta El Niño puede tener el ciclo al revés; promediar muchos modelos reduce el error de unos con los de otros pero arrastra a los malos; usar uno solo esconde la incertidumbre. Las observaciones también son inciertas (ERA5 frente a CORe). Decidir aquí es **elegir con criterios explícitos, sabiendo qué se arriesga**. Eso es lo que se califica como habilidad blanda en el borrador (criterio 4 de la [guía formativa](guia_formativa.md)) y lo que se pedirá con un problema nuevo en la [sumativa](guia_sumativa.md#4-resolución-de-un-problema-complejo-habilidad-blanda).

### 5.2 Cuatro palabras que van a usar

| Palabra | Qué quiere decir aquí |
|---|---|
| **Alternativa** | Un conjunto de modelos para proyectar la amenaza: uno solo, tres, los 12… La tabla de alternativas da el error y el rango de cada una |
| **Peso** | Cuánto cuenta un criterio en la decisión, de 0 (nada) a 5 (mucho). Se elige según la amenaza prioritaria y se justifica en una frase |
| **Puntaje** | El puesto promedio ponderado de un modelo: Σ (peso × puesto) / Σ pesos. Ejemplo: 2.º en el Rx1day con peso 3 y 5.º en El Niño con peso 1 → (3 × 2 + 1 × 5) / 4 = 2,75. Menor es mejor; 1 = primero en todo |
| **Robusta** | Una decisión es robusta si se mantiene cuando se cambian los pesos de forma razonable (C2 frente a C1). Si cambia, no está mal: hay que decirlo |

### 5.3 Las cinco etapas, qué escribir en cada una y de dónde sale

| Etapa | Qué escriben en la sección 3.6 | De dónde sale el dato | Pregunta de control |
|---|---|---|---|
| **1. Definir el problema con sus datos** | Qué decisión toman (qué modelos usar en la Unidad IV), para qué amenaza e índice, en qué provincia, para quién (la unidad de gestión de riesgos del GAD) y cuál es la **restricción** (lo que hace difícil la decisión), con un número | Capítulo 1 (la amenaza observada), capítulo 2 (la amenaza priorizada) y secciones 8 a 10 del cuaderno | ¿Alguien que no conoce su provincia entendería qué hay que decidir y por qué no es obvio? |
| **2. Comparar al menos tres alternativas** | Tres o más alternativas, cada una con sus números: cuánto se equivoca (error) y cuánto discrepan sus modelos (rango), en los índices de su amenaza | Tabla de alternativas (`RD3_02_alternativas_<provincia>.csv`): A, B, C, D y la suya (E) | ¿Usaron las columnas de su amenaza? (Rx1day y R95p para inundación; CDD para sequía; factor de El Niño si sus lluvias fuertes llegan con El Niño) |
| **3. Decidir con criterios explícitos** | Los pesos de C2 con la razón de cada uno; los descartes y su razón; la alternativa elegida; y la **comprobación**: qué cambia entre C1 y C2 | Registro de decisiones (`RD3_02_registro_decisiones_<provincia>.csv`) y figura `g7` del criterio elegido | ¿Cada peso tiene una razón ligada a la amenaza, no a un modelo? ¿Dicen qué parte de la decisión no es robusta? |
| **4. Anticipar las consecuencias** | Qué pasa si la decisión se equivoca: qué rasgo de la amenaza reproducen mal los modelos elegidos (por ejemplo, el aumento de la lluvia con El Niño) y, por eso, qué parte de la proyección será **menos creíble**; quién se vería afectado si se confía en ella; y al menos **dos limitaciones** de su comparación | Tabla de alternativas, sección 3.5 y capítulo 2 | ¿Nombraron a un afectado concreto (barrio, obra, sistema) y una limitación propia? |
| **5. Decir cómo se aplica** | Quién usaría el resultado (por ejemplo, la unidad de gestión de riesgos del GAD o la SNGR), en qué instrumento (plan de reducción de riesgos, PDOT, norma de diseño de una obra del capítulo 2) y **cómo comunicaría la incertidumbre** (un rango, no un solo número, y una advertencia) | Capítulo 2 (medidas) y las columnas de rango de la tabla de alternativas | ¿Un técnico del GAD sabría qué hacer con su recomendación? |

**Una aclaración sobre las consecuencias.** En la Unidad IV no se usarán los valores históricos de los modelos tal cual, sino **cuánto cambian** del presente al futuro. Por eso un modelo que sobrestima el Rx1day de hoy no lleva automáticamente a obras sobredimensionadas. Lo que su sesgo dice es cuánto se puede **creer** su señal de cambio: un modelo que no reproduce la respuesta a El Niño difícilmente dirá bien cómo cambiarán las lluvias de El Niño.

### 5.4 Cómo trabajar la sección 12 sin hacer trampa

1. **Trabajen en el Drive oficial del equipo, los dos juntos.** El registro de ese Drive es el que va al anexo B (el otro integrante puede ejecutar la sección 12 para practicar, pero ese registro no se entrega).
2. **C1 primero, sin cambiar nada.** Es la línea base: da el mismo orden que el ranking para la amenaza de la sección 10.
3. **Partan de la amenaza prioritaria, no de los modelos.** Si su capítulo 2 priorizó inundaciones, el Rx1day y el R95p pesan más; si priorizó sequía, el CDD; si las lluvias fuertes de su provincia llegan con El Niño, el factor de El Niño. Escriban la amenaza en `AMENAZA_PRIORITARIA` y **úsenla igual en C1 y en C2**: lo que cambia entre los dos son los pesos, no el problema.
4. **Cada integrante propone sus pesos por escrito, con una razón por peso** («Rx1day 3, porque las obras de drenaje se diseñan con la lluvia de un día»). Acuerdan un juego y lo escriben en el borrador **antes** de ejecutar C2.
5. **El registro guarda todas las ejecuciones**, con la hora de Ecuador, aunque repitan el nombre. Si ejecutan C2 varias veces con pesos distintos, el docente lo verá: expliquen en la etapa 3 por qué cambiaron. Probar pesos hasta que gane el modelo preferido es justificar, no decidir.
6. **Descartar también es decidir.** `EXCLUIR_R_NEGATIVA = True` deja fuera los modelos con el ciclo anual de la lluvia al revés; `FACTOR_EL_NINO_MINIMO` (escrito con punto, por ejemplo `1.15`) deja fuera los que no responden a El Niño. Úsenlos solo con una razón escrita, y no usen el factor mínimo en la Sierra o la Amazonía sin mirar antes su factor observado. El descarte se aplica al ranking y a las alternativas A, B y E; C y D se calculan sin descarte, como referencia.
7. **Comparen C2 con C1** (y, si quieren, con un C3 razonable). Si el primer modelo se mantiene, la decisión es robusta; si los puestos 2 y 3 cambian, díganlo en la etapa 4.
8. **Ejecuten al final el criterio que eligieron.** La figura se guarda con el nombre del criterio (`RD3_02_g7_C2_<provincia>.png`) y el archivo de alternativas conserva la última ejecución de cada criterio.

### 5.5 Ejemplo resuelto: Santa Elena

*Santa Elena no es la provincia de ningún equipo. Los números son de una ejecución real del cuaderno del 13 de diciembre de 2026; los suyos serán otros. La forma es la que se califica: no copien la decisión.*

**Lo que salió del cuaderno.** ERA5 da en Santa Elena un Rx1day medio de 46,4 mm (CORe, 20,0 mm) y un factor de El Niño de 1,96: en los años de El Niño, la lluvia de diciembre a mayo casi se duplica. **Ningún modelo** queda a menos de 0,15 de ese factor: van de 1,02 (UKESM1-0-LL) a 1,58 (CNRM-CM6-1). El ranking en las medias y el ranking para la amenaza coinciden en 1 de 3 (solo MRI-ESM2-0). Tres modelos tienen el ciclo anual de la lluvia al revés: ACCESS-CM2 (r −0,61), UKESM1-0-LL (−0,31) y CNRM-CM6-1 (−0,16), que es tercero para la amenaza.

**Registro de decisiones del equipo** (amenaza en las dos filas: «Inundación por lluvias de El Niño»):

| Ejecución | Criterio | Pesos (Rx1day, R95p, CDD, El Niño, ranking en las medias) | Descarte | Tres primeros |
|---|---|---|---|---|
| 1 | C1 (línea base) | 1, 1, 1, 1, 0 | Ninguno | MRI-ESM2-0, MPI-ESM1-2-HR, CNRM-CM6-1 |
| 2 | C2 (el del equipo) | 3, 2, 0, 3, 1 | r < 0 (ACCESS-CM2, CNRM-CM6-1, UKESM1-0-LL) | MRI-ESM2-0, CESM2, MPI-ESM1-2-HR |

**Tabla de alternativas con C2** (Tabla 3.5 del capítulo; se omiten las columnas del CDD porque la amenaza no es la sequía):

| Alternativa | Modelos | Sesgo lluvia media | Error Rx1day | Rango Rx1day | Error R95p | Diferencia factor El Niño | Rango factor El Niño |
|---|---|---|---|---|---|---|---|
| A. El mejor | MRI-ESM2-0 | −22 % | +38 % | 0 mm | +1 % | −0,41 | 0 |
| B. Los 3 mejores con C2 | MRI-ESM2-0, CESM2, MPI-ESM1-2-HR | +29 % | +16 % | 26 mm | +13 % | −0,54 | 0,36 |
| C. Los 12 | todos | +132 % | +47 % | 127 mm | +95 % | −0,68 | 0,56 |
| D. Los 3 mejores en las medias | MRI-ESM2-0, NorESM2-MM, CESM2 | −11 % | +6 % | 39 mm | −12 % | −0,48 | 0,18 |

**Así quedaría la sección 3.6** (alrededor de una página de texto):

> **3.6.1 El problema.** La unidad de gestión de riesgos del GAD de Santa Elena necesita saber con qué modelos proyectar, en la Unidad IV, las lluvias que causan inundaciones en la provincia. En Santa Elena esas lluvias llegan con El Niño: en ERA5, la lluvia de diciembre a mayo de los años de El Niño es 1,96 veces la de los años neutros (1981–2014), y el Rx1day medio es de 46,4 mm (1995–2014). La restricción es doble: ningún modelo reproduce ese aumento (el más cercano, CNRM-CM6-1, da 1,58) y el mejor modelo en las medias no coincide con los mejores para la amenaza (1 de 3).
>
> **3.6.2 Alternativas.** Comparamos cuatro (Tabla 3.5): usar solo el mejor modelo (A), los tres mejores con nuestros criterios (B), los 12 modelos (C) y los tres mejores en las medias (D). D tiene el menor sesgo en la lluvia media (−11 %) y el menor error en el Rx1day (+6 %), pero ese error pequeño es una compensación: NorESM2-MM subestima el Rx1day en 47 % y MRI-ESM2-0 lo sobrestima en 38 %. A sobrestima el Rx1day en 38 % y, por ser un solo modelo, esconde la incertidumbre (rango 0). C muestra toda la incertidumbre (127 mm de rango en el Rx1day), pero su promedio llueve 132 % de más.
>
> **3.6.3 Criterios y decisión.** Fijamos estos pesos antes de ejecutar C2: Rx1day 3, porque el drenaje se diseña con la lluvia de un día; El Niño 3, porque las inundaciones de la provincia ocurren en esos años; R95p 2, por la lluvia acumulada de los días intensos; ranking en las medias 1; CDD 0, porque no evaluamos la sequía. Descartamos los modelos con el ciclo anual al revés (r < 0), porque un modelo que llueve en los meses secos puede acertar un índice por casualidad. Con esos criterios elegimos la **alternativa B: MRI-ESM2-0, CESM2 y MPI-ESM1-2-HR**. Su error en el Rx1day (+16 %) depende menos de una compensación que el de D: en B solo MPI-ESM1-2-HR queda por debajo de ERA5 (−19 %), mientras que en D NorESM2-MM queda en −47 %. Además, los tres tienen el ciclo anual de la lluvia bien orientado (r de 0,80 a 0,97). La comprobamos con la línea base (C1, pesos iguales y sin descarte): MRI-ESM2-0 y MPI-ESM1-2-HR siguen entre los tres primeros; CNRM-CM6-1 entra en C1 solo porque no descartamos su ciclo al revés. La decisión es robusta en dos de los tres modelos.
>
> **3.6.4 Consecuencias y limitaciones.** El punto débil de B es El Niño: sus tres modelos aumentan la lluvia de diciembre a mayo en sus años de El Niño solo 1,18 a 1,55 veces, frente a 1,96 en la observación. Su señal de cambio para las lluvias de El Niño será la parte **menos creíble** de la proyección. Si el GAD la tomara al pie de la letra, los barrios de zonas bajas que el capítulo 2 identificó como inundables en esos años podrían quedar con una falsa seguridad. Limitaciones: ERA5 y CORe difieren 57 % en el Rx1day (la observación es incierta); en varios modelos la provincia cae en 1 o 2 celdas (CanESM5, en 1); cada modelo tiene de 6 a 15 años de El Niño, una muestra pequeña.
>
> **3.6.5 Cómo se aplica.** La unidad de gestión de riesgos usaría el rango de los tres modelos, no un solo valor, para revisar las medidas del plan de reducción de riesgos del capítulo 2, con una advertencia por escrito: los modelos elegidos reproducen mejor la lluvia de un día que el aumento de la lluvia con El Niño, así que lo que proyecten para los años de El Niño debe leerse con más cautela. La decisión se revisará en la sección 5 con los resultados del downscaling.

**Por qué este ejemplo tendría «Logrado» en el criterio 4:** cada etapa tiene un número propio; las alternativas se comparan con la misma tabla y en los índices de la amenaza; los pesos tienen su razón ligada a la amenaza; la decisión se comprueba con C1 y se dice qué parte no es robusta; las consecuencias dicen qué parte de la proyección es menos creíble y a quién afecta; la aplicación dice quién, en qué instrumento y cómo se comunica la incertidumbre.

### 5.6 Lo que baja la nota en la decisión

| Débil | Por qué | Mejor |
|---|---|---|
| «Usaremos CESM2 porque es el mejor.» | No dice mejor en qué, no hay alternativas ni criterios | «Entre cuatro alternativas, elegimos ___ porque, con los pesos que fijamos (Rx1day 3, …), ___» |
| «Usaremos los 12 modelos para considerar la incertidumbre.» | Ignora que el promedio de los 12 hereda los errores comunes (en Manabí, +136 % en la lluvia media) | «Los 12 muestran toda la incertidumbre (rango de ___ mm en el Rx1day), pero su promedio sobrestima ___ %; por eso ___» |
| Pesos cambiados hasta que gana el modelo preferido | Es justificar, no decidir; el registro guarda cada ejecución | Pesos con su razón escrita antes y una comprobación con C1 |
| «Si nos equivocamos habría problemas.» | Consecuencia genérica | «Los modelos elegidos subestiman el aumento de la lluvia con El Niño (___ frente a ___): su proyección para esos años es la menos creíble, y el barrio ___ depende de ella» |
| «Hay que comunicar la incertidumbre.» | No dice cómo | «Entregaremos al GAD el rango de los tres modelos (de ___ a ___ mm) y no un solo número, con la advertencia de que ___» |

## 6. Qué entregar en el capítulo 3 (secciones 2 y 3)

| Sección del capítulo | Qué va | Salidas del cuaderno | Pregunta del cuaderno |
|---|---|---|---|
| **2.1** Los modelos usados | La tabla de modelos (nombre, centro, país, resolución, ECS, celdas) y una lectura de la resolución | Tabla de la sección 4 · `RD3_02_modelos_<provincia>.csv` | 1 |
| **2.2** Climatología y ciclo anual | Las figuras `g1` y `g2` leídas con las cuatro preguntas, con meses y cifras, y al menos una causa física de los errores | `g1`, `g2`, sección 6.1 · `RD3_02_climatologia_1995_2014_<provincia>.csv` | 2 |
| **3.1** Métricas en las medias | Las fórmulas con su unidad y su lectura, el cálculo a mano como ejemplo, la tabla de métricas resumida y el Taylor de la lluvia | Sección 7 · `g4` · `RD3_02_metricas_precipitacion_<provincia>.csv` | 3 |
| **3.2** Extremos | La tabla y la figura de extremos, con números y con la advertencia de escala | `g5` · `RD3_02_extremos_<provincia>.csv` | 4 |
| **3.3** El Niño | El factor observado y el de cada modelo, cuántos lo reproducen, por qué los años propios y la limitación ONI/ICEN | `g6` · `RD3_02_el_nino_<provincia>.csv` | 5 |
| **3.4** Rankings | Los dos rankings, si coinciden y por qué un modelo sube o baja | Sección 10 · `RD3_02_ranking_<provincia>.csv` | 6 |
| **3.5** Incertidumbre | El error común frente al desacuerdo, con un número de cada uno, y el vínculo con E4 y E5 del paso 1 | Sección 11 · `RD3_02_incertidumbre_<provincia>.csv` | 7 |
| **3.6** Decisión preliminar (habilidad blanda) | Las cinco etapas de la sección 5 de esta guía, con un subtítulo por etapa, en hasta 1,5 páginas de texto (sin contar la tabla y la figura) | Sección 12 · `g7` del criterio elegido · `RD3_02_alternativas_<provincia>.csv` · `RD3_02_registro_decisiones_<provincia>.csv` | 8 |
| **Anexo B** | Las tablas completas de métricas, extremos, El Niño y rankings; el registro de decisiones; los enlaces a los cuadernos de **los dos integrantes**; la lista de archivos; la declaración de uso de IA | Todos los CSV | — |

| Débil | Buena |
|---|---|
| «Los modelos no representan bien los extremos.» | «Frente a ERA5 (52,9 mm), el Rx1day medio de los modelos va de 28,8 mm (NorESM2-MM, −46 %) a 123,6 mm (CanESM5, +134 %). Ocho de los 12 dan más que ERA5: ese exceso no es de escala sino de lluvia de más. CORe, con ~0,7°, da 27,4 mm: la observación misma es incierta.» *(Manabí)* |
| «Algunos modelos sí simulan El Niño.» | «Con sus propios años de El Niño, 4 de los 12 modelos quedan a menos de 0,15 del factor observado con ERA5 (1,45); UKESM1-0-LL da 1,03: no sirve para estudiar cómo cambiarán las lluvias de El Niño en Manabí.» *(Manabí)* |
| «CNRM-CM6-1 es el segundo mejor modelo.» | «CNRM-CM6-1 es segundo para la amenaza por su CDD (20 días frente a 24 de ERA5) y su factor de El Niño (1,48 frente a 1,45), pero su ciclo anual de la lluvia va al revés (r −0,36) y sobrestima el Rx1day en 58 %: su buen puesto depende de dos de los cuatro criterios.» *(Manabí)* |

## 7. Si no hay internet o no hay energía

El cuaderno necesita internet **al principio** (código del curso y los modelos, unos 3 MB) y en la sección 9 (el ONI de NOAA). Lo descargado queda en Drive: si se corta después de la sección 4, sigan cuando vuelva, sin repetir la descarga. Si uno de los dos integrantes no tiene servicio, el otro ejecuta el cuaderno y comparte la carpeta; el que no pudo lo ejecuta cuando vuelva (regla 1 de la [plantilla](capitulo-3_plantilla.md#cómo-organizar-el-trabajo-del-equipo)). La sección 12 se puede repetir sin internet una vez ejecutadas las anteriores en la misma sesión. El plazo del borrador sigue la regla de contingencia de la [guía formativa](guia_formativa.md).

## Anexo A. Preguntas para el capítulo 3 (las mismas del cuaderno)

Respóndanlas **dentro del texto** de cada sección, no como cuestionario.

1. **(Sección 2.1)** ¿Qué resolución tienen los modelos y cuántas celdas tocan su provincia? ¿Qué implica para los extremos?
2. **(Sección 2.2)** ¿Qué modelos ubican la temporada lluviosa en los mismos meses que ERA5 y cuáles no? Dé dos ejemplos con números (mes, mm y %) y una causa física.
3. **(Sección 3.1)** Con el modelo del ejemplo y la tabla de métricas: ¿por qué una correlación alta no garantiza un modelo bueno? Use un modelo con r alta y sesgo grande.
4. **(Sección 3.2)** ¿Cuánto se equivocan los modelos en el Rx1day, el R95p y el CDD (en %)? ¿Cuántos dan un Rx1day mayor que ERA5 (la escala no lo explica) y cuántos menor (puede ser en parte escala)? ¿Cuánto difieren ERA5 y CORe?
5. **(Sección 3.3)** ¿Cuál es el factor de El Niño observado en su provincia y cuántos modelos lo reproducen? ¿Por qué se usan los años de El Niño de cada modelo y no los observados?
6. **(Sección 3.4)** ¿Coinciden los tres primeros del ranking en las medias con los del ranking para la amenaza? ¿Cuál usaría para la gestión del riesgo y por qué?
7. **(Sección 3.5)** ¿Qué es mayor en su provincia: el error común de los modelos o el desacuerdo entre ellos? Relacione el desacuerdo en el calentamiento futuro con E4 y E5 del paso 1.
8. **(Sección 3.6, resolución de problemas)** ¿Qué modelos propone usar en la Unidad IV para proyectar la amenaza prioritaria de su provincia? Respóndalo en cinco etapas: el problema con sus datos, al menos tres alternativas, los criterios con su razón y su comprobación frente a la línea base (C1), las consecuencias de equivocarse, y quién usaría el resultado, en qué instrumento y cómo comunicaría la incertidumbre.

## Anexo B. Los archivos que deja el cuaderno y qué tiene cada uno

Todos en `Mi unidad/CC_Riesgos/practica-3/<provincia>/`. Los CSV usan punto y coma (;) como separador y coma decimal: se abren directamente en Excel en español.

| Archivo | Qué tiene | Columnas principales |
|---|---|---|
| `RD3_02_modelos_<provincia>.csv` | Los 12 modelos | centro, país, resolución, ECS (°C), celdas |
| `RD3_02_climatologia_1995_2014_<provincia>.csv` | El promedio de cada mes de cada modelo y de cada observación | mes, serie, temperatura (°C), precipitación (mm/mes) |
| `RD3_02_metricas_precipitacion_<provincia>.csv` y `…_temperatura_…` | Las métricas de cada modelo frente a ERA5 | sesgo, sesgo_pct (solo lluvia), rmse, r, sd_ratio, rmse_c |
| `RD3_02_extremos_<provincia>.csv` | Los índices medios 1995–2014 | Rx1day_mm, R95p_mm, CDD_dias, P95_mm, años, y el error en % frente a ERA5 de cada índice |
| `RD3_02_el_nino_<provincia>.csv` | El factor de El Niño 1981–2014 | años de El Niño, años neutros, lluvia dic–may en cada grupo, factor |
| `RD3_02_ranking_<provincia>.csv` | El ranking para la amenaza y el de las medias | puesto en cada criterio, suma de puestos, orden, puesto en las medias |
| `RD3_02_incertidumbre_<provincia>.csv` | Error común y desacuerdo | observación, media de los modelos, menor y mayor modelo |
| `RD3_02_registro_decisiones_<provincia>.csv` | Una fila por **cada ejecución** de la sección 12, también las que repiten un criterio | número de ejecución, criterio, fecha y hora de Ecuador, amenaza, pesos, reglas de descarte, modelos descartados, tres primeros, coincidencias con la sección 10 |
| `RD3_02_alternativas_<provincia>.csv` | Las alternativas de la última ejecución de cada criterio | criterio, alternativa, modelos, N, sesgo de la lluvia media (%), error (%) y rango del Rx1day, del R95p y del CDD, diferencia y rango del factor de El Niño |
| `RD3_02_metadatos.json` | Quién, cuándo, qué provincia, periodo, modelos y fuentes | — |
| `RD3_02_g1_<provincia>.png` a `RD3_02_g6_<provincia>.png` y `RD3_02_g7_<criterio>_<provincia>.png` | Las figuras: ciclo anual de temperatura y de lluvia, Taylor de temperatura y de lluvia, extremos, El Niño y una figura de decisión por cada criterio | — |

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
