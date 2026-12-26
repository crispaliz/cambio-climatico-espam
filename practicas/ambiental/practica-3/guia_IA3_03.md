# Guía del estudiante — IA3_03 · Evaluación de los modelos y decisión: métricas, diagrama de Taylor, ranking y qué modelos usar

**Cambio Climático · Ingeniería Ambiental · ESPAM MFL** · Guía CC-IAM-P3-03-G · Versión 1.1 · diciembre de 2026

| | |
|---|---|
| Cuaderno | [`IA3_03_evaluacion_modelos`](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_03_evaluacion_modelos.ipynb) (versión 1.1) |
| Paso de la práctica | **Paso 3**: métricas, diagrama de Taylor, ranking, incertidumbre (secciones 1 a 8 del cuaderno) y **decisión** de qué modelos usar (sección 9) |
| Pregunta que responde | ¿Qué modelos representan mejor el clima de mi provincia, cuánto se equivocan, por qué no coinciden y cuáles conviene usar para proyectarlo? |
| Cuándo | Miércoles 23 de diciembre de 2026, 11:00–13:00 (2 horas con el docente) y 2 horas sin docente |
| Necesita | Haber ejecutado **`IA3_02`** con la misma provincia; su capítulo 2 (la ficha de riesgo del sitio: qué amenaza o uso ambiental priorizó); una calculadora (la del teléfono sirve) |
| Deja en su Drive | En `Mi unidad/CC_Ambiental/practica-3/<provincia>/`: 6 tablas CSV, los metadatos y 4 figuras o más (`g1`, `g2` y una `g3` por criterio de decisión: como mínimo C1 y C2). Lista completa en el anexo B de esta guía |
| Va al capítulo 3 | Sección 3 (3.1 métricas, 3.2 diagrama de Taylor, 3.3 ranking, 3.4 incertidumbre y **3.5 decisión preliminar**, donde se califica la habilidad blanda) y la tabla completa de métricas y el registro de decisiones del anexo B |
| Nivel | Básico en lo técnico: no hay que programar, solo completar formularios, ejecutar y leer resultados. Exigente en la lectura: cada frase lleva un número |

**Cómo usar esta guía.** La sección 3 dice qué hacer en cada celda del cuaderno y qué debe salir. La sección 4 explica cómo leer cada tabla y cada figura, con frases modelo. La sección 5 explica la decisión de la sección 9 del cuaderno (resolución de problemas complejos), con un ejemplo resuelto. La sección 6 dice qué va en cada parte del capítulo. Los ejemplos de las secciones 3 y 4 son de **Manabí** y el de la decisión es de **Santa Elena** (ejecuciones del 13 de diciembre de 2026). **Sus números serán otros**: use los ejemplos para ver la forma, no para copiar. Si su provincia es Manabí o Santa Elena, su decisión debe partir de **su** ficha de riesgo y de **sus** pesos; un texto igual al del ejemplo no se califica.

## 1. Antes de empezar

- [ ] `IA3_02` ya se ejecutó con su provincia: en `Mi unidad/CC_datos/<provincia>/` están `cmip6_mensual_<provincia>.csv` y `cmip6_modelos.csv`.
- [ ] Leyó el **glosario y las fórmulas** de la [plantilla del capítulo 3](capitulo-3_plantilla.md#glosario-y-fórmulas): sesgo, RMSE, correlación, cociente de desviaciones, diagrama de Taylor, ranking, dispersión entre modelos, ECS, alternativa, peso, puntaje y decisión robusta.
- [ ] Tiene el borrador de la sección 2 (de `IA3_02`): la sección 3 parte de lo que vio ahí.
- [ ] Tiene a mano su **capítulo 2**: qué amenaza o qué uso ambiental del sitio priorizó (agua para riego o consumo, un humedal, un cultivo, un embalse, la calidad de un río…). Lo necesita en la sección 9.

**Decimales:** Python escribe con punto (81.6) y esta guía con coma (81,6). Es el mismo número. En el capítulo, escriba con coma. En las celdas «Escriba aquí» que piden un número decimal, escríbalo **con punto**.

## 2. Cuatro ideas que debe tener claras antes de ejecutar

1. **Se comparan climatologías, no años.** Una simulación histórica no copia los años reales: cada modelo tiene su propio tiempo. Por eso las métricas se calculan sobre la **climatología 1995–2014** (los 12 promedios mensuales del modelo frente a los 12 de ERA5), nunca año por año. Si escribe «el modelo no reprodujo la lluvia de 1998», el error es suyo, no del modelo.
2. **Ninguna métrica sola dice si un modelo es bueno.**

   | Métrica | Responde | Ideal | Trampa |
   |---|---|---|---|
   | **Sesgo** | ¿Se pasa o se queda corto, en promedio? | 0 | Puede ser 0 si se equivoca +100 en unos meses y −100 en otros |
   | **RMSE** | ¿Cuánto se equivoca en un mes típico? | 0 | Mezcla el sesgo con los errores de forma: no dice cuál de los dos domina |
   | **r** | ¿Sube y baja en los mismos meses? | 1 | Puede ser 0,9 con el triple de lluvia: **no mide el tamaño del error** |
   | **Desv. M / desv. O** | ¿Su ciclo anual es tan marcado como el real? | 1 | Un ciclo plano (< 1) puede tener poco RMSE si la observación también varía poco |

3. **El mejor modelo depende de la pregunta.** El mejor en temperatura no es el mejor en lluvia; el que acierta la cantidad de lluvia puede ubicarla en los meses equivocados. Por eso, en la sección 9, **usted** decide qué rasgo del clima importa más para su uso ambiental.
4. **Error no es lo mismo que incertidumbre.** El sesgo de un modelo es un **error** (se puede medir frente a la observación). El desacuerdo entre modelos es la **incertidumbre de modelo**. Un promedio de modelos puede tener poco error porque unos se pasan y otros se quedan cortos: los errores se compensan, pero el desacuerdo sigue ahí.

## 3. Paso a paso, celda por celda

Cada sección del cuaderno tiene un recuadro **«Qué debe ver»**. Después de ejecutar cada celda, compárelo con lo que salió. Si no coincide, busque la columna «Si algo sale mal».

**Plan de la clase del miércoles 23 (2 h con el docente):** secciones 1 a 3 (10 min) · sección 4 con la calculadora (30 min) · secciones 5 y 6 (30 min) · sección 7 (20 min) · sección 8 (10 min) · presentación de la sección 9 (20 min). **Sin docente (2 h):** sección 9 (C1, sus pesos por escrito, C2 y la comprobación), guardar, y el borrador de las secciones 3.1 a 3.5.

**Sección 1. Datos del estudiante** · *Escriba aquí*

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Escribe su nombre en `ESTUDIANTE` y elige en `PROVINCIA` **la misma provincia de las prácticas 1 y 2** | `Estudiante: Ana Pérez · provincia de Manabí` | Si cambia algo después, ejecute de nuevo **todas** las celdas siguientes |

**Sección 2. Preparar el entorno**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta y acepta la conexión con Google Drive con la cuenta del curso | `Mounted at /content/drive` y dos rutas que terminan en su provincia sin tildes ni espacios (`.../CC_datos/manabi`, `.../CC_Ambiental/practica-3/manabi`) | Si no pide la conexión, en el menú: **Entorno de ejecución › Reiniciar sesión** y ejecute desde la sección 1 |

**Sección 3. Cargar los modelos y la observación**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta. Lee lo que dejó `IA3_02` y calcula las climatologías 1995–2014 | `Archivos CMIP6 ya presentes en su carpeta…` y `12 modelos · referencias: ERA5, CORe · periodo 1995–2014` | «No están los modelos CMIP6… Ejecute primero IA3_02»: hágalo con la misma provincia y vuelva aquí. Si aparece «Falta …serie_mensual…», ejecute CR01 y CR02 de la práctica 1 |

**Sección 4. Las métricas, paso a paso con un modelo** · *Escriba aquí*

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Elige un modelo en `MODELO_EJEMPLO`, ejecuta y **comprueba con la calculadora**: (1) suma la columna `M − O` y divide entre 12: es el sesgo; (2) suma la columna `(M − O)²`, divide entre 12 y saca la raíz: es el RMSE | Una tabla de 12 meses y cuatro columnas, y cinco líneas de cálculo. Con MRI-ESM2-0 en Manabí: sesgo 64,5 mm/mes (+50 % de 128,9), RMSE 81,6 mm/mes, r 0,87, cociente 0,85, y la comprobación 81,6² = 64,5² + 50,1² (6661 = 4155 + 2507) | Si su calculadora da otra cosa, revise que dividió entre 12 y no entre 11. Diferencias de pocas unidades son de redondeo: el cuaderno usa los valores sin redondear |

**Sección 5. Métricas de los 12 modelos frente a ERA5**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta | Dos tablas de 13 filas (12 modelos y la media del conjunto): temperatura (°C) y precipitación (mm/mes, con el sesgo en %) | Si una fila sale con `NaN`, a ese modelo le falta algún mes: dígalo como limitación y siga |

**Sección 6. El diagrama de Taylor**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta y lee con las reglas de la sección 4.3 de esta guía | Dos diagramas (`g1` temperatura, `g2` precipitación) con 12 marcas y una estrella «Obs» en el radio 1, y dos líneas con los tres modelos más cercanos | Si algún modelo tiene r negativa, el diagrama es un **semicírculo** y ese modelo queda a la izquierda, marcado «(r < 0)»: no es un error |

**Sección 7. Ranking de modelos** · *Escriba aquí*

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Elige en `VARIABLE_RANKING` con qué variable ordenar (`precipitación`, `temperatura` o `ambas`) y ejecuta. Si no tiene una razón para elegir, deje `ambas` | La tabla del ranking (puestos y suma), una tabla que compara el puesto de cada modelo en temperatura, en precipitación y con CORe, y quizá líneas «Bueno en una variable, malo en la otra» | Si cambia la variable, ejecute de nuevo las secciones 7, 8 y 9: la sección 9 usa este ranking |

**Sección 8. Incertidumbre**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta | Una tabla de dos filas (temperatura y precipitación) con el sesgo de la media del conjunto, el menor y el mayor sesgo, el RMSE de la media del conjunto y cuántos modelos tienen un RMSE menor | — |

**Sección 9. Decidir con sus criterios** · *Escriba aquí* · Es la base de la sección 3.5 del capítulo. **Antes de ejecutar, lea la sección 5 de esta guía** (en especial la 5.4).

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| (1) Escribe en `USO_PRIORITARIO` el uso o la amenaza ambiental que priorizó en el capítulo 2 y ejecuta **sin cambiar nada más** (`C1`, pesos 1, 1, 1, 1 y 0): es la línea base. (2) Escribe en papel, o en su borrador, su juego de pesos con una razón por peso. (3) Pone `NOMBRE_CRITERIO = "C2"`, sus pesos y, si los justifica, los descartes y una alternativa propia, y ejecuta. (4) Si quiere, un tercero (`C3`) para comprobar; al final, vuelve a ejecutar el criterio que eligió | Tres líneas (criterio, pesos, descartados), más una por cada modelo descartado; la tabla del ranking con sus pesos; los tres primeros y cuántos coinciden con la sección 7; la tabla de alternativas A a D (y E si escribió una); la figura `g3_<criterio>`; dos archivos guardados y una línea con cuántas ejecuciones tiene el registro | «Escriba su uso prioritario…» o «Escriba un nombre en NOMBRE_CRITERIO»: complete ese campo. «Ningún criterio disponible tiene peso»: dé un peso mayor que 0 a un criterio. «Se excluyeron todos los modelos»: afloje las reglas de descarte. «ECS_MAXIMO debe ser un número escrito con punto»: escriba `5.0`, no `5,0`. «⚠ Estos nombres no son de la lista»: copie los nombres exactos de la tabla de la sección 5 (por ejemplo `CNRM-CM6-1`, no `CNRM`; las mayúsculas no importan). En `ECS_MAXIMO`, escriba el decimal con punto (`5.0`), no con coma. Si aparece «tiene los mismos modelos que…», esas dos alternativas cuentan como una: escriba una alternativa propia (E) distinta |

**Guardar los productos** · Ejecuta. Debe ver la lista de archivos `IA3_03_*` de su carpeta (anexo B de esta guía). Comparta el cuaderno «cualquier persona con el enlace» para el anexo B del capítulo.

**Los avisos «⚠ …»** no son errores de Python: avisan de una limitación o de un dato que falta. El cuaderno sigue, pero el capítulo debe nombrar la limitación o resolver el dato.

## 4. Cómo leer cada salida

Para cada salida: **qué muestra**, **cómo se lee** (con una frase modelo para completar), el **ejemplo de Manabí** y el **error frecuente** que baja la nota.

### 4.1 El cálculo paso a paso (sección 4) → sección 3.1

**Qué muestra:** para un modelo, los 12 meses de la observación (O) y del modelo (M), su diferencia y la diferencia al cuadrado.
**Cómo se lee:** el sesgo es el promedio de los 12 errores (los positivos y los negativos se cancelan); el RMSE eleva cada error al cuadrado antes de promediar (no se cancelan); por eso RMSE² = sesgo² + RMSE centrado², y el RMSE nunca es menor que el sesgo sin signo. La desviación es la desviación estándar poblacional (se divide entre 12, como DESVEST.P en Excel).
**Frase modelo:** «El sesgo de ___ es de ___ mm/mes (___ % de ___ mm/mes): llueve ___ que ERA5. Su RMSE, ___ mm/mes, se reparte entre el sesgo (___² = ___) y el error de forma y amplitud (RMSE centrado ___; ___² = ___): la mayor parte de su error es ___.»
**Ejemplo (Manabí, MRI-ESM2-0):** «El sesgo es de +64,5 mm/mes (+50 % de 128,9 mm/mes): MRI-ESM2-0 llueve la mitad más que ERA5. Su RMSE, 81,6 mm/mes, se reparte entre el sesgo (64,5² = 4155) y el error de forma y amplitud (RMSE centrado 50,1; 50,1² = 2507): la mayor parte de su error es un exceso parejo de lluvia, no un ciclo mal dibujado. Con r = 0,87, la temporada lluviosa está en los meses correctos.»
**Error frecuente:** poner la fórmula sin la unidad (mm/mes) o sin decir qué significa el número.

### 4.2 Tablas de métricas (sección 5) → sección 3.1 y anexo B

**Qué muestran:** sesgo, RMSE, r y cociente de desviaciones de los 12 modelos y de la media del conjunto, en temperatura y en lluvia.
**Cómo se leen:** busque tres casos y descríbalos con sus números: (1) el modelo con **menor RMSE**; (2) un modelo con **r alta y sesgo grande** (forma buena, tamaño malo); (3) un modelo con **r negativa** (ciclo al revés). Compare la media del conjunto con los modelos.
**Ejemplo (Manabí, lluvia):** «CESM2 tiene el menor RMSE (76,0 mm/mes; sesgo +31 %, r 0,87). EC-Earth3 reproduce la forma (r 0,82) pero llueve el triple (sesgo +207 %, RMSE 273 mm/mes): una correlación alta no garantiza un buen modelo. ACCESS-CM2 (r −0,74), UKESM1-0-LL (r −0,51) y CNRM-CM6-1 (r −0,36) tienen el ciclo al revés. La media del conjunto (sesgo +136 %, RMSE 191 mm/mes) no mejora mucho: cinco modelos tienen un RMSE menor, porque casi todos se equivocan hacia el mismo lado y los errores no se compensan.»
**Ejemplo (Manabí, temperatura):** «El ciclo anual observado de la temperatura varía poco (menos de 2 °C entre el mes más cálido y el más frío), por eso r es poco confiable: CanESM5 tiene r −0,65 con un sesgo de −1,1 °C. En temperatura conviene leer el sesgo y el RMSE: MPI-ESM1-2-HR (sesgo +0,13 °C, RMSE 0,50 °C) y MRI-ESM2-0 (+0,07 °C, 0,55 °C) son los más cercanos; diez de los 12 modelos son más fríos que ERA5.»
**Error frecuente:** «el modelo con mayor r es el mejor». La r no mide el tamaño del error.

### 4.3 Diagramas de Taylor, figuras `g1` y `g2` (sección 6) → sección 3.2

**Qué muestran:** en una figura, la correlación (ángulo), el cociente de desviaciones (distancia al centro) y el error de forma (distancia a la estrella «Obs»).
**Cómo se leen, en cuatro reglas:** (1) cuanto más cerca de la estrella, mejor reproduce el modelo la **forma y la amplitud** del ciclo anual (los arcos punteados, numerados de 0,25 a 1, son el RMSE centrado dividido por la desviación de la observación); (2) dentro del arco discontinuo (radio 1), el ciclo anual del modelo es más plano que el real; fuera, más exagerado; (3) a la izquierda del eje vertical están los modelos con **r negativa**: su ciclo anual va al revés del observado; (4) **el diagrama no muestra el sesgo**: léalo siempre junto con la tabla.
**Ejemplo (Manabí, lluvia):** «Los más cercanos a la estrella son MRI-ESM2-0, NorESM2-MM y EC-Earth3. Pero EC-Earth3, junto a la estrella por su forma, llueve el triple (sesgo +207 %): el diagrama de Taylor no lo muestra.»
**Error frecuente:** decir que el modelo más cercano a la estrella «es el mejor». Es el mejor **en la forma**; puede tener un sesgo grande.

### 4.4 Ranking (sección 7) → sección 3.3

**Qué muestra:** el puesto de cada modelo en cada métrica (1 = mejor) y la suma de puestos; la menor suma va primero y, a igual suma, el de menor RMSE. La segunda tabla compara el puesto en temperatura, en precipitación y en precipitación con CORe como referencia.
**Cómo se lee:** compare los puestos de cada modelo y busque los que más cambian: ahí está la lección. Un ranking **siempre** se informa con su variable, su referencia y sus métricas.
**Ejemplo (Manabí, «ambas»):** «Con las dos variables y cuatro métricas frente a ERA5, CESM2, MPI-ESM1-2-HR y MRI-ESM2-0 quedan primeros. EC-Earth3 es el primero en temperatura pero el noveno en precipitación (llueve el triple). Con CORe como referencia, los cuatro primeros en precipitación son los mismos, en otro orden: el ranking de la lluvia no depende de la referencia elegida.»
**Error frecuente:** dar un ranking sin decir con qué variable y qué referencia se hizo. Y tomar el primer puesto sin mirar en qué falla: esa pregunta es la entrada a la sección 9.

### 4.5 Tabla de incertidumbre (sección 8) → sección 3.4

**Qué muestra:** el sesgo de la media del conjunto (**error común**: cuánto se equivocan los modelos en promedio), el menor y el mayor sesgo (**desacuerdo**: cuánto difieren entre sí) y cuántos modelos tienen un RMSE menor que la media del conjunto.
**Cómo se lee:** si el rango de los sesgos va de un número negativo a uno positivo, unos modelos sobrestiman y otros subestiman: el desacuerdo es grande. Un error común grande dice que todos fallan en lo mismo (y promediarlos no lo arregla); un desacuerdo grande dice que elegir un solo modelo es apostar a uno de muchos resultados posibles.
**Ejemplo (Manabí):** «En la lluvia, el error común es de +175 mm/mes y el desacuerdo va de −54 mm/mes (NorESM2-MM) a +578 mm/mes (CanESM5): los modelos no coinciden ni en el signo del error. En la temperatura, el error común es de −0,8 °C y casi todos los modelos son más fríos que ERA5 (de −1,7 a +0,1 °C). En el futuro se suma otra fuente: como en E4 y E5 del paso 1, la ECS de estos 12 modelos va de 2,5 a 5,6 °C.»
**Error frecuente:** llamar «incertidumbre» al sesgo de un modelo. El sesgo es un error; la incertidumbre de modelo es el desacuerdo entre ellos.

### 4.6 Ranking con sus criterios, tabla de alternativas y figura `g3` (sección 9) → sección 3.5

**Qué muestran:** el orden de los modelos con **sus** pesos; la tabla de alternativas (cuánto se equivoca y cuánto discrepa cada conjunto de modelos); la figura `g3_<criterio>` con el puntaje (verde los tres primeros).
**Cómo se leen:** la sección 5 de esta guía lo explica con un ejemplo resuelto. En la tabla de alternativas, lea **siempre el sesgo junto con el rango**: un sesgo cercano a 0 con un rango grande es una compensación (unos modelos se pasan y otros se quedan cortos), no un acierto.
**Error frecuente:** copiar la tabla sin decir qué alternativa elige y por qué.

## 5. La decisión: resolución de problemas complejos

Esta sección explica la sección 9 del cuaderno y cómo se escribe la sección 3.5 del capítulo. Para no confundirlas con los **pasos** de la práctica (1 a 4), las partes de la decisión se llaman **etapas** (1 a 5).

### 5.1 Por qué es un problema complejo

En la Unidad IV tendrá que proyectar el clima de su provincia con algunos de estos 12 modelos. No hay una respuesta única: el mejor modelo en temperatura no es el mejor en lluvia; el que acierta la cantidad de lluvia puede ubicarla en los meses equivocados; promediar muchos modelos compensa los errores de unos con los de otros pero arrastra a los que fallan; usar uno solo esconde la incertidumbre; y los modelos que hoy se parecen a la observación pueden discrepar mucho en el futuro (su ECS). Las observaciones también son inciertas (ERA5 frente a CORe). Decidir aquí es **elegir con criterios explícitos, sabiendo qué se arriesga**. Eso es lo que se califica como habilidad blanda en el borrador (criterio 4 de la [guía formativa](guia_formativa.md)) y lo que se pedirá con un problema nuevo en la [sumativa](guia_sumativa.md#3-resolución-de-un-problema-complejo-habilidad-blanda).

### 5.2 Cinco palabras que va a usar

| Palabra | Qué quiere decir aquí |
|---|---|
| **Uso prioritario** | El uso o la amenaza ambiental del sitio de su capítulo 2 que más depende del clima: agua para riego o consumo, un humedal, un cultivo, un embalse, la calidad de un río, el estrés térmico… Decide qué rasgo del clima importa más |
| **Alternativa** | Un conjunto de modelos para proyectar el clima: uno solo, tres, los 12… La tabla de alternativas da el error y el rango de cada una |
| **Peso** | Cuánto cuenta un criterio en la decisión, de 0 (nada) a 5 (mucho). Se elige según el uso prioritario y se justifica en una frase |
| **Puntaje** | El puesto promedio ponderado de un modelo: Σ (peso × puesto) / Σ pesos. Ejemplo: 2.º en Temperatura con peso 3 y 5.º en Meses de la lluvia con peso 1 → (3 × 2 + 1 × 5) / 4 = 2,75. Menor es mejor; 1 = primero en todo |
| **Robusta** | Una decisión es robusta si se mantiene cuando se cambian los pesos de forma razonable (C2 frente a C1). Si cambia, no está mal: hay que decirlo |

**Los cuatro criterios y qué uso los pide** (los calcula el cuaderno con la tabla de la sección 5, sin signo):

| Criterio | Cálculo | Péselo más si su uso prioritario depende de… |
|---|---|---|
| **Temperatura** | RMSE de la temperatura (°C) | La evapotranspiración y la demanda de riego, el estrés térmico de cultivos, ganado o personas, la temperatura y el oxígeno disuelto de un río |
| **Cantidad de lluvia** | \|sesgo\| de la precipitación (%) | El volumen de agua del año: abastecimiento, recarga de acuíferos, balance hídrico de una cuenca |
| **Meses de la lluvia** | 1 − r de la precipitación | Cuándo empieza y termina la temporada lluviosa: calendario agrícola, estiaje de los ríos, temporada de incendios |
| **Contraste estacional** | \|cociente de desviaciones − 1\| de la precipitación | Qué tan secos son los meses secos frente a los lluviosos: caudales mínimos, reservorios, humedales estacionales |

El quinto criterio, **Ranking sección 7**, es el puesto del ranking que eligió en la sección 7; con peso 0 no cuenta.

**Dónde se escribe cada peso en el cuaderno:** Temperatura → `PESO_TEMPERATURA`; Cantidad de lluvia → `PESO_CANTIDAD_LLUVIA`; Meses de la lluvia → `PESO_MESES_LLUVIA`; Contraste estacional → `PESO_CONTRASTE`; Ranking sección 7 → `PESO_RANKING_SECCION_7`. Los descartes, en `EXCLUIR_R_NEGATIVA` y `ECS_MAXIMO`; la alternativa propia, en `ALTERNATIVA_PROPIA`.

### 5.3 Las cinco etapas, qué escribir en cada una y de dónde sale

| Etapa | Qué escribe en la sección 3.5 | De dónde sale el dato | Pregunta de control |
|---|---|---|---|
| **1. Definir el problema con sus datos** | Qué decisión toma (qué modelos usar en la Unidad IV), para qué uso o amenaza ambiental, en qué sitio y provincia, para quién (la junta de riego, el GAD, la empresa de agua…) y cuál es la **restricción** (lo que hace difícil la decisión), con un número | Capítulo 1 (el clima observado), capítulo 2 (la ficha de riesgo del sitio) y secciones 5 a 8 del cuaderno | ¿Alguien que no conoce su provincia entendería qué hay que decidir y por qué no es obvio? |
| **2. Comparar al menos tres alternativas** | Tres o más alternativas **distintas**, cada una con sus números: cuánto se equivoca (sesgo, RMSE, r) y cuánto discrepan sus modelos (rangos) | Tabla de alternativas (`IA3_03_alternativas_<provincia>.csv`): A, B, C, D y la suya (E) | ¿Usó las columnas de su uso prioritario? (lluvia en % para el agua del año; r para los meses; temperatura para la evapotranspiración) |
| **3. Decidir con criterios explícitos** | Los pesos de C2 con la razón de cada uno; los descartes y su razón; la alternativa elegida; y la **comprobación**: qué cambia entre C1 y C2 | Registro de decisiones (`IA3_03_registro_decisiones_<provincia>.csv`) y figura `g3` del criterio elegido | ¿Cada peso tiene una razón ligada al uso, no a un modelo? ¿Dice qué parte de la decisión no es robusta? |
| **4. Anticipar las consecuencias** | Qué pasa si la decisión se equivoca: qué rasgo del clima reproducen mal los modelos elegidos y, por eso, qué parte de la proyección será **menos creíble**; a quién o a qué afectaría (un cultivo, un humedal, una comunidad); y al menos **dos limitaciones** de su comparación | Tabla de alternativas, sección 3.4 y capítulo 2 | ¿Nombró a un afectado concreto y una limitación propia? |
| **5. Decir cómo se aplica** | Quién usaría el resultado, en qué instrumento (plan de riego, plan de manejo de un área protegida, estudio de impacto ambiental, PDOT, plan de la junta de agua) y **cómo comunicaría la incertidumbre** (un rango, no un solo número, y una advertencia) | Capítulo 2 (estrategias) y las columnas de rango de la tabla de alternativas | ¿Un técnico sabría qué hacer con su recomendación? |

**Una aclaración sobre las consecuencias.** En la Unidad IV no se usarán los valores históricos de los modelos tal cual, sino **cuánto cambian** del presente al futuro. Por eso un modelo que llueve de más hoy no lleva automáticamente a sobrestimar el agua disponible. Lo que su error dice es cuánto se puede **creer** su señal de cambio: un modelo que ubica la temporada lluviosa en los meses equivocados difícilmente dirá bien cómo cambiará la época seca.

### 5.4 Cómo trabajar la sección 9 sin hacer trampa

1. **C1 primero: escriba el uso prioritario y no cambie nada más.** Es la línea base: todos los criterios valen lo mismo. El cuaderno no ejecuta la sección 9 si `USO_PRIORITARIO` está vacío.
2. **Parta del uso prioritario, no de los modelos.** Escríbalo en `USO_PRIORITARIO` y **úselo igual en C1 y en C2**: lo que cambia entre los dos son los pesos, no el problema.
3. **Escriba sus pesos con una razón por peso antes de ejecutar C2** («Cantidad de lluvia 3, porque el reservorio depende del volumen del año»). Esa lista va a la etapa 3 del capítulo.
4. **El registro guarda todas las ejecuciones**, con la hora de Ecuador, aunque repitan el nombre. Si ejecuta C2 varias veces con pesos distintos, el docente lo verá: explique en la etapa 3 por qué cambió. Probar pesos hasta que gane el modelo preferido es justificar, no decidir.
5. **Descartar también es decidir.** `EXCLUIR_R_NEGATIVA = True` deja fuera los modelos con el ciclo anual de la lluvia al revés. `ECS_MAXIMO` (escrito con punto, por ejemplo `5.0`) deja fuera los modelos con una sensibilidad climática mayor que ese valor: el IPCC (AR6) considera muy probable que la ECS real esté entre 2 y 5 °C. Ese descarte no cambia el error de hoy, sino **el futuro** que verá en la Unidad IV: úselo solo si sabe explicarlo. El descarte se aplica al ranking y a las alternativas A, B y E; C y D se calculan sin descarte, como referencia.
6. **Tres alternativas distintas, como mínimo.** Con C1 es común que B y D tengan los mismos modelos: entonces cuentan como una. El cuaderno lo avisa; escriba una alternativa propia (E) con una razón (por ejemplo, los dos modelos con menor ECS entre los cinco primeros).
7. **Compare C2 con C1** (y, si quiere, con un C3 razonable). Si el primer modelo se mantiene, la decisión es robusta; si los puestos 2 y 3 cambian, dígalo en la etapa 3.
8. **Ejecute al final el criterio que eligió.** La figura se guarda con el nombre del criterio (`IA3_03_g3_C2_<provincia>.png`) y el archivo de alternativas conserva la última ejecución de cada criterio. Esa repetición agrega una fila más al registro; si tiene **los mismos pesos** que la anterior, no hace falta explicarla (en el ejemplo de la sección 5.5 es la fila 4). Solo se explica una repetición con pesos distintos.

### 5.5 Ejemplo resuelto: Santa Elena

*Los números son de una ejecución real del cuaderno del 13 de diciembre de 2026, con un sitio y un uso inventados para el ejemplo. La forma es la que se califica: no copie la decisión.*

**Lo que salió del cuaderno.** En Santa Elena, ERA5 da 102,7 mm/mes de lluvia media en 1995–2014, con una temporada lluviosa de enero a abril (hasta 252,6 mm en febrero) y una época seca de junio a noviembre (de 32 a 63 mm/mes). CORe da 68,4 mm/mes: la observación misma difiere un tercio. En la lluvia, MRI-ESM2-0 es el más cercano en el Taylor (r 0,97, sesgo −22 %), NorESM2-MM se queda corto (−56 %) y la media del conjunto llueve 132 % de más. Tres modelos tienen el ciclo de la lluvia al revés: ACCESS-CM2 (r −0,61), UKESM1-0-LL (−0,31) y CNRM-CM6-1 (−0,16). En temperatura, EC-Earth3 y CESM2 son los más cercanos (RMSE 0,72 y 0,82 °C) y MRI-ESM2-0 es 1,5 °C más cálido que ERA5.

**Registro de decisiones** (uso prioritario en todas las filas: «Agua para riego y consumo en la época seca (junio a noviembre)»):

| Ejecución | Criterio | Pesos (Temperatura, Cantidad de lluvia, Meses de la lluvia, Contraste estacional, Ranking sección 7) | Descarte | Tres primeros |
|---|---|---|---|---|
| 1 | C1 (línea base) | 1, 1, 1, 1, 0 | Ninguno | MRI-ESM2-0, NorESM2-MM, EC-Earth3 |
| 2 | C2 (el elegido) | 1, 3, 3, 2, 0 | r < 0 (ACCESS-CM2, CNRM-CM6-1, UKESM1-0-LL) | MRI-ESM2-0, NorESM2-MM, CESM2 |
| 3 | C3 (comprobación) | 3, 3, 3, 2, 0 | r < 0 | MRI-ESM2-0, NorESM2-MM, EC-Earth3 |
| 4 | C2 (repetición final, mismos pesos) | 1, 3, 3, 2, 0 | r < 0 | MRI-ESM2-0, NorESM2-MM, CESM2 |

**Tabla de alternativas con C2** (Tabla 3.4 del capítulo; frente a ERA5, climatología 1995–2014):

| Alternativa | Modelos | Sesgo temperatura | Rango sesgos temperatura | Sesgo lluvia | RMSE lluvia | r ciclo lluvia | Rango sesgos lluvia | Rango ECS |
|---|---|---|---|---|---|---|---|---|
| A. El mejor | MRI-ESM2-0 | +1,52 °C | 0 | −22 % | 29,1 mm/mes | 0,97 | 0 | 0 |
| B. Los 3 mejores con C2 | MRI-ESM2-0, NorESM2-MM, CESM2 | +0,22 °C | 2,39 °C | −11 % | 31,0 mm/mes | 0,94 | 102 % | 2,7 °C |
| C. Los 12 | todos | +0,17 °C | 4,10 °C | +132 % | 143,0 mm/mes | 0,80 | 568 % | 3,1 °C |
| D. Los 3 primeros de la sección 7 | MRI-ESM2-0, EC-Earth3, CESM2 | +0,60 °C | 1,53 °C | +44 % | 65,4 mm/mes | 0,94 | 131 % | 2,1 °C |
| E. Propia | NorESM2-MM, CESM2 | −0,44 °C | 0,86 °C | −6 % | 38,6 mm/mes | 0,92 | 102 % | 2,7 °C |

**Así quedaría la sección 3.5** (alrededor de una página de texto):

> **3.5.1 El problema.** La junta de riego del sitio del capítulo 2 necesita saber con qué modelos proyectar, en la Unidad IV, el agua disponible en la época seca. En Santa Elena llueve 102,7 mm/mes en promedio (ERA5, 1995–2014), pero de junio a noviembre solo de 32 a 63 mm/mes: lo que importa es cuánta lluvia cae en el año y cuándo empieza la época seca. La restricción es doble: el modelo que mejor ubica la temporada lluviosa (MRI-ESM2-0, r 0,97) es 1,5 °C más cálido que ERA5, y los 12 modelos discrepan enormemente en la cantidad de lluvia (sus sesgos van de −56 % a +511 %).
>
> **3.5.2 Alternativas.** Comparé cinco (Tabla 3.4). A, solo MRI-ESM2-0, tiene la mejor forma del ciclo (r 0,97), pero esconde la incertidumbre (rangos 0) y es 1,5 °C más cálido que ERA5: su señal de cambio de la temperatura, y con ella la de la evapotranspiración, sería la menos creíble de las cinco. C, los 12, muestra toda la incertidumbre, pero su promedio llueve 132 % de más. D, los tres primeros del ranking general, llueve 44 % de más porque incluye a EC-Earth3 (+109 %). B tiene un sesgo de lluvia de −11 % y r 0,94. E, sin MRI-ESM2-0, tiene el menor sesgo de lluvia (−6 %), pero su ciclo es algo peor (r 0,92) y su RMSE mayor (38,6 frente a 31,0 mm/mes).
>
> **3.5.3 Criterios y decisión.** Antes de ejecutar C2 fijé estos pesos: Cantidad de lluvia 3, porque el riego depende del volumen de agua del año; Meses de la lluvia 3, porque la junta planifica las siembras según cuándo empieza la época seca; Contraste estacional 2, porque los meses secos deciden el caudal mínimo; Temperatura 1, porque en la época seca lo que limita el riego es el agua que llega con la lluvia; la evapotranspiración importa, pero es secundaria para esta decisión. Descarté los modelos con el ciclo de la lluvia al revés (r < 0), porque llueven en la época seca. Con esos criterios elegí la **alternativa B: MRI-ESM2-0, NorESM2-MM y CESM2**. La comprobé con la línea base (C1) y con C3, que da a la temperatura el mismo peso que a la lluvia: MRI-ESM2-0 y NorESM2-MM quedan primero y segundo en los tres; el tercer puesto cambia entre CESM2 (C2) y EC-Earth3 (C1 y C3). La decisión es robusta en dos de los tres modelos, y el tercero depende de cuánto pese la temperatura.
>
> **3.5.4 Consecuencias y limitaciones.** El sesgo de B en la lluvia (−11 %) es pequeño porque se compensan un modelo que se queda corto (NorESM2-MM, −56 %) y uno que se pasa (CESM2, +45 %): el rango de sus sesgos es de 102 %. En la temperatura pasa lo mismo: +0,22 °C de sesgo, pero 2,39 °C de rango entre MRI-ESM2-0 (+1,52) y NorESM2-MM (−0,87). Por eso no entregaré el promedio solo. Además, sus ECS van de 2,5 (NorESM2-MM) a 5,2 °C (CESM2, por encima del rango muy probable del IPCC): en el futuro discreparán todavía más. Si la junta tomara un solo modelo, vería uno solo de los futuros posibles: tres modelos que ni siquiera coinciden en la lluvia de hoy pueden proyectar cambios de distinto tamaño, y el reservorio que propone el capítulo 2 quedaría diseñado para uno solo de ellos. Limitaciones: ERA5 y CORe difieren un tercio en la lluvia media; en varios modelos la provincia cae en 1 o 2 celdas; 20 años de climatología no muestran cómo cambia la época seca en los años de El Niño.
>
> **3.5.5 Cómo se aplica.** La junta de riego usaría el rango de los tres modelos, no un solo valor, para revisar el volumen del reservorio y el calendario de riego, con una advertencia por escrito: los modelos elegidos ubican bien la época seca, pero discrepan en cuánta lluvia cae; el diseño debe funcionar con el cambio más desfavorable de los tres. La decisión se revisará en la sección 5 del definitivo con los resultados del downscaling.

**Por qué este ejemplo tendría «Logrado» en el criterio 4:** cada etapa tiene un número propio; las alternativas se comparan con la misma tabla y en las columnas del uso prioritario; los pesos tienen su razón ligada al uso; la decisión se comprueba con C1 y C3 y se dice qué parte no es robusta; las consecuencias dicen qué parte de la proyección es menos creíble y a quién afecta; la aplicación dice quién, en qué instrumento y cómo se comunica la incertidumbre.

### 5.6 Lo que baja la nota en la decisión

| Débil | Por qué | Mejor |
|---|---|---|
| «Usaré CESM2 porque es el mejor.» | No dice mejor en qué; no hay alternativas ni criterios | «Entre cuatro alternativas, elijo ___ porque, con los pesos que fijé (Cantidad de lluvia 3, …), ___» |
| «Usaré los 12 modelos para considerar la incertidumbre.» | Ignora que el promedio de los 12 hereda los errores comunes (en Manabí, +136 % en la lluvia) | «Los 12 muestran toda la incertidumbre (rango de ___ % en el sesgo de la lluvia), pero su promedio sobrestima ___ %; por eso ___» |
| «El promedio de B tiene sesgo casi 0: es muy preciso.» | Confunde una compensación con un acierto | «El sesgo de B (___ %) es pequeño porque ___ se pasa y ___ se queda corto: el rango, ___ %, muestra el desacuerdo» |
| Pesos cambiados hasta que gana el modelo preferido | Es justificar, no decidir; el registro guarda cada ejecución | Pesos con su razón escrita antes y una comprobación con C1 |
| «Si me equivoco habría problemas.» | Consecuencia genérica | «Los modelos elegidos ___ (rasgo, con número): su proyección para ___ es la menos creíble, y ___ (cultivo, humedal, comunidad) depende de ella» |
| «Hay que comunicar la incertidumbre.» | No dice cómo | «Entregaré a ___ el rango de los tres modelos (de ___ a ___) y no un solo número, con la advertencia de que ___» |

## 6. Qué entregar en el capítulo 3 (sección 3)

| Sección del capítulo | Qué va | Salidas del cuaderno | Pregunta del cuaderno |
|---|---|---|---|
| **3.1** Métricas | Las cuatro métricas con su **fórmula, su unidad y su lectura**, el cálculo a mano como ejemplo y una tabla resumida por modelo | Secciones 4 y 5 · `IA3_03_metricas_temperatura_<provincia>.csv`, `IA3_03_metricas_precipitacion_<provincia>.csv` | 1 y 2 |
| **3.2** Diagrama de Taylor | Los dos diagramas numerados, con su lectura (qué modelos están más cerca y si eso coincide con la tabla) | `g1`, `g2` | 3 |
| **3.3** Ranking | El ranking con su criterio explícito (variable, referencia, métricas), qué lo decide y un modelo bueno en una variable y malo en la otra | Sección 7 · `IA3_03_ranking_<provincia>.csv` | 4 y 5 |
| **3.4** Incertidumbre | Por qué los modelos no coinciden **hoy** (resolución, parametrizaciones) y en el **futuro** (retroalimentaciones, E4 y E5 del paso 1); el error común frente al desacuerdo, con un número de cada uno | Sección 8 · `IA3_03_incertidumbre_<provincia>.csv` | 6 y 7 |
| **3.5** Decisión preliminar (habilidad blanda) | Las cinco etapas de la sección 5 de esta guía, con un subtítulo por etapa, en hasta 1,5 páginas de texto (sin contar la tabla y la figura) | Sección 9 · `g3` del criterio elegido · `IA3_03_alternativas_<provincia>.csv` · `IA3_03_registro_decisiones_<provincia>.csv` | 8 |
| **Anexo B** | Las tablas completas de métricas y el ranking; el registro de decisiones completo (todas las filas); el enlace al cuaderno; la lista de archivos; la declaración de uso de IA | Todos los CSV | — |

| Débil | Buena |
|---|---|
| «El mejor modelo es CESM2.» | «Con la precipitación mensual frente a ERA5 (1995–2014) y la suma de puestos de cuatro métricas, CESM2 queda primero: sesgo +40 mm/mes (+31 %), RMSE 76 mm/mes, r = 0,87. Con CORe como referencia queda segundo, detrás de MRI-ESM2-0.» *(Manabí)* |
| «Hay mucha incertidumbre.» | «Los sesgos de lluvia van de −54 a +578 mm/mes: los modelos ni siquiera coinciden en el signo del error. El sesgo de la media del conjunto, +175 mm/mes, dice que además casi todos se equivocan hacia el mismo lado.» *(Manabí)* |

## 7. Si no hay internet o no hay energía

Este cuaderno no descarga modelos: lee lo que `IA3_02` dejó en su Drive. Solo necesita internet para abrir Colab y el código del curso. Si se corta después de la sección 3, siga cuando vuelva, ejecutando de nuevo desde la sección 1 (son segundos). La sección 9 se puede repetir cuantas veces quiera en la misma sesión. Si no hay servicio el día de la clase, ejecútelo cuando vuelva; el plazo del borrador sigue la regla de contingencia de la [guía formativa](guia_formativa.md).

## Anexo A. Preguntas para el capítulo 3 (las mismas del cuaderno)

Respóndalas **dentro del texto** de cada sección, no como cuestionario.

1. **(3.1)** Con el modelo del ejemplo: ¿qué dicen su sesgo, su RMSE, su r y su cociente de desviaciones? ¿Por qué el RMSE es mayor que el sesgo?
2. **(3.1)** Nombre un modelo con r alta y sesgo grande. ¿Qué significa cada número? ¿Por qué no basta la correlación para decir que un modelo es bueno?
3. **(3.2)** En el diagrama de Taylor de la precipitación, ¿qué tres modelos están más cerca de la observación? ¿Alguno de ellos tiene un sesgo grande en la tabla?
4. **(3.3)** ¿Qué modelos quedan primeros con la variable que eligió? ¿Cambian si ordena por la otra variable o con CORe como referencia? ¿Qué variable importa más para un estudio ambiental en su provincia y por qué?
5. **(3.3)** Nombre un modelo bueno en una variable y malo en la otra, con sus puestos.
6. **(3.4)** ¿La media del conjunto es mejor que la mayoría de los modelos? ¿Qué es mayor en su provincia: el sesgo común o el desacuerdo entre modelos?
7. **(3.4)** ¿Por qué no coinciden los modelos en el clima actual de su provincia, y por qué no coinciden en el calentamiento futuro? Relacione lo segundo con E4 y E5 del paso 1.
8. **(3.5, habilidad blanda)** ¿Qué modelos usará en la Unidad IV para proyectar el clima de su provincia? Responda en las cinco etapas de la sección 5 de esta guía: el problema con sus datos, al menos tres alternativas con los números de la tabla de alternativas, sus pesos con una razón para cada uno y la comprobación frente a C1, las consecuencias si se equivoca (y dos limitaciones de su comparación) y cómo se aplicaría el resultado.

## Anexo B. Los archivos que deja el cuaderno y qué tiene cada uno

Todos en `Mi unidad/CC_Ambiental/practica-3/<provincia>/`. Los CSV usan «;» como separador y coma decimal: se abren directamente en Excel.

| Archivo | Qué tiene | Va a |
|---|---|---|
| `IA3_03_metricas_temperatura_<provincia>.csv` | Sesgo, RMSE, r, cociente de desviaciones y RMSE centrado de los 12 modelos y de la media del conjunto, en °C | 3.1 y anexo B |
| `IA3_03_metricas_precipitacion_<provincia>.csv` | Lo mismo para la lluvia (mm/mes), con el sesgo en % | 3.1 y anexo B |
| `IA3_03_g1_<provincia>.png`, `IA3_03_g2_<provincia>.png` | Diagramas de Taylor de temperatura y de precipitación | 3.2 |
| `IA3_03_ranking_<provincia>.csv` | Puesto de cada modelo en temperatura, en precipitación y en precipitación con CORe | 3.3 y anexo B |
| `IA3_03_incertidumbre_<provincia>.csv` | Error común y desacuerdo en temperatura y precipitación | 3.4 |
| `IA3_03_registro_decisiones_<provincia>.csv` | **Una fila por cada ejecución de la sección 9**: criterio, fecha y hora de Ecuador, uso prioritario, pesos, descartes y tres primeros. Nunca se borra una fila | 3.5 y anexo B (completo) |
| `IA3_03_alternativas_<provincia>.csv` | La tabla de alternativas de la última ejecución de cada criterio (C1, C2…) | 3.5 (Tabla 3.4) |
| `IA3_03_g3_<criterio>_<provincia>.png` | Puntaje de cada modelo con ese criterio (verde, los tres primeros) | 3.5 (la del criterio elegido) |
| `IA3_03_metadatos.json` | Estudiante, provincia, periodo, referencia, ranking y la última decisión | Anexo B |

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
