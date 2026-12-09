# Guía del estudiante — IA3_03 · Evaluación de los modelos: métricas, diagrama de Taylor y ranking

**Cambio Climático · Ingeniería Ambiental · ESPAM MFL** · Guía CC-IAM-P3-03-G · Versión 1.0 · diciembre de 2026

| | |
|---|---|
| Cuaderno | [`IA3_03_evaluacion_modelos`](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_03_evaluacion_modelos.ipynb) (versión 1.0) |
| Pregunta que responde | ¿Qué modelos representan mejor el clima de mi provincia, cuánto se equivocan y por qué no coinciden? |
| Cuándo | Miércoles 23 de diciembre de 2026, 11:00–13:00 (2 horas con el docente) y 1 hora sin docente |
| Tiempo | Con el docente (2 h): secciones 1 a 3 (10 min), sección 4 con el cálculo a mano (30 min), secciones 5 y 6 (35 min), sección 7 (25 min), sección 8 y guardar (20 min). Sin docente (1 h): las preguntas, con números, en el borrador de la sección 3 |
| Necesita | Haber ejecutado **`IA3_02`** con la misma provincia; una calculadora para comprobar una métrica a mano |
| Deja en su Drive | `Mi unidad/CC_Ambiental/practica-3/<provincia>/`: tablas de métricas (temperatura y precipitación), ranking, tabla de incertidumbre, metadatos y 2 diagramas de Taylor |
| Va al capítulo 3 | Sección 3, «Evaluación de los modelos» (3.1 métricas, 3.2 diagrama de Taylor, 3.3 ranking, 3.4 incertidumbre) y la tabla completa de métricas del anexo B |
| Nivel | Básico: no hay que programar, solo completar formularios, ejecutar y leer resultados |

## 1. Antes de empezar

- [ ] `IA3_02` ya se ejecutó con su provincia: en `Mi unidad/CC_datos/<provincia>/` deben estar los archivos `cmip6_mensual_<provincia>.csv` y `cmip6_modelos.csv`.
- [ ] Leyó el **glosario y las fórmulas** de la [plantilla del capítulo 3](capitulo-3_plantilla.md#glosario-y-fórmulas): sesgo, RMSE, correlación, cociente de desviaciones, diagrama de Taylor, ranking y dispersión entre modelos.
- [ ] Tiene el borrador de la sección 2 (de `IA3_02`): la sección 3 parte de lo que vio ahí.

**Decimales:** Python escribe con punto y esta guía con coma. Es el mismo número.

## 2. La idea central: ninguna métrica sola dice si un modelo es bueno

Las cuatro métricas se calculan sobre la **climatología 1995–2014** (12 valores del modelo frente a 12 de ERA5), nunca año por año.

| Métrica | Responde | Ideal | Trampa |
|---|---|---|---|
| **Sesgo** | ¿Se pasa o se queda corto, en promedio? | 0 | Puede ser 0 si se equivoca +100 en unos meses y −100 en otros |
| **RMSE** | ¿Cuánto se equivoca en un mes típico? | 0 | Mezcla el sesgo con los errores de forma: no dice cuál de los dos domina |
| **r** | ¿Sube y baja en los mismos meses? | 1 | Puede ser 0,9 con el triple de lluvia: **no mide el tamaño del error** |
| **Desv. M / desv. O** | ¿Su ciclo anual es tan marcado como el real? | 1 | Un ciclo plano (< 1) puede tener poco RMSE si la observación también varía poco |

**Ejemplo real (Manabí):** EC-Earth3 tiene r = 0,82 en la lluvia (la forma del ciclo anual es buena), pero su sesgo es +266 mm/mes (+207 %): llueve tres veces lo que da ERA5.

## 3. Paso a paso

| Sección del cuaderno | Qué hace usted | Qué debe ver | Si algo sale mal |
|---|---|---|---|
| **1. Datos** | Escribe su nombre y elige la provincia | Una línea con su nombre y la provincia | — |
| **2. Entorno** | Ejecuta | Dos rutas que terminan en su provincia | — |
| **3. Cargar** | Ejecuta | `12 modelos · referencias: ERA5, CORe · periodo 1995–2014` | «Ejecute primero IA3_02»: hágalo con la misma provincia |
| **4. Métricas paso a paso** | Elige un modelo, ejecuta y **comprueba con la calculadora** el sesgo de dos meses y el RMSE | Tabla de 12 meses, 4 líneas de cálculo y la comprobación RMSE² = sesgo² + RMSE centrado² | Si su cálculo no coincide, revise que usó la columna `(M − O)²` y la raíz al final |
| **5. Métricas de los 12** | Ejecuta | Dos tablas de 13 filas | — |
| **6. Diagrama de Taylor** | Ejecuta y lee con las reglas de la sección 4.3 de esta guía | Dos diagramas con 12 marcas y dos líneas con los 3 más cercanos | Si hay modelos con r < 0, el diagrama es un semicírculo y esos modelos quedan a la izquierda, marcados «(r < 0)» |
| **7. Ranking** | Elige la variable (`precipitación`, `temperatura` o `ambas`) y ejecuta | Tabla del ranking y tabla de comparación de puestos | — |
| **8. Incertidumbre** | Ejecuta | Tabla de dos filas | — |
| **Guardar** | Ejecuta | Lista de archivos `IA3_03_*` | — |
| **Preguntas** | Las responde en el borrador de la sección 3 | — | — |

## 4. Cómo leer cada salida

### 4.1 El cálculo paso a paso (sección 4)

**Qué muestra:** para un modelo, los 12 meses de la observación (O) y del modelo (M), su diferencia y la diferencia al cuadrado.
**Cómo se lee (Manabí, MRI-ESM2-0):** «El sesgo es el promedio de la columna M − O: +64,5 mm/mes (+50 %). El RMSE es la raíz del promedio de (M − O)²: 81,6 mm/mes. Es mayor que el sesgo porque, además de llover de más en promedio, el modelo se equivoca más en unos meses que en otros: RMSE² = sesgo² + RMSE centrado², es decir, 81,6² = 64,5² + 50,1². r = 0,87: la estación lluviosa está en los meses correctos».
**Desviación:** es la desviación estándar poblacional (se divide entre 12, como DESVEST.P en Excel).
**Para qué sirve:** en el capítulo debe escribir la **fórmula** de cada métrica y su lectura (criterio 3 de la rúbrica). Este cálculo es su ejemplo.

### 4.2 Tablas de métricas (sección 5)

**Qué muestran:** las cuatro métricas para cada modelo y para la media del conjunto, en temperatura (°C) y precipitación (mm/mes y %).
**Cómo se leen:** busque (a) el modelo con menor RMSE, (b) un modelo con r alta y sesgo grande, (c) si la media del conjunto tiene un RMSE menor que la mayoría.
**Va a:** la tabla 3.1 (resumida) y el anexo B (completa).

### 4.3 Diagramas de Taylor (sección 6)

**Qué muestran:** en una figura, la correlación (ángulo), el cociente de desviaciones (distancia al centro) y el error de forma (distancia a la estrella «Obs»).
**Cómo se leen, en cuatro reglas:** (1) cuanto más cerca de la estrella, mejor reproduce la forma y la amplitud del ciclo anual (los arcos punteados, numerados de 0,25 a 1, son el RMSE centrado dividido por la desviación de la observación); (2) dentro del arco discontinuo (radio 1), el ciclo anual del modelo es más plano que el real; (3) a la izquierda del eje vertical están los modelos con **r negativa**: su ciclo anual va al revés del observado. En temperatura, si el ciclo anual observado varía menos de 1 a 2 °C, r es poco confiable y puede cambiar de signo por décimas de grado; (4) **el diagrama no muestra el sesgo**: léalo junto con la tabla.
**Error frecuente:** decir que el modelo más cercano a la estrella «es el mejor». Es el mejor **en la forma**; puede tener un sesgo grande.

### 4.4 Ranking (sección 7)

**Qué muestra:** el puesto de cada modelo en cada métrica (1 = mejor) y la suma de puestos; la menor suma va primero y, a igual suma, el de menor RMSE. La segunda tabla compara el puesto en temperatura, en precipitación y con CORe como referencia.
**Cómo se lee (Manabí, precipitación frente a ERA5):** «CESM2, MRI-ESM2-0 y NorESM2-MM quedan primeros. CanESM5 queda último: es el peor en sesgo, RMSE y cociente de desviaciones, aunque su r (0,44) no es la peor».
**Lo que debe decir siempre:** con qué variable, qué referencia y qué métricas se hizo el ranking, y si el orden cambia al cambiar alguna. Justifique qué variable importa más para un estudio ambiental en su provincia (por ejemplo, la lluvia para el agua de un embalse; la temperatura para la evapotranspiración de un cultivo).

### 4.5 Tabla de incertidumbre (sección 8)

**Qué muestra:** el sesgo de la media del conjunto (error común), el rango de los sesgos de los modelos (desacuerdo) y cuántos modelos tienen un RMSE menor que la media del conjunto.
**Cómo se lee:** si el rango de sesgos va de un número negativo a uno positivo, unos modelos sobrestiman y otros subestiman: el desacuerdo es grande y conviene usar **varios** modelos, no uno solo.

## 5. Qué entregar en el capítulo 3 (sección 3)

1. **3.1** Las cuatro métricas con su **fórmula, su unidad y su lectura** (puede usar el cálculo a mano de la sección 4 como ejemplo) y una tabla resumida por modelo.
2. **3.2** Los dos diagramas de Taylor numerados, con su lectura (qué modelos están más cerca y si eso coincide con la tabla).
3. **3.3** El ranking con su criterio explícito (variable, referencia, métricas), qué lo decide y un modelo bueno en una variable y malo en la otra.
4. **3.4** La incertidumbre: por qué los modelos no coinciden **hoy** (resolución, parametrizaciones) y en el **futuro** (retroalimentaciones, E4 y E5 del paso 1); el error común frente al desacuerdo, con un número de cada uno; y dos limitaciones de su comparación.
5. En el anexo B: las tablas completas de métricas y el enlace al cuaderno.

| Débil | Buena |
|---|---|
| «El mejor modelo es CESM2.» | «Con la precipitación mensual frente a ERA5 (1995–2014) y la suma de puestos de cuatro métricas, CESM2 queda primero: sesgo +40 mm/mes (+31 %), RMSE 76 mm/mes, r = 0,87. Con CORe como referencia, ___ (complete con su tabla).» *(Manabí)* |
| «Hay mucha incertidumbre.» | «Los sesgos de lluvia van de −54 a +578 mm/mes: los modelos ni siquiera coinciden en el signo del error. El sesgo de la media del conjunto, +___ mm/mes, es menor que ese rango.» *(Manabí; complete con su tabla)* |

## 6. Si no hay internet o no hay energía

Este cuaderno no descarga modelos: lee lo que `IA3_02` dejó en su Drive. Solo necesita internet para abrir Colab y el código del curso. Si no hay servicio el día de la clase, ejecútelo cuando vuelva; el plazo del borrador sigue la regla de contingencia de la [guía formativa](guia_formativa.md).

## Anexo A. Preguntas para el capítulo 3 (las mismas del cuaderno)

1. **(3.1)** Con el modelo del ejemplo: ¿qué dicen su sesgo, su RMSE, su r y su cociente de desviaciones? ¿Por qué el RMSE es mayor que el sesgo?
2. **(3.1)** Nombre un modelo con r alta y sesgo grande. ¿Qué significa cada número? ¿Por qué no basta la correlación para decir que un modelo es bueno?
3. **(3.2)** En el diagrama de Taylor de la precipitación, ¿qué tres modelos están más cerca de la observación? ¿Alguno de ellos tiene un sesgo grande en la tabla?
4. **(3.3)** ¿Qué modelos quedan primeros con la variable que eligió? ¿Cambian si ordena por la otra variable o con CORe como referencia? ¿Qué variable importa más para un estudio ambiental en su provincia y por qué?
5. **(3.3)** Nombre un modelo bueno en una variable y malo en la otra, con sus puestos.
6. **(3.4)** ¿La media del conjunto es mejor que la mayoría de los modelos? ¿Qué es mayor en su provincia: el sesgo común o el desacuerdo entre modelos?
7. **(3.4)** ¿Por qué no coinciden los modelos en el clima actual de su provincia, y por qué no coinciden en el calentamiento futuro? Relacione lo segundo con E4 y E5 del paso 1.

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
