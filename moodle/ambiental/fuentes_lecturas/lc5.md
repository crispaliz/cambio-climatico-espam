# Lectura complementaria 5 — Métricas para evaluar modelos climáticos: sesgo, RMSE, correlación, desviación estándar y diagrama de Taylor

**Dic, 2026 · \@CristianPaliz**

Antes de usar un modelo climático para hablar del futuro de su provincia, hay que preguntarle cómo le fue con el pasado. Esa pregunta se responde con unas pocas métricas: cuánto se pasa en promedio, cuánto se equivoca en un mes típico, si sigue el ritmo de las estaciones y si su ciclo anual es tan marcado como el real. Esta lectura explica cada métrica con un ejemplo real de Manabí, muestra cómo se relacionan entre sí y cómo se leen todas juntas en el diagrama de Taylor. Código CCA-LC-05 · versión 1.0 · © 2026 Cristian Omar Paliz Acosta, ESPAM MFL.

## Datos de la actividad

| Aspecto | Detalle |
|---|---|
| Asignatura | Cambio Climático, Ingeniería Ambiental (sexto nivel) |
| Unidad y semana | Unidad III, semana 11 (22 de diciembre de 2026): métricas de evaluación |
| Tipo de recurso | Lectura complementaria elaborada por el docente. Acompaña a la presentación didáctica de la semana 11 y al paso 3 de la Práctica 3 (`IA3_03`) |
| Tiempo estimado | 45 minutos de lectura y 30 minutos de cuestionario |
| Modalidad | Individual. Es autosuficiente: no hace falta internet |
| Materiales | Esta lectura, una calculadora o el celular y papel |
| Entrega | El cuestionario del final, en la fecha que indique el docente |

Al terminar la lectura, usted podrá:

1.  Calcular el sesgo y el RMSE de un modelo a partir de una tabla de 12 meses.
2.  Explicar qué mide la correlación (r) y por qué una r alta no basta para decir que un modelo es bueno.
3.  Usar el cociente de desviaciones para saber si el ciclo anual del modelo es más plano o más marcado que el real.
4.  Comprobar la relación RMSE² = sesgo² + RMSE centrado² y explicar qué parte del error es de nivel y qué parte de forma.
5.  Leer un diagrama de Taylor sin olvidar lo que no muestra.

## 1. Qué se compara y por qué

En la Práctica 3 usted compara la **climatología** de 1995–2014 de cada modelo CMIP6 con la de la observación (ERA5 o su estación): 12 valores, uno por mes, contra 12 valores. No se comparan años sueltos. Un modelo climático no reproduce el año 1998 tal como ocurrió: su El Niño llega cuando su propia física lo produce, no en las mismas fechas que el real. Lo que sí debe reproducir es el clima: los promedios y el ciclo anual.

En toda la lectura, **M** es el valor del modelo en un mes y **O**, el de la observación en el mismo mes.

## 2. El sesgo: la balanza mal calibrada

> Sesgo = promedio de (M − O) en los 12 meses

El **sesgo** dice si el modelo se pasa (positivo) o se queda corto (negativo), en promedio. Analogía: una **balanza mal calibrada** que siempre marca 2 kg de más. El error es el mismo todos los días y se corrige restando 2 kg; por eso el sesgo es la parte del error que puede quitar la corrección de sesgo que verá en la sesión de downscaling.

Cuidado: el sesgo puede valer cero aunque el modelo sea malo, si se pasa en unos meses y se queda corto en otros. Los errores se cancelan.

## 3. El RMSE: el error de un mes típico

> RMSE = √[ promedio de (M − O)² ]

El **RMSE** (raíz del error cuadrático medio) dice cuánto se equivoca el modelo en un mes típico, sin importar el signo. Al elevar al cuadrado, los errores negativos ya no cancelan a los positivos, y los errores grandes pesan más. Se expresa en las mismas unidades que la variable (mm/mes o °C).

**Ejemplo resuelto (datos reales: lluvia de Manabí, climatología 1995–2014, ERA5 y MRI-ESM2-0 del repositorio del curso).**

| Mes | O, ERA5 (mm) | M, MRI (mm) | M − O | (M − O)² |
|---|---|---|---|---|
| Ene | 218,8 | 312,8 | 94,0 | 8835 |
| Feb | 323,3 | 256,7 | −66,6 | 4438 |
| Mar | 288,5 | 306,1 | 17,6 | 309 |
| Abr | 221,8 | 328,8 | 107,0 | 11 446 |
| May | 119,6 | 182,9 | 63,3 | 4007 |
| Jun | 58,4 | 114,5 | 56,1 | 3147 |
| Jul | 41,9 | 91,6 | 49,7 | 2470 |
| Ago | 28,2 | 111,9 | 83,7 | 7004 |
| Sep | 40,2 | 155,3 | 115,1 | 13 259 |
| Oct | 42,1 | 128,3 | 86,2 | 7430 |
| Nov | 56,1 | 97,6 | 41,5 | 1722 |
| Dic | 107,2 | 233,3 | 126,1 | 15 896 |
| **Suma** | | | **773,7** | **79 962** |

Tabla 1. Cálculo del sesgo y del RMSE de MRI-ESM2-0 (valores de la climatología redondeados a un decimal).

1.  Sesgo = 773,7 / 12 = **+64,5 mm/mes**. Como la media de ERA5 es 128,9 mm/mes, el sesgo relativo es 64,5 / 128,9 = **+50 %**: el modelo llueve la mitad más de lo observado.
2.  Promedio de los cuadrados = 79 962 / 12 = 6664.
3.  RMSE = √6664 = **81,6 mm/mes**.

El RMSE (81,6) es mayor que el sesgo (64,5). La diferencia se debe a que el modelo no se equivoca lo mismo todos los meses: en febrero se queda corto (−66,6) y en diciembre se pasa mucho (+126,1).

## 4. La correlación: bailar al mismo ritmo

La **correlación de Pearson** (r) va de −1 a 1 y mide si el modelo sube cuando la observación sube y baja cuando baja: si **sigue el ritmo** del ciclo anual. Analogía: dos personas que **bailan al mismo ritmo** aunque una dé pasos más largos que la otra. r no se fija en el tamaño de los pasos (la amplitud) ni en dónde está parado cada uno (el nivel): solo en el ritmo.

Para MRI-ESM2-0, r = **0,87**: la época lluviosa está en los meses correctos. Pero r no ve el sesgo. Sumar 100 mm a todos los meses del modelo no cambia r, aunque el modelo empeore mucho. Por eso **una r alta nunca basta** para decir que un modelo es bueno.

Un r negativo significa que el modelo baila al revés: llueve cuando en la realidad es época seca. Ese error no se arregla restando un número; es un error de física.

## 5. La desviación estándar: qué tan marcado es el ciclo

La **desviación estándar** (σ) de los 12 valores mide cuánto suben y bajan alrededor de su promedio: qué tan marcado es el ciclo anual. En el curso se usa la desviación poblacional (se divide entre 12, como DESVEST.P en Excel). El **cociente de desviaciones** compara las dos:

> Cociente de desviaciones = σ<sub>M</sub> / σ<sub>O</sub>

Si vale 1, el ciclo del modelo es tan marcado como el real; si es menor que 1, más plano; si es mayor, más exagerado. Para MRI-ESM2-0: σ<sub>M</sub> = 86,2 y σ<sub>O</sub> = 101,6 mm/mes, cociente = **0,85**: su contraste entre época lluviosa y seca es un poco más débil que el real. Se ve en la figura 1: el modelo no baja tanto en la época seca.

![Figura 1. Ciclo anual de la lluvia de Manabí, 1995–2014: ERA5 y MRI-ESM2-0 sin corregir. Sesgo +64,5 mm/mes, RMSE 81,6 mm/mes, r = 0,87, cociente de desviaciones 0,85. Elaboración propia con ERA5 y CMIP6 promediados sobre Manabí, repositorio del curso.](lc5_mri.png){width="6in"}

## 6. Cómo se relacionan: nivel y forma

Las métricas no son independientes. El error total (RMSE) se puede partir en dos piezas:

> RMSE² = sesgo² + RMSE centrado²

El **RMSE centrado** es el RMSE que queda después de quitarle a cada serie su propio promedio: mide solo el error de **forma** (ritmo y amplitud). El sesgo mide el error de **nivel**.

**Comprobación con MRI-ESM2-0:** 64,5² + 50,1² = 4160 + 2510 = 6670, y √6670 = 81,7 ≈ 81,6 (la diferencia es de redondeo). Aquí, el sesgo explica 4160 / 6664 ≈ **62 %** del error cuadrático: la mayor parte del error es de nivel, que es justo lo que una corrección de sesgo puede quitar.

Y el error de forma depende de las otras dos métricas (Taylor, 2001):

> RMSE centrado² = σ<sub>M</sub>² + σ<sub>O</sub>² − 2 · σ<sub>M</sub> · σ<sub>O</sub> · r

Con MRI: 86,2² + 101,6² − 2 × 86,2 × 101,6 × 0,87 = 7430 + 10 323 − 15 239 = 2514, y √2514 = 50,1 mm/mes. Esta relación es la que permite dibujar el diagrama de Taylor.

| Modelo | Sesgo (mm/mes) | RMSE (mm/mes) | r | σ<sub>M</sub>/σ<sub>O</sub> | Lo que dicen juntas |
|---|---|---|---|---|---|
| MRI-ESM2-0 | +64,5 (+50 %) | 81,6 | 0,87 | 0,85 | Buen ritmo; llueve de más, sobre todo en la época seca |
| EC-Earth3 | +266,4 (+207 %) | 273,1 | 0,82 | 0,70 | Buen ritmo, pero llueve tres veces lo real: error de nivel enorme |
| CNRM-CM6-1 | +85,3 (+66 %) | 210,1 | −0,36 | 1,29 | Ritmo al revés: máximo en septiembre, en plena época seca |

Tabla 2. Tres modelos, tres historias (datos reales de Manabí, 1995–2014, frente a ERA5).

Fíjese en EC-Earth3 y CNRM-CM6-1: EC-Earth3 tiene una r casi tan buena como MRI y el peor sesgo; CNRM tiene un sesgo menor que EC-Earth3, pero su r negativa revela un error de física que ninguna corrección de medias cura (lo verá en la sesión de downscaling).

> **Para pensar.** Si usted solo mirara el sesgo, ¿qué modelo de la tabla 2 elegiría? ¿Y si solo mirara r? ¿Por qué el curso combina varias métricas en un ranking?

## 7. El diagrama de Taylor: un tiro al blanco

El diagrama de Taylor (2001) dibuja en una sola figura tres cosas: la **r** (el ángulo), el **cociente de desviaciones** (la distancia al origen) y el **RMSE centrado** (la distancia a la estrella que representa la observación). Analogía: es un **tiro al blanco** donde el centro es la observación; cuanto más cerca cae el disparo, mejor reproduce el modelo la forma del ciclo anual.

Cuatro reglas de lectura:

1.  Más cerca de la estrella «Obs» = mejor forma y amplitud del ciclo anual.
2.  Dentro del arco de radio 1, el ciclo del modelo es más plano que el real; fuera, más marcado.
3.  A la izquierda del eje vertical quedan los modelos con r negativa: su ciclo va al revés.
4.  **El diagrama no muestra el sesgo.** Un modelo pegado a la estrella puede llover tres veces lo real. Lea siempre el diagrama junto con la tabla de métricas.

## 8. Vínculo con su práctica

| Tema de la lectura | Dónde lo usa |
|---|---|
| Climatología 1995–2014, no años sueltos (sección 1) | `IA3_02` e `IA3_03`: todas las métricas |
| Sesgo y RMSE a mano (secciones 2 y 3) | `IA3_03`, sección 4: comprobación con calculadora |
| r y cociente de desviaciones (secciones 4 y 5) | `IA3_03`, tabla de métricas; capítulo 3, sección 3.1 |
| RMSE² = sesgo² + RMSE centrado² (sección 6) | `IA3_03`, sección 4; capítulo 3, sección 3.1 |
| Diagrama de Taylor (sección 7) | `IA3_03`, sección 6; capítulo 3, sección 3.2 |

## Cuestionario

Responda primero sin volver a la lectura; luego revísela y corrija en otro color. Entregue ambas versiones.

1.  Con la analogía de la balanza, explique qué mide el sesgo y por qué puede valer cero en un modelo malo.
2.  Un modelo de temperatura tiene estos errores (M − O) en cuatro meses: +1, −1, +1, −1 °C. Calcule el sesgo y el RMSE. ¿Qué le enseña el resultado?
3.  Con la tabla 1, calcule el sesgo solo de los meses de junio a noviembre. ¿En qué época se equivoca más MRI-ESM2-0?
4.  ¿Por qué sumar 100 mm a todos los meses de un modelo no cambia su correlación?
5.  Un modelo tiene r = −0,4. Describa con palabras cómo es su ciclo anual comparado con el real.
6.  Un modelo tiene σ<sub>M</sub> / σ<sub>O</sub> = 0,5. ¿Su ciclo anual es más plano o más marcado que el real?
7.  Un modelo tiene sesgo de 30 mm/mes y RMSE centrado de 40 mm/mes. Calcule su RMSE.
8.  ¿Cuál afirmación sobre el diagrama de Taylor es correcta?
    a.  El modelo más cercano a la estrella siempre tiene el menor sesgo.
    b.  Muestra la correlación, el cociente de desviaciones y el RMSE centrado, pero no el sesgo.
    c.  Los modelos a la izquierda del eje vertical llueven menos que la observación.
    d.  Solo sirve para la temperatura.
9.  Con la tabla 2, explique por qué EC-Earth3 y CNRM-CM6-1 fallan de maneras distintas, y cuál de los dos errores podría quitar una corrección de sesgo.
10. **Pregunta sobre su provincia.** Con su tabla de métricas de `IA3_03`: a) nombre el modelo con menor RMSE en lluvia y diga si su error es sobre todo de nivel o de forma (use RMSE² = sesgo² + RMSE centrado²); b) nombre un modelo con r alta y sesgo grande; c) ¿hay algún modelo con r negativa? ¿Lo descartaría para su estudio? Justifique.

## Para profundizar

-   Taylor (2001), secciones 1 a 3: el artículo original del diagrama, con su geometría explicada paso a paso.
-   Wilks (2019), capítulo 9: las métricas de verificación con más detalle.
-   Eyring et al. (2016): qué es CMIP6 y por qué sus modelos se evalúan contra observaciones.

## Referencias

-   Eyring, V., et al. (2016). Overview of the Coupled Model Intercomparison Project Phase 6 (CMIP6) experimental design and organization. *Geoscientific Model Development*, 9(5), 1937–1958. https://doi.org/10.5194/gmd-9-1937-2016
-   Hersbach, H., et al. (2020). The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, 146(730), 1999–2049. https://doi.org/10.1002/qj.3803
-   Taylor, K. E. (2001). Summarizing multiple aspects of model performance in a single diagram. *Journal of Geophysical Research: Atmospheres*, 106(D7), 7183–7192. https://doi.org/10.1029/2000JD900719
-   Wilks, D. S. (2019). *Statistical Methods in the Atmospheric Sciences* (4.ª ed.). Elsevier.
