# Guía del equipo — RD3_02 · Los modelos CMIP6 frente a la amenaza de su provincia

**Cambio Climático · Ingeniería en Riesgos de Desastres · ESPAM MFL** · Guía CC-IRD-P3-02-G · Versión 1.0 · diciembre de 2026

| | |
|---|---|
| Cuaderno | [`RD3_02_evaluacion_modelos`](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_02_evaluacion_modelos.ipynb) (versión 1.0) |
| Pregunta que responde | ¿Qué modelos reproducen mejor la amenaza de mi provincia (lluvia, extremos y El Niño), cuánto se equivocan y cuáles conviene usar para proyectarla? |
| Cuándo | Viernes 18 de diciembre de 2026: práctica de 11:00 a 13:00 con el docente y 2 horas sin docente. El lunes 14 (clase virtual) se repasan las métricas |
| Tiempo | Con el docente (2 h): secciones 1 a 6 (40 min), sección 7 (35 min), sección 8 (25 min), sección 9 (20 min). Sin docente (2 h): secciones 10 y 11, guardar y las preguntas en el borrador de las secciones 2 y 3 |
| Necesita | La provincia de las prácticas 1 y 2; haber ejecutado **CR01 y CR02** con esa provincia y **con la serie diaria**; su capítulo 1 con el Rx1day, el CDD y el efecto de El Niño (`RD1_01`, `RD1_02`) |
| Deja en su Drive | En `Mi unidad/CC_datos/<provincia>/`: los 4 archivos `cmip6_*` (se reutilizan en el paso de downscaling). En `Mi unidad/CC_Riesgos/practica-3/<provincia>/`: métricas, extremos, El Niño, rankings, incertidumbre, metadatos y 6 figuras |
| Va al capítulo 3 | Sección 2 (modelos y ciclo anual) y sección 3 (3.1 métricas, 3.2 extremos, 3.3 El Niño, 3.4 rankings, 3.5 incertidumbre) |
| Trabajo en equipo | Los **dos** integrantes ejecutan el cuaderno, cada uno en su Drive. Comparen la tabla de la sección 4: si es igual, usen el Drive oficial del equipo para las figuras |
| Nivel | Básico: no hay que programar, solo completar formularios, ejecutar y leer resultados |

## 1. Antes de empezar

- [ ] En `Mi unidad/CC_datos/<provincia>/` están `serie_mensual_<provincia>.csv` **y** `serie_diaria_<provincia>.csv`. Si falta la diaria, ejecute de nuevo CR01 (opción B) y CR02.
- [ ] Leyeron el **glosario y las fórmulas** de la [plantilla del capítulo 3](capitulo-3_plantilla.md#glosario-y-fórmulas): sesgo, RMSE, correlación, Taylor, ranking, Rx1day, R95p, CDD, factor de El Niño y la advertencia de escala.
- [ ] Tienen a mano, del capítulo 1: el Rx1day medio o de 25 años, el CDD y cuánto aumenta la lluvia en años de El Niño.
- [ ] Repasaron la sesión 3.1 (resolución, parametrizaciones, doble ZCIT).

**Decimales:** Python escribe con punto y esta guía con coma. Es el mismo número.

## 2. Tres ideas que deben tener claras antes de ejecutar

1. **Una simulación histórica no copia los años reales.** Cada modelo tiene su propio tiempo y sus propios años de El Niño. Por eso se comparan **promedios de 20 años** (la climatología y los índices medios de 1995–2014) y, para El Niño, **los años de El Niño de cada modelo**, no los observados.
2. **El mejor modelo para la lluvia media no es necesariamente el mejor para la amenaza.** Por eso hay dos rankings.
3. **La escala importa en los extremos.** El valor de una celda de 100 a 500 km es un promedio de área: por la escala, **se esperaría** que su Rx1day fuera menor que el de ERA5 y que el de una estación. Si un modelo da **más** que ERA5, la escala no lo explica: el modelo llueve de más. Comparen con ERA5 y CORe promediados sobre la provincia; la estación es solo un contraste.

## 3. Paso a paso

| Sección del cuaderno | Qué hacen | Qué deben ver | Si algo sale mal |
|---|---|---|---|
| **1. Datos** | Escriben los dos nombres, eligen la provincia y dejan `ARCHIVO_ESTACION` vacío (o la estación del capítulo 1, o `ninguna`) | Una línea con los dos nombres y la provincia | — |
| **2. Entorno** | Ejecutan y aceptan el permiso de Drive | Dos rutas que terminan en su provincia | — |
| **3. Simulación histórica** | Leen | — | — |
| **4. Modelos CMIP6** | Ejecutan | Tabla de 12 modelos y `12 modelos · 1981-01 a 2014-12` | «El release no respondió»: esperen 5 a 10 minutos (extrae los modelos de Google Cloud). Si se corta, ejecuten de nuevo (con el release no se repite lo descargado; la extracción desde Google Cloud empieza de nuevo) |
| **5. Observación** | Ejecutan | Una línea sobre la estación y una tabla con 20 años de ERA5 y CORe | «Faltan datos… CR01/CR02»: ejecuten esos cuadernos con la misma provincia |
| **6. Ciclo anual** | Ejecutan y responden por escrito las 4 preguntas de lectura | Dos figuras y dos tablas | — |
| **6.1 Lectura guiada** | Ejecutan, eligen 3 o 4 modelos y explican la causa física | 24 frases y una tabla de dos filas | — |
| **7. Métricas en las medias** | Eligen un modelo, ejecutan y **comprueban con la calculadora** el sesgo y el RMSE; luego ejecutan la tabla y el diagrama de Taylor | Tabla de 12 meses, 4 líneas de cálculo con la comprobación RMSE² = sesgo² + RMSE centrado², dos tablas de 13 filas y dos diagramas | Si hay modelos con r < 0, el diagrama es un semicírculo y esos modelos quedan a la izquierda, marcados «(r < 0)»: su ciclo anual va al revés |
| **8. Extremos** | Ejecutan | Tabla de 14–15 filas y figura de tres paneles | — |
| **9. El Niño** | Ejecutan | Tabla del factor, una línea con el factor observado y figura de barras | «⚠ No se pudo descargar el ONI»: ejecuten de nuevo con conexión |
| **10. Dos rankings** | Ejecutan | Ranking para la amenaza, comparación de puestos y los tres primeros de cada uno | — |
| **11. Incertidumbre** | Ejecutan | Tabla de tres filas | — |
| **Guardar** | Ejecutan | Lista de archivos `RD3_02_*` | — |
| **Preguntas** | Las responden en el borrador | — | — |

## 4. Cómo leer cada salida

### 4.1 Tabla de modelos y figuras 1 y 2 (secciones 4 y 6)

Igual que en la [guía de Ambiental del mismo paso](../../ambiental/practica-3/guia_IA3_02.md#4-cómo-leer-cada-salida): la tabla dice resolución, ECS y celdas; las figuras se leen con cuatro preguntas (forma, tamaño, dirección, observación).
**Ejemplo (Manabí):** «ERA5 da 323 mm en febrero y 28 mm en agosto. CanESM5 llueve todo el año (766 mm en febrero y 403 mm en agosto): es la doble ZCIT».

### 4.2 Métricas y diagrama de Taylor (sección 7)

**Cómo se leen:** sesgo = error medio; RMSE = error de un mes típico (incluye el sesgo); r = si sube y baja en los mismos meses (**no** mide el tamaño del error); cociente de desviaciones = si el ciclo anual es tan marcado como el real. En el Taylor, más cerca de la estrella = mejor forma; **el diagrama no muestra el sesgo**.
**Ejemplo (Manabí, lluvia):** «EC-Earth3 tiene r = 0,82 pero sesgo +266 mm/mes (+207 %): la forma es buena, el tamaño no». Con MRI-ESM2-0: RMSE² = sesgo² + RMSE centrado², 81,6² = 64,5² + 50,1²; por eso el RMSE nunca es menor que el sesgo. En temperatura, si el ciclo anual observado varía menos de 1 a 2 °C, r es poco confiable: léanla junto con el sesgo.

### 4.3 Extremos (sección 8)

**Qué muestra:** el promedio 1995–2014 del Rx1day, el R95p y el CDD de cada modelo, de ERA5, de CORe y de la estación, y el error en % frente a ERA5.
**Cómo se lee (Manabí):** «ERA5 da un Rx1day medio de 52,9 mm y CORe, a ~0,7°, 27,4 mm: las dos observaciones difieren en un 48 %, en buena parte por escala y método. Ocho de los 12 modelos dan **más** que ERA5 (CanESM5, 123,6 mm, +134 %): ahí la escala no explica el error, el modelo llueve de más. NorESM2-MM da 28,8 mm (−46 %): parte de esa diferencia puede ser de escala. En el CDD, ERA5 da 24 días; la mayoría de los modelos da menos de 12, porque llueve un poco casi todos los días (un error típico de las parametrizaciones de la convección, la "llovizna perpetua")».
**Advertencia que deben escribir:** el valor de una celda es un promedio de área. La estación del ejemplo (Manta, METAR) da un CDD de 113 días y un R95p de 90 mm: es un punto en la zona más seca, y la lluvia de los reportes METAR puede estar incompleta. No es comparable con un promedio provincial.

### 4.4 El Niño (sección 9)

**Qué muestra:** cuántos años de El Niño tuvo cada modelo en 1981–2014 (según su propio ONI), la lluvia de diciembre a mayo en esos años y en los neutros, y el **factor** (cociente).
**Cómo se lee (Manabí):** «En ERA5 (1981–2014, 10 temporadas de El Niño y 12 neutras), la temporada de El Niño tiene 1,45 veces la lluvia de los años neutros; en CORe, 1,63. CESM2 (1,59), CNRM-CM6-1 (1,48), MRI-ESM2-0 (1,38) y NorESM2-MM (1,35) quedan a menos de 0,15 del valor de ERA5; UKESM1-0-LL (1,03) casi no responde a El Niño».
**Muestra pequeña:** cada modelo tiene entre 6 y 15 años de El Niño; con tan pocos, su factor puede cambiar bastante si se agrega o se quita un evento. Díganlo como limitación.
**Por qué los años propios:** el modelo no sabe que 1997–98 fue un El Niño muy fuerte; tiene los suyos. Comparar su lluvia en 1998 con la observada no mide nada.
**Limitación que deben decir:** se usa el ONI (Niño 3.4, Pacífico central) y no el ICEN (Niño 1+2, frente a la costa) del capítulo 1, para aplicar el mismo índice a modelos y observación. El Niño costero puede dar lluvias que el ONI no anticipa.

### 4.5 Dos rankings (sección 10)

**Qué muestra:** el ranking en las medias (cuatro métricas de la lluvia mensual; a igual suma, va primero el de menor RMSE) y el ranking para la amenaza (error en Rx1day, R95p, CDD y en el factor de El Niño; a igual suma, el de menor error en el Rx1day), y cuántos de los tres primeros coinciden.
**Cómo se lee:** si coinciden pocos, **el mejor modelo para la lluvia media no es el mejor para la amenaza**. Para la gestión del riesgo manda el segundo. Digan siempre qué índices y qué referencia usaron. En Manabí coinciden 2 de 3: CESM2 y MRI-ESM2-0 están en los dos; NorESM2-MM es tercero en las medias, pero para la amenaza lo reemplaza CNRM-CM6-1, que reproduce mejor el CDD y El Niño.

### 4.6 Incertidumbre (sección 11)

**Qué muestra:** para la lluvia media, el Rx1day y el factor de El Niño: la observación, la media de los modelos y el menor y el mayor modelo.
**Cómo se lee:** la diferencia entre la media de los modelos y ERA5 es el **error común**; el rango entre el menor y el mayor es el **desacuerdo** (incertidumbre de modelo). Si el desacuerdo es mayor que el error común, no conviene confiar en un solo modelo.

## 5. Qué entregar en el capítulo 3 (secciones 2 y 3)

1. **2.1** La tabla de modelos con una lectura de la resolución (cuántas celdas tocan la provincia).
2. **2.2** Las figuras del ciclo anual leídas con números y la causa física de dos errores.
3. **3.1** Las métricas con su fórmula, unidad y lectura (el cálculo a mano como ejemplo), la tabla resumida y el diagrama de Taylor de la lluvia.
4. **3.2** La tabla y la figura de extremos, con números y con la advertencia de escala (celda frente a provincia y estación).
5. **3.3** El factor de El Niño observado y el de cada modelo, cuántos lo reproducen y por qué se usan los años propios.
6. **3.4** Los dos rankings, si coinciden y cuál usarán para la amenaza.
7. **3.5** El error común frente al desacuerdo, y el vínculo con E4 y E5 del paso 1.
8. En el anexo B: las tablas completas y los enlaces a los cuadernos de **los dos integrantes**.

| Débil | Buena |
|---|---|
| «Los modelos no representan bien los extremos.» | «Frente a ERA5 (52,9 mm), el Rx1day medio de los modelos va de 28,8 mm (NorESM2-MM, −46 %) a 123,6 mm (CanESM5, +134 %). Ocho de los 12 dan más que ERA5: ese exceso no es de escala sino de lluvia de más. CORe, a ~0,7°, da 27,4 mm: la observación misma es incierta.» *(Manabí)* |
| «Algunos modelos sí simulan El Niño.» | «Con sus propios años de El Niño, 4 de los 12 modelos quedan a menos de 0,15 del factor observado con ERA5 (1,45); UKESM1-0-LL da 1,03: no sirve para estudiar cómo cambiarán las lluvias de El Niño en Manabí.» *(Manabí)* |

## 6. Si no hay internet o no hay energía

El cuaderno necesita internet **al principio** (código del curso, unos 3 MB de modelos y el ONI de NOAA en la sección 9). Lo descargado queda en Drive: si se corta después de la sección 4, sigan cuando vuelva sin repetir la descarga. Si uno de los dos integrantes no tiene servicio, el otro ejecuta el cuaderno y lo comparte; el que no pudo lo ejecuta cuando vuelva (Regla 1 de la [plantilla](capitulo-3_plantilla.md#cómo-organizar-el-trabajo-del-equipo)). El plazo del borrador sigue la regla de contingencia de la [guía formativa](guia_formativa.md).

## Anexo A. Preguntas para el capítulo 3 (las mismas del cuaderno)

1. **(Sección 2.1)** ¿Qué resolución tienen los modelos y cuántas celdas tocan su provincia? ¿Qué implica para los extremos?
2. **(Sección 2.2)** ¿Qué modelos ubican la temporada lluviosa en los mismos meses que ERA5 y cuáles no? Dé dos ejemplos con números (mes, mm y %) y una causa física.
3. **(Sección 3.1)** Con el modelo del ejemplo y la tabla de métricas: ¿por qué una correlación alta no garantiza un modelo bueno? Use un modelo con r alta y sesgo grande.
4. **(Sección 3.2)** ¿Cuánto se equivocan los modelos en el Rx1day, el R95p y el CDD (en %)? ¿Cuántos dan un Rx1day mayor que ERA5 (la escala no lo explica) y cuántos menor (puede ser en parte escala)? ¿Cuánto difieren ERA5 y CORe?
5. **(Sección 3.3)** ¿Cuál es el factor de El Niño observado en su provincia y cuántos modelos lo reproducen? ¿Por qué se usan los años de El Niño de cada modelo y no los observados?
6. **(Sección 3.4)** ¿Coinciden los tres primeros del ranking en las medias con los del ranking para la amenaza? ¿Cuál usaría para la gestión del riesgo y por qué?
7. **(Sección 3.5)** ¿Qué es mayor en su provincia: el error común de los modelos o el desacuerdo entre ellos? Relacione el desacuerdo en el calentamiento futuro con E4 y E5 del paso 1.

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
