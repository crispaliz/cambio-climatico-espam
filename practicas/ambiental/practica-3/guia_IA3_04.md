# Guía del estudiante — IA3_04 · Downscaling y corrección de sesgo: cuatro versiones del clima de su provincia

**Cambio Climático · Ingeniería Ambiental · ESPAM MFL** · Guía CC-IAM-P3-04-G · Versión 1.0 · diciembre de 2026

| | |
|---|---|
| Cuaderno | [`IA3_04_downscaling_sesgo`](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_04_downscaling_sesgo.ipynb) (versión 1.0) |
| Salidas ya corridas | Una por provincia, en [`IA3_04_salidas`](IA3_04_salidas/README.md): se leen en el navegador, sin ejecutar nada |
| Paso de la práctica | **Paso 4**: downscaling y corrección de sesgo en las medias y el ciclo anual |
| Pregunta que responde | ¿Cuánto se acerca cada versión del clima a la observación, en qué meses mejora o empeora y qué gana y qué arriesga cada método? |
| Cuándo | Miércoles 30 de diciembre de 2026, 11:00–13:00 (2 horas con el docente) y 2 horas sin docente |
| Necesita | La misma provincia de siempre; los modelos que eligió en la sección 3.5 (`IA3_03`); una calculadora |
| Deja en su Drive | En `Mi unidad/CC_Ambiental/practica-3/<provincia>/`: hasta 7 tablas CSV, los metadatos y 5 o 6 figuras. Lista en el anexo B de esta guía |
| Va al capítulo 3 | **Sección 4** (4.1, 4.2 y 4.3) y la base de la **5.1** (decisión final) y la **5.2** (limitaciones). Es el criterio 3 de la [guía sumativa](guia_sumativa.md#6-rúbrica-800-puntos) |
| Nivel | No se programa. Se cambian su nombre y su provincia, se ejecuta todo y se dedica el tiempo a **interpretar** |

**Cómo usar esta guía.** La sección 2 explica cinco ideas con un ejemplo cotidiano cada una. La sección 3 dice qué debe ver en cada celda. La sección 4 enseña a leer cada salida, con frases para completar. La sección 5 dice cómo escribir 4.1, 4.2, 4.3 y 5.1. Los ejemplos son de **Manabí** (ejecución del 26 de diciembre de 2026, con los modelos CESM2, MPI-ESM1-2-HR y MRI-ESM2-0). **Sus números serán otros**: use los ejemplos para ver la forma, no para copiar.

## 1. Antes de empezar

- [ ] Sabe qué modelos eligió en la sección 3.5 de su borrador. Tenga sus nombres a mano.
- [ ] Sabe qué uso o amenaza ambiental priorizó en el capítulo 2 y **qué meses** importan para él (siembra, estiaje, lluvias fuertes).
- [ ] Recuerda qué son el sesgo, el RMSE y la r ([glosario de la plantilla](capitulo-3_plantilla.md#glosario-y-fórmulas)).
- [ ] Si no tiene internet estable, abra o descargue antes la [salida ya corrida de su provincia](IA3_04_salidas/README.md).

**No hace falta** haber guardado archivos de `IA3_02`: si el cuaderno no los encuentra en su Drive, baja los datos del curso. **Decimales:** Python escribe con punto (95.3) y esta guía con coma (95,3). En el capítulo, use coma.

## 2. Cinco ideas antes de ejecutar

1. **Downscaling es acercar la lupa.** Un modelo global describe la provincia con celdas de unos 100 a 500 km. *Es como mirar Manabí en una foto de pocos píxeles: la playa de Manta y las colinas de Pichincha caen en el mismo cuadro.* Hay dos maneras de acercarla:
   - **Dinámica (CORDEX):** un modelo regional vuelve a calcular la física de la atmósfera con celdas de unos 50 km. Recibe en sus bordes lo que dice el modelo global.
   - **Estadística (corrección con la observación, NEX-GDDP):** se mide cuánto se equivoca el modelo frente a la observación y se corrige con una cuenta.
2. **Corregir el sesgo es ajustar una balanza.** *Si la balanza de la tienda siempre marca 2 libras de más, se le restan 2 libras.* En la temperatura se **suma** una diferencia (Δ). En la lluvia se **multiplica** por un factor (f), porque restar podría dar lluvia negativa. Se hace mes por mes.
3. **Se ajusta con unos años y se comprueba con otros.** La corrección se calcula con **1981–1994** y se prueba en **1995–2014**. *Es estudiar con un cuestionario y rendir con otro.* Si se probara con los mismos años, el error saldría 0 y no demostraría nada.
4. **La corrección copia a su referencia, con sus errores.** *Si copia la tarea del compañero, copia también lo que él hizo mal.* Por eso hay que decir siempre **con qué** se corrigió. ERA5 no es una medición: es un modelo que incorpora observaciones. En la Sierra da entre 1,4 y 6 veces la lluvia de las estaciones, y en la Costa también se pasa: 3,1 veces en Los Ríos, 2,8 en El Oro, 2,5 en Guayas y 2,4 en Santa Elena. En Manabí y en la Amazonía se parecen más.
5. **CORDEX vive en otro periodo.** Sus corridas están forzadas por modelos de **CMIP5** (la generación anterior) y su parte histórica termina en **2005**. Se compara con la observación de **1986–2005**, en una tabla aparte. El curso usa 11 corridas: 10 con el modelo regional RCA4 (Suecia) y 1 con REMO2009 (Alemania).

**Siglas que verá:** **SAM-44**, el dominio de Sudamérica de CORDEX con celdas de 0,44° (unos 50 km). **GMFD**, la observación con que la NASA ajustó NEX-GDDP: combina reanálisis y estaciones, y la hizo la Universidad de Princeton. **Cuantiles**: ajustar por cuantiles es corregir por separado los días secos, los normales y los muy lluviosos, no solo el promedio. **METAR**, los reportes del tiempo de los aeropuertos.

**«Juez»**: en esta guía, la observación contra la que se mide cada versión.

## 3. Paso a paso, celda por celda

**Plan de la clase del miércoles 30 (2 h con el docente)**

| Minutos | Qué se hace | Secciones del cuaderno |
|---|---|---|
| 0–15 | Escribir nombre y provincia, **Ejecutar todas**, comprobar que salieron sus modelos | 1 a 4.1 |
| 15–35 | La cuenta de un mes con la calculadora | 5 |
| 35–55 | Antes y después; lo que la corrección no arregla | 6 y 6.1 |
| 55–85 | Las tablas A y B y las figuras: completar la hoja de trabajo (sección 5.1 de esta guía) | 7 |
| 85–105 | ¿Y si el juez se equivoca? La lluvia con tres referencias | 7.1 |
| 105–120 | Meses que importan, estación y cierre | 8, 9 y 10 |

**Sin docente (2 h):** escribir 4.1 a 4.3 y el primer párrafo de 5.1 con la sección 5 de esta guía.

**Cómo se ejecuta:** en Colab, **Archivo › Guardar una copia en Drive**; llene la sección 1; **Entorno de ejecución › Ejecutar todas**; acepte la conexión con Drive. Uno o dos minutos después está todo. Lo demás es leer.

| Sección del cuaderno | Qué hace usted | Qué debe ver | Si algo sale mal |
|---|---|---|---|
| **1. Datos del estudiante** · *Escriba aquí* | Escribe su nombre y elige su provincia | `Estudiante: Ana Pérez · provincia de Manabí` | Si cambia algo después, **Ejecutar todas** de nuevo |
| **2. Preparar el entorno** | Acepta la conexión con Drive | Dos rutas que terminan en su provincia | Si no pide la conexión: **Entorno de ejecución › Reiniciar sesión** y ejecute todo |
| **3. Las versiones** | Lee la tabla: qué hace cada método y con qué se ajustó | Es texto; no se ejecuta | — |
| **4. Traer los datos** | Nada | Tabla de tres filas (CMIP6, NEX-GDDP y CORDEX), cuántas estaciones del INAMHI tiene su provincia y si la estación sirve para temperatura y para lluvia | «No tiene años suficientes…» en temperatura es normal: ver la sección 6 |
| **4.1 Los modelos que eligió** | Comprueba que son los de su sección 3.5 | Sus modelos y de dónde salieron | El cuaderno toma los del **último** criterio que ejecutó en `IA3_03`. Si no son los suyos, escríbalos en `MODELOS_ELEGIDOS` separados por comas y ejecute todo. «No reconozco estos modelos»: copie los nombres de la lista del mensaje |
| **5. Un mes con la calculadora** · *Escriba aquí* | Elige modelo y mes y repite las dos cuentas | Cuatro líneas de temperatura y cuatro de lluvia | Una o dos unidades en el último decimal son de redondeo |
| **6. Antes y después** | Lee la tabla y la figura `g1` | 12 filas; las líneas de `g1` se juntan cerca de ERA5 | Los avisos ⚠ de factores altos son resultados, no errores |
| **6.1 Lo que no arregla** | Lee la figura `g2` | Tabla de 4 filas; dos correcciones del mismo modelo | — |
| **7. Las cuatro versiones** | Lee las tablas A y B y las figuras `g3` y `g4` | Tabla A (6 filas, 1995–2014), tabla B (5 filas, 1986–2005) y una frase que compara los dos modelos regionales de CORDEX | — |
| **7.1 Tres jueces para la lluvia** | Compara ERA5, CORe y estaciones, y lee `g5` | Una tabla con sesgo y RMSE según cada juez y otra con el detalle de las estaciones | En Galápagos hay solo dos jueces: no tiene estaciones del INAMHI con serie completa |
| **8. Mes a mes** | Busca sus meses importantes | Frases por versión y dos tablas de 12 meses (temperatura y lluvia) | — |
| **9. La estación** | Lee `g6` (lluvia) | Tabla de seis filas | «Ninguna variable de la estación tiene años suficientes»: en Galápagos es lo esperado |
| **10. Resumen y guardar** | Copia los números a su hoja de trabajo | Cuatro o cinco frases y la lista de archivos | — |

**Comparta el cuaderno** («cualquier persona con el enlace») y pegue el enlace en el anexo B del capítulo.

## 4. Cómo leer cada salida

Para cada salida: qué muestra, cómo se lee, el ejemplo de Manabí y el error frecuente.

### 4.1 La cuenta de un mes (sección 5) → 4.1 del capítulo

**Qué muestra:** los dos ajustes de un modelo en un mes.
**Ejemplo (Manabí, MRI-ESM2-0, febrero):** en 1981–1994 ERA5 da 300,2 mm y el modelo 220,5 mm: f = 300,2 ÷ 220,5 = 1,361. En 1995–2014 el modelo da 256,7 mm: 256,7 × 1,361 = 349,4 mm. ERA5 da 323,3 mm: el error pasa de −66,6 a +26,1 mm. En la temperatura, Δ = +0,50 °C y el error pasa de −0,44 a +0,07 °C.
**Cómo se lee:** el error baja, pero no llega a 0. Lo que queda mezcla tres cosas: el cambio del clima entre los dos periodos, los años particulares (El Niño de 1982–83 está en la calibración y el de 1997–98, en la comprobación) y el azar propio del modelo, que no copia los años reales.
**Error frecuente:** decir que la corrección «falló» porque no dio exactamente ERA5.

### 4.2 Antes y después, figura `g1` (sección 6) → 4.2

**Qué muestra:** cada línea es un modelo; a la izquierda, sin ajustar; a la derecha, corregido con ERA5.
**Ejemplo (Manabí):** «Sin ajustar, la lluvia anual de los 12 modelos va de 899 a 8477 mm; corregida, de 1416 a 1646 mm (ERA5: 1546 mm).»
**Cómo se lee:** la corrección acerca a todos los modelos, buenos y malos. **No los hace buenos**: la calidad se juzga antes de corregir, con su ranking del paso 3.
**Si aparece «⚠ factores mayores que 5»:** el modelo casi no llueve ese mes y el factor estira unas pocas gotas. En Galápagos, por ejemplo, CESM2 en julio se multiplica por 21. El promedio mejora, pero ese mes no es creíble: cítelo como riesgo en 4.3.
**Si aparece «la corrección EMPEORA el RMSE»:** el modelo ya estaba cerca, o su error de 1981–1994 fue distinto del de 1995–2014. Es un buen ejemplo para 4.3.
**Error frecuente:** «después de corregir, los 12 modelos son confiables».

### 4.3 Lo que la corrección no arregla, figura `g2` (sección 6.1) → 4.3

**Qué muestra:** el modelo con la peor r de la lluvia, corregido con un solo factor para todo el año y con un factor por mes.
**Ejemplo (Manabí, ACCESS-CM2):** «Sin ajustar, su mes más lluvioso es agosto (r = −0,74), cuando en Manabí es febrero. Con un solo factor, el total anual baja de 3686 a 1510 mm, casi igual a ERA5 (1546 mm), pero el máximo sigue en agosto y la r no cambia. Con un factor por mes la r sube a 0,99, porque se le impuso el calendario de ERA5.»
**Su provincia puede ser distinta.** Debajo de la figura, dos frases le dicen si el factor único acerca o aleja el total y si el mes más lluvioso coincide. En Galápagos, por ejemplo, lo aleja (el error pasa de 137 a 152 mm) y el mes más lluvioso sí coincide (abril): allí el problema está en los demás meses.
**Cómo se lee:** *es pintar una pared con humedad: se ve bien, pero la humedad sigue.* El modelo por dentro reparte la lluvia igual que antes, así que su cambio futuro es menos confiable. Es la idea que pide el criterio 3 (c).
**Error frecuente:** presentar la r = 0,99 como mérito del modelo.

### 4.4 Tablas A y B, figuras `g3` y `g4` (sección 7) → 4.2

**Qué muestran:** el sesgo, el RMSE y la r de cada versión. La **tabla A** usa 1995–2014; la **tabla B**, 1986–2005 (CORDEX).

**Ejemplo (Manabí, tabla A, modelos elegidos; ERA5: 24,2 °C y 129 mm/mes):**

| Versión | Sesgo T (°C) | RMSE T (°C) | Sesgo T según CORe (°C) | Sesgo lluvia (mm/mes) | Sesgo lluvia (%) | RMSE lluvia (mm/mes) | r lluvia |
|---|---|---|---|---|---|---|---|
| CMIP6 sin ajustar | +0,03 | 0,49 | +0,94 | +77 | +60 | 95 | 0,85 |
| CMIP6 corregido con ERA5 | +0,26 | 0,29 | +1,17 | 0 | 0 | 10 | 1,00 |
| NEX-GDDP | +1,21 | 1,21 | +2,12 | −13 | −10 | 27 | 0,97 |

**Ejemplo (Manabí, tabla B, 1986–2005; ERA5: 24,0 °C y 130 mm/mes):**

| Versión | Corridas | Sesgo T (°C) | RMSE T (°C) | Sesgo lluvia (mm/mes) | Sesgo lluvia (%) | RMSE lluvia (mm/mes) | r lluvia |
|---|---|---|---|---|---|---|---|
| CORDEX, todas | 11 | −0,20 | 0,70 | +469 | +362 | 482 | 0,12 |
| CORDEX, solo RCA4 | 10 | −0,34 | 0,76 | +516 | +398 | 530 | 0,00 |
| CORDEX, solo REMO2009 | 1 | +1,13 | 1,31 | −8 | −6 | 75 | 0,76 |
| CMIP6 sin ajustar, elegidos | 3 | +0,11 | 0,55 | +73 | +56 | 92 | 0,84 |

**Cómo se lee la tabla B (Manabí):** «CORDEX no mejora la lluvia de los modelos globales en Manabí: sus 11 corridas dan 4,6 veces la de ERA5. El problema es del modelo regional RCA4: con el mismo modelo global (MPI-ESM-LR), RCA4 da 522 mm/mes y REMO2009, 122 (ERA5: 130). Más detalle no garantiza más acierto.» *Es como una cámara de más píxeles mal enfocada.* Si en su provincia pasa lo contrario, dígalo con sus números. Una sola corrida de REMO2009 alcanza para mostrar que el modelo regional importa, no para decir que REMO2009 es mejor en general.

**Cómo se leen, en cinco reglas:**
1. **Sesgo y RMSE juntos.** Sin ajustar, el sesgo de la temperatura es casi 0 (+0,03 °C) y el RMSE es 0,49 °C: hay meses cálidos de más y meses fríos de más que se cancelan. Corregido, el sesgo sube a +0,26 °C, pero el RMSE baja a 0,29 °C: el error típico de un mes es menor.
2. **Nunca compare un número de la tabla A con uno de la B.** Son años distintos.
3. **El «corregido con ERA5» juega de local.** Se ajustó con ERA5 y se mide con ERA5. Que gane no es sorpresa. NEX-GDDP tampoco rinde una prueba independiente: su ajuste ya usó los años 1995–2014, aunque con otra observación (GMFD).
4. **NEX-GDDP es más cálido que ERA5 en las 23 provincias del continente** (de +0,6 a +3,3 °C con los modelos de las salidas del curso). Casi todos sus modelos se desvían hacia el mismo lado, lo que sugiere que buena parte de la diferencia viene de la observación con que se ajustó (GMFD) y no de los modelos. No escriba «NEX-GDDP se equivoca en 1,2 °C»; escriba «NEX-GDDP es 1,2 °C más cálido que ERA5; se ajustó con otra observación, y eso puede explicar buena parte de la diferencia».
5. **La temperatura también tiene un juez dudoso.** El cuaderno imprime la media de ERA5 y la de CORe. En Manabí difieren 0,9 °C (24,2 y 23,3 °C); en Chimborazo, 5,1 °C (9,7 y 14,8 °C). Si el sesgo que comenta es menor que esa diferencia, no puede decir cuál versión es mejor en temperatura: dígalo así y anótelo como limitación en 5.2.

**Frase modelo:** «En 1995–2014, los modelos elegidos sin ajustar difieren de ERA5 en ___ °C y ___ mm/mes (___ %). Corregidos, en ___ °C y ___ mm/mes (___ %). NEX-GDDP, en ___ °C y ___ mm/mes (___ %).»
**Error frecuente:** decir «la mejor es la corregida» sin agregar «frente a ERA5, que es con lo que se corrigió».

### 4.5 La lluvia con tres jueces, figura `g5` (sección 7.1) → 4.2 y 5.2

**Qué muestra:** la misma comparación de la lluvia con ERA5, con CORe y con el promedio de las estaciones del INAMHI de su provincia.
**Ejemplo (Manabí):** «La lluvia media es 129 mm/mes según ERA5, 136 según CORe y 115 según 73 estaciones: las tres se parecen. Gana una versión distinta con cada juez, pero las tres versiones ajustadas quedan entre −16 % y +12 %, frente al +51 % a +80 % de los modelos sin ajustar. En Manabí, ajustar mejora con cualquiera de los tres jueces; cuál ajuste es mejor depende de la referencia.» **Esa conclusión es de Manabí: en otras provincias, según CORe, ganan los modelos sin ajustar.**
**Ejemplo (Bolívar), donde ERA5 no sirve como juez de la lluvia:** «ERA5 da 789 mm/mes; CORe, 218, y 19 estaciones, 129. ERA5 da 6,1 veces lo que miden las estaciones. Corregir con ERA5 empeora la lluvia: el sesgo frente a las estaciones pasa de +256 % a +439 %. NEX-GDDP (+17 %) y la corrección con las estaciones (+14 %) son las más cercanas a las estaciones.»

**Cómo decidir según lo que le salió:**

| Qué le salió | Qué puede concluir |
|---|---|
| Cada corrección gana con su propio juez | Es lo normal: con los modelos del curso, la ganadora cambia en las 24 provincias. Compare cómo le va a cada versión con **los otros dos** jueces |
| Los tres jueces dan totales parecidos (menos de 25 % de diferencia) | Las versiones ajustadas son comparables. Elija por otra razón (escala, escenarios disponibles) y dígala |
| Según CORe gana «CMIP6 sin ajustar» (pasa en 12 de las 24 provincias con los modelos del curso) | No escriba que ajustar mejora siempre. Escriba: «ajustar mejora frente a ___ (ERA5 o las estaciones), pero no frente a CORe» |
| ERA5 da 1,5 veces o más la lluvia de las estaciones | Para la lluvia pesan más las estaciones. No presente el total de ERA5 ni el «corregido con ERA5» como la lluvia real de su provincia |
| No hay estaciones (Galápagos) | Compare solo ERA5 y CORe y declare la limitación |

**Cuidado también con las estaciones.** Hay pocas en las zonas altas y en la Amazonía. Los días sin dato se rellenaron con estaciones vecinas y con satélite, y el archivo no distingue los días medidos de los rellenados. El promedio da a cada estación el área que le queda más cerca, sin corregir por la altura: en la Sierra eso importa. Son la referencia más cercana a una medición que tenemos, no la verdad.
**Error frecuente:** callar que la ganadora cambia.

### 4.6 Mes a mes (sección 8) → 4.2

**Qué muestra:** en qué meses el error de cada versión es menor (mejora), mayor (empeora) o casi igual que sin ajustar.
**Ejemplo (Manabí, lluvia):** «Sin ajustar, los modelos dan 147 mm de más en abril y 66 mm de menos en febrero, el mes más lluvioso. La corrección con ERA5 mejora los 12 meses. NEX-GDDP mejora 11 y deja febrero igual (−68 mm): para inundaciones, ese es el mes que más importa.»
**Cómo se lee:** empiece por los meses de su capítulo 2, no por el mes con el número más grande.
**Error frecuente:** copiar las frases del cuaderno con los 12 meses.

### 4.7 La estación, figura `g6` (sección 9) → 4.2 y 5.2

**Qué muestra:** el modelo llevado a **un punto**, el de la estación.
**Ejemplo (Manabí, estación del aeropuerto de Manta):** «La estación mide 33 mm/mes; la provincia recibe 129 según ERA5. Los modelos sin ajustar dan 206 mm/mes (+523 %). Corregidos con la estación, 30 mm/mes (−8 %). Manta es uno de los lugares más secos de la provincia: ese resultado vale para Manta, no para Manabí.»
**Error frecuente:** escribir «la lluvia de la provincia es la de la estación».

## 5. Cómo escribir la sección 4 y la 5.1

### 5.1 Hoja de trabajo (cópiela en su cuaderno de apuntes y llénela en clase)

Son **dos tablas porque hay dos jueces**. No compare un número de la primera con uno de la segunda.

**Hoja 1. Juez: ERA5** (secciones 7 y 8 del cuaderno)

| Versión | Periodo | Sesgo T (°C) | RMSE T (°C) | Sesgo lluvia (mm/mes) | Sesgo lluvia (%) | RMSE lluvia (mm/mes) | r lluvia | Meses de lluvia en que mejora | Meses en que empeora |
|---|---|---|---|---|---|---|---|---|---|
| CMIP6 sin ajustar (elegidos) | 1995–2014 | | | | | | | — | — |
| CMIP6 corregido con ERA5 | 1995–2014 | | | | | | | | |
| NEX-GDDP | 1995–2014 | | | | | | | | |
| CORDEX, todas las corridas | 1986–2005 | | | | | | | | |
| CORDEX, solo RCA4 | 1986–2005 | | | | | | | — | — |
| CORDEX, solo REMO2009 | 1986–2005 | | | | | | | — | — |
| CMIP6 sin ajustar, en los años de CORDEX | 1986–2005 | | | | | | | — | — |

**Hoja 2. Juez: las estaciones, solo lluvia, 1995–2014** (sección 7.1, tabla «Detalle con el juez “estaciones”», y última frase de la sección 8)

| Versión | Sesgo (mm/mes) | Sesgo (%) | RMSE (mm/mes) | r | Meses en que mejora | Meses en que empeora |
|---|---|---|---|---|---|---|
| CMIP6 sin ajustar | | | | | — | — |
| CMIP6 corregido con las estaciones | | | | | | |
| NEX-GDDP | | | | | — | — |

*Ejemplo (Manabí):* sin ajustar, +92 mm/mes (+80 %), RMSE 106, r 0,86; corregido con las estaciones, 0 mm/mes (0 %), RMSE 13, r 0,99, y mejora los 12 meses; NEX-GDDP, +1 mm/mes (+1 %), RMSE 19, r 0,98.

### 5.2 Qué va en cada apartado

| Apartado | Qué escribe | De dónde sale | Preguntas |
|---|---|---|---|
| **4.1** Las versiones | Una frase por versión: de dónde sale, qué le hace el método y con qué se ajustó. Una frase con la advertencia de CORDEX | Secciones 3 y 5 del cuaderno | 1 y 2 |
| **4.2** Cuánto cambian | La tabla A y la tabla B (resumidas), la figura `g4` y la `g5`. Un párrafo de temperatura, uno de lluvia, uno de los meses que le importan y un cierre: cuál se parece más y **según qué juez** | Secciones 7, 7.1, 8 y 9 | 3 a 6 |
| **4.3** Qué gana y qué arriesga | Una ventaja y un riesgo por método, cada uno con un número suyo. La figura `g2` para lo que la corrección no arregla | Secciones 6, 6.1 y la tabla de la sección 10 | 7 |
| **5.1** Decisión final | ¿Mantiene o cambia los modelos de la 3.5? ¿Con qué método trabajará en la Unidad IV? ¿Qué número lo sustenta? | Todo lo anterior | 8 |
| **5.2** Limitaciones | Las que le salieron a usted: juez incierto, CORDEX de CMIP5, estación sin temperatura, factores altos | Avisos ⚠ del cuaderno | — |

**La «corrección con la estación» que pide el criterio 3 (a)** es la fila «CMIP6 corregido con las estaciones» de la hoja 2: preséntela siempre junto a la fila «sin ajustar» de esa misma hoja. La corrección con una sola estación (sección 9) es un complemento, útil si su sitio está cerca de ella. En Galápagos no hay estaciones con años suficientes: escriba esa razón y use la corrección con ERA5.

### 5.3 Ejemplos de redacción (Manabí)

| Débil | Buena |
|---|---|
| «La corrección de sesgo mejoró los modelos.» | «Corregidos con ERA5 de 1981–1994, los tres modelos pasan de +60 % a 0 % de lluvia en 1995–2014 y su RMSE baja de 95 a 10 mm/mes (Tabla 4.1). Parte de esa ventaja se debe a que se miden con la misma base con que se corrigieron: frente a las 73 estaciones, el sesgo es de +12 %.» |
| «NEX-GDDP es malo en temperatura.» | «NEX-GDDP es más cálido que ERA5 en todos los meses (de +1,0 a +1,4 °C). Se ajustó con GMFD, otra observación, y eso puede explicar buena parte de la diferencia: ERA5 y CORe tampoco coinciden (difieren 0,9 °C).» |
| «CORDEX es mejor porque tiene más resolución.» | «En 1986–2005, las 11 corridas de CORDEX dan +362 % de lluvia frente a ERA5, y los modelos globales elegidos, +56 %. Con más resolución, el modelo regional RCA4 empeora la lluvia de Manabí.» |
| «La corrección tiene limitaciones.» | «La corrección no arregla la física: con un solo factor, ACCESS-CM2 acierta el total del año (1510 mm frente a 1546 mm), pero mantiene su máximo en agosto (r = −0,74), cuando en Manabí es febrero.» |

**Plantilla para 5.1:** «Mantengo / cambio los modelos ___, ___ y ___ de la sección 3.5, porque ___ (número antes de corregir). En la Unidad IV trabajaré con el método ___, porque frente a ___ (juez) su sesgo de ___ es ___ y en los meses ___, que son los que importan para ___, su error es ___. Acepto el riesgo de que ___.»

**Tres reglas para decidir sin equivocarse:**
1. Los **modelos** se eligen por su desempeño **antes** de corregir; el **método**, por lo que vio en este cuaderno.
2. Un modelo con el ciclo de la lluvia al revés no se rescata corrigiéndolo.
3. Ninguna versión es «la verdad». Diga frente a qué juez es la más cercana.

## 6. Señales de alerta

| Mensaje del cuaderno | Qué significa | Qué hace usted |
|---|---|---|
| «no tiene años suficientes en 1981–1994 y 1995–2014» (temperatura) | Ninguna estación elegida del curso tiene temperatura en 1981–1994 | Corrija la temperatura solo con ERA5 y escríbalo como limitación en 5.2 |
| «⚠ La corrección EMPEORA el RMSE de la lluvia en: …» | En esos modelos corregir no ayudó | Úselo en 4.3. Si uno es suyo, vuelva a pensarlo en 5.1 |
| «⚠ … factores de lluvia mayores que 5» | El modelo casi no llueve en esos meses | No saque conclusiones de esos meses con ese modelo |
| «⚠ ERA5 da … veces la lluvia de las estaciones» | ERA5 da mucha más lluvia que las estaciones de su provincia | No presente el total de ERA5 como real; apóyese en las estaciones |
| «⚠ Las dos observaciones de la temperatura difieren 1 °C o más» | El juez de la temperatura es dudoso | No declare ganadora en temperatura por un sesgo menor que esa diferencia; anótelo en 5.2 |
| «⚠ Según CORe, los modelos SIN ajustar son los más cercanos» | Con ese juez, ajustar no mejoró | Diga frente a qué observación mejora cada ajuste |
| «⚠ La versión más cercana en la lluvia CAMBIA según la observación» | La respuesta depende del juez | Diga con qué juez concluye y por qué |
| «⚠ Galápagos…» | Las islas son más pequeñas que una celda | Es la primera limitación de su capítulo |
| «⚠ Su provincia no tiene CORDEX…» (Galápagos) | El dominio de Sudamérica termina cerca de 91° O y solo cubre el 37 % del área de las islas | Escriba esa razón en 4.1, deje vacías las filas de CORDEX de la hoja de trabajo y, en la pregunta 5, explique por qué no se puede comparar |
| «⚠ Los datos de CORDEX no están…» | Falta actualizar el código del curso | **Entorno de ejecución › Desconectar y eliminar**, y ejecute todo de nuevo. Si sigue, avise al docente |
| «⚠ Con el mismo modelo global, un modelo regional da 1,5 veces o más la lluvia del otro» | El resultado de CORDEX depende del modelo regional | Escriba «CORDEX con RCA4» o «con REMO2009», no solo «CORDEX», y úselo como riesgo en 4.3 |
| «No reconozco estos modelos» | Un nombre está mal escrito | Copie los nombres de la lista del mensaje |

## 7. Si no hay internet o no hay energía

- **Con internet débil:** abra la [salida ya corrida de su provincia](IA3_04_salidas/README.md). Tiene todas las tablas y figuras. Son las de los tres primeros modelos del ranking del curso, no necesariamente los suyos: sirven para aprender a leer y para las filas de «los 12». Para sus modelos, ejecute el cuaderno cuando vuelva la conexión.
- **Sin nada:** trabaje la hoja de la sección 5.1 en papel con los números que ya copió, y redacte 4.1, que no necesita números.

## 8. Qué pasa después

En la **Unidad IV** proyectará el clima de su provincia con los modelos y el método de su sección 5.1. La corrección de hoy supone que el error del pasado será el mismo en el futuro: por eso el riesgo que escribió en 4.3 es también un riesgo de su proyección.

## Anexo A. Preguntas para el capítulo 3 (las mismas del cuaderno)

1. **(4.1)** ¿De dónde sale cada versión y qué le hace el método a los datos? ¿Cuál es dinámica y cuáles son estadísticas?
   *Empiece así:* «La versión ___ proviene de ___ y ___».
2. **(4.1)** ¿Por qué CORDEX se compara en 1986–2005 y no en 1995–2014?
   *Empiece así:* «Porque sus corridas históricas ___».
3. **(4.2)** ¿Cuánto cambian el sesgo de la temperatura (°C) y el de la lluvia (mm/mes y %) de sus modelos al corregirlos? ¿Y con NEX-GDDP?
   *Empiece así:* «El sesgo de la lluvia pasa de ___ a ___».
4. **(4.2)** ¿En qué meses mejora y en qué meses empeora cada versión? ¿Coinciden con los meses que importan para el uso o la amenaza de su capítulo 2?
   *Empiece así:* «Para ___ importan los meses ___. En ellos, ___».
5. **(4.2)** ¿CORDEX mejora a los modelos globales sin ajustar en su provincia? Use solo la tabla B. En Galápagos, explique por qué no se puede comparar.
   *Empiece así:* «En 1986–2005, CORDEX difiere de ERA5 en ___, y los modelos globales en ___».
6. **(4.2)** ¿Cuál versión se parece más a la observación y por qué? ¿Se mantiene si la referencia es CORe o las estaciones?
   *Empiece así:* «Según ERA5 es ___; según las estaciones, ___».
7. **(4.3)** ¿Qué gana y qué arriesga cada método? Use el modelo de la sección 6.1 para mostrar lo que la corrección no arregla.
   *Empiece así:* «El método ___ gana ___, pero arriesga ___: en mi provincia, ___».
8. **(5.1)** ¿Mantiene o cambia los modelos de la sección 3.5? ¿Con qué método trabajará en la Unidad IV y qué número lo sustenta?
   *Use la plantilla de la sección 5.3.*

## Anexo B. Los archivos que deja el cuaderno

| Archivo | Qué tiene | Dónde se usa |
|---|---|---|
| `IA3_04_versiones_<provincia>.csv` | Las tablas A y B juntas, con su periodo | 4.2 |
| `IA3_04_lluvia_referencias_<provincia>.csv` | La lluvia con los tres jueces | 4.2 y 5.2 |
| `IA3_04_mes_a_mes_<provincia>.csv` | El error de cada versión en cada mes | 4.2 |
| `IA3_04_antes_despues_<provincia>.csv` | Los 12 modelos antes y después de corregir | 4.2 y anexo B |
| `IA3_04_correcciones_<provincia>.csv` | Δ y f de cada mes y cada modelo | Anexo B |
| `IA3_04_metricas_por_modelo_<provincia>.csv` | Las métricas de cada modelo en cada versión, incluida cada corrida de CORDEX | 5.1 y anexo B |
| `IA3_04_estacion_<provincia>.csv` | La comparación con su estación (no aparece en Galápagos) | 4.2 |
| `IA3_04_metadatos.json` | Estudiante, provincia, modelos, periodos y estación | Anexo B |
| `IA3_04_g1` a `g5` (`.png`) | Antes y después · lo que no arregla · temperatura · lluvia · tres jueces | 4.2 y 4.3 |
| `IA3_04_g6` (`.png`) | La lluvia en la estación (no aparece en Galápagos). Hay una `g7` de temperatura solo si usted escribe otra estación con temperatura desde 1981 | 4.2 |

## Anexo C. De dónde salen los datos

| Dato | Fuente | Qué debe saber |
|---|---|---|
| CMIP6 | Pangeo/ESGF, los 12 modelos de los pasos 2 y 3 | Promediados sobre la provincia |
| NEX-GDDP-CMIP6, v2.0 | NASA; Thrasher et al. (2022), *Scientific Data* 9, 262, doi:10.1038/s41597-022-01393-4 | Ajustado con GMFD 1960–2014; ~25 km. CESM2 usa otra corrida (r4i1p1f1) que la del paso 2 (r1i1p1f1) |
| CORDEX SAM-44 | ESGF; 11 corridas históricas: RCA4 v3 (SMHI) con 10 modelos globales de CMIP5 y REMO2009 v1 (MPI-CSC) con MPI-ESM-LR | ~50 km; histórico hasta 2005 |
| ERA5 y CORe | Los mismos de las prácticas 1 y 2 | Reanálisis: modelos que incorporan observaciones |
| Estaciones del INAMHI | Repositorio del curso | Promedio de la provincia por polígonos de Thiessen; vacíos rellenados |
| Método de corrección | Escalamiento lineal mensual; Teutschbein y Seibert (2012), *Journal of Hydrology* 456–457, 12–29, doi:10.1016/j.jhydrol.2012.05.052 | Corrige medias, no extremos |
