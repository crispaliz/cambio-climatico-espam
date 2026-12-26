# Guía del estudiante — IA3_02 · Los modelos CMIP6 frente a su provincia

**Cambio Climático · Ingeniería Ambiental · ESPAM MFL** · Guía CC-IAM-P3-02-G · Versión 1.1 · diciembre de 2026

| | |
|---|---|
| Cuaderno | [`IA3_02_historico_cmip6`](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_02_historico_cmip6.ipynb) (versión 1.1) |
| Pregunta que responde | ¿Los modelos climáticos reproducen la temperatura y la lluvia de mi provincia? ¿En qué meses, cuánto y en qué dirección se equivocan? |
| Cuándo | Miércoles 16 de diciembre de 2026, 11:00–13:00 (2 horas con el docente) y 1 hora sin docente |
| Tiempo | Con el docente (2 h): secciones 1 a 5 (≈ 25 min), sección 6 (40 min), sección 7 (15 min), sección 8 (20 min), guardar (5 min). Sin docente (1 h): las preguntas, con números, en el borrador de la sección 2 |
| Necesita | La provincia de las prácticas 1 y 2; haber ejecutado **CR01 y CR02** con esa provincia (práctica 1); internet para el Atlas del IPCC (sección 8) |
| Deja en su Drive | En `Mi unidad/CC_datos/<provincia>/`: los 3 archivos `cmip6_*` (se reutilizan en `IA3_03` y en el paso 4). En `Mi unidad/CC_Ambiental/practica-3/<provincia>/`: climatologías, tabla de modelos, resumen del Atlas, metadatos y 3 figuras |
| Va al capítulo 3 | Sección 2, «Los modelos CMIP6 frente a su provincia» (2.1 modelos, 2.2 climatología y ciclo anual, 2.3 Atlas del IPCC) |
| Nivel | Básico: no hay que programar, solo completar formularios, ejecutar y leer resultados |

**Cómo usar esta guía.** La sección 3 dice qué hacer en cada celda del cuaderno y qué debe salir. La sección 4 explica cómo leer cada tabla y cada figura, con ejemplos. La sección 5 dice qué va en cada parte de la sección 2 del capítulo. Los ejemplos son de **Manabí**: use los números de su provincia.

## 1. Antes de empezar

- [ ] Ejecutó en la práctica 1 los cuadernos comunes **CR01** y **CR02** con su provincia. Compruébelo: en `Mi unidad/CC_datos/<provincia>/` debe estar `serie_mensual_<provincia>.csv`. Si no está, ejecute CR01 (opción B, «release») y CR02 antes de la clase: tardan unos 5 minutos.
- [ ] Repasó la sesión 3.1 (malla, resolución, parametrizaciones, doble ZCIT) y el **glosario de la [plantilla del capítulo 3](capitulo-3_plantilla.md#glosario-y-fórmulas)**: sesgo, CMIP6, ERA5, doble ZCIT, región NWS.
- [ ] Tiene a mano el resultado del paso 1 (E4 y E5) y, de su capítulo 1, el nombre de la estación que usó.

**Decimales:** Python escribe con punto (24.3) y esta guía con coma (24,3). Es el mismo número. En la sección 8, **escriba los números con punto**.

## 2. Tres ideas que debe tener claras antes de ejecutar

1. **Una simulación histórica no copia los años reales.** El modelo recibe el CO₂, los aerosoles y los volcanes de cada año, pero genera su propio tiempo: su «1998» no es el 1998 real. Por eso se compara el **promedio de cada mes en 1995–2014** (la climatología, 12 valores) y **nunca** un año o un mes concreto.
2. **El periodo es 1995–2014**, no el 1981–2024 de su capítulo 1: el histórico de CMIP6 termina en 2014. El cuaderno recalcula la observación para ese periodo.
3. **Un modelo y la observación deben representar la misma zona.** Por eso la referencia principal es ERA5 promediado sobre la provincia, no la estación (que es un punto).

## 3. Paso a paso, celda por celda

Cada sección del cuaderno tiene un recuadro **«Qué debe ver»**. Después de ejecutar cada celda, compárelo con lo que salió. Si no coincide, busque la columna «Si algo sale mal». Los ejemplos son de **Manabí** (ejecución del 13 de diciembre de 2026); sus números serán otros.

**Plan de la clase del miércoles 16 (2 h con el docente):** secciones 1 a 5 (25 min) · sección 6 y 6.1 (40 min) · sección 7 (15 min) · sección 8, el Atlas (20 min) · guardar (5 min). **Sin docente (1 h):** las preguntas, con números, en el borrador de la sección 2.

**Sección 1. Datos del estudiante** · *Escriba aquí*

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Escribe su nombre en `ESTUDIANTE`, elige en `PROVINCIA` **la misma provincia de las prácticas 1 y 2** y deja `ARCHIVO_ESTACION` vacío: el cuaderno elige la estación del curso con más años completos en 1995–2014. Si quiere la estación de su capítulo 1, escriba su archivo (por ejemplo `inamhi/manabi/m0164.csv`); si no quiere estación, escriba `ninguna` | `Estudiante: Ana Pérez · provincia de Manabí` | Si cambia algo después, ejecute de nuevo **todas** las celdas siguientes |

**Sección 2. Preparar el entorno**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta y acepta la conexión con Google Drive con la cuenta del curso | `Mounted at /content/drive` y dos rutas que terminan en su provincia sin tildes ni espacios (`.../CC_datos/manabi`, `.../CC_Ambiental/practica-3/manabi`) | Si no pide la conexión o falla el permiso, en el menú: **Entorno de ejecución › Reiniciar sesión** y ejecute desde la sección 1 |

**Sección 3. Qué es una simulación histórica** · Solo lectura. Lea la tabla «Se puede comparar / No se puede comparar»: es la idea 1 de esta guía y la base de todo el paso 3.

**Sección 4. Traer los modelos CMIP6 de su provincia**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta. La primera vez trae del release del curso los tres archivos `cmip6_*` de su provincia (segundos) y los guarda en `CC_datos/<provincia>/`; las siguientes veces los lee de su Drive | Una tabla de 12 filas (centro, país, resolución, ECS y celdas en la provincia) y la línea `12 modelos · 1981-01 a 2014-12`. En Manabí, las celdas van de 3 (CanESM5, de 500 km, e IPSL-CM6A-LR, de 250 km) a 9 (EC-Earth3, de 100 km) | Si dice «El release no respondió», espere: extrae los modelos de Google Cloud en 3 a 10 minutos; no cierre la pestaña. Si se corta, ejecute de nuevo la celda. Si aparece el aviso de **1 o 2 celdas**, su provincia es más pequeña que la celda de algunos modelos: anótelo como limitación |

**Sección 5. La observación de referencia: ERA5, CORe y la estación**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta | Una línea con la estación elegida, otra con sus años completos de temperatura y de lluvia en 1995–2014, y una tabla de 6 filas con los años completos de cada referencia. En Manabí: la estación de Manta tiene 7 años de temperatura (no se usa) y 20 de lluvia (sí se usa) | «Faltan datos… ejecute CR01/CR02»: ejecute esos cuadernos con la misma provincia (5 minutos con la opción B) y vuelva a esta celda. Si la estación no se usa en una variable, es correcto: tiene menos de 15 años completos |

**Sección 6. Climatología 1995–2014**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta y responde **por escrito** las cuatro preguntas de lectura (forma, tamaño, dirección, observación) con números de las tablas | Dos figuras (`g1` temperatura y `g2` precipitación) con 12 líneas de color, una roja gruesa (la media del conjunto), una negra (ERA5), una negra discontinua (CORe) y quizá cuadrados grises (la estación); y dos tablas de 15 o 16 filas por 12 meses | Si una línea se sale mucho de las demás, no es un error: es ese modelo (en Manabí, CanESM5 llega a 996 mm en diciembre) |

**Sección 6.1. Lectura guiada**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta; elige 3 o 4 modelos de las frases y busca su causa física en la tabla de causas del cuaderno | 12 frases de temperatura y 12 de precipitación (error medio y los dos meses con mayor error), una tabla de dos filas (diferencia ERA5−CORe y rango entre modelos, mes a mes) y dos líneas que comparan las dos observaciones con los modelos | Las frases son un punto de partida: **no las copie**. Escriba con sus palabras y agregue la causa |

**Sección 7. ¿Los modelos más sensibles son los que más se equivocan hoy?**

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Ejecuta | La figura `g3` con 12 puntos (ECS en el eje horizontal, sesgo de temperatura en el vertical), la r entre las dos y una línea que dice si es significativa. En Manabí: r = −0,37, no significativa | — |

**Sección 8. El Atlas del IPCC** · *Escriba aquí*

| Qué hace | Qué debe ver | Si algo sale mal |
|---|---|---|
| Sigue los 8 pasos del cuaderno en interactive-atlas.ipcc.ch, escribe los seis números (mediana, p10 y p90 de temperatura y de lluvia) **con punto decimal** y ejecuta | Una tabla de dos filas con sus números y su fuente, y una frase con los cambios | «⚠ Falta completar»: escriba los números que faltan y ejecute de nuevo. Si el Atlas no abre, avise al docente y complete la sección cuando haya conexión: el resto del cuaderno no la necesita |

**Guardar los productos** · Ejecuta. Debe ver la lista de archivos `IA3_02_*` (anexo B de esta guía). Comparta el cuaderno «cualquier persona con el enlace» para el anexo B del capítulo.

**Los avisos «⚠ …»** no son errores de Python: avisan de una limitación o de un dato que falta. El cuaderno sigue, pero el capítulo debe nombrar la limitación o resolver el dato.

## 4. Cómo leer cada salida

### 4.1 Tabla de modelos (sección 4)

**Qué muestra:** el centro que desarrolló cada modelo, su país, la **resolución** (tamaño de la celda), la **ECS** (sensibilidad climática, la misma idea de E4 y E5 del paso 1) y cuántas celdas del modelo tocan su provincia.
**Cómo se lee:** «IPSL-CM6A-LR (Francia) tiene celdas de 250 km; su provincia cae en 3 celdas, así que el modelo ve una zona más grande que la provincia, que incluye mar o cordillera».
**Va a:** la tabla 2.1 del capítulo.

### 4.2 Figuras 1 y 2: el ciclo anual (sección 6)

**Qué muestran:** el promedio de cada mes en 1995–2014 para los 12 modelos (líneas de color), su promedio (roja gruesa), ERA5 (negra) y CORe (negra discontinua).
**Cómo se leen, en cuatro preguntas:** (1) **Forma:** ¿la estación lluviosa está en los mismos meses? (2) **Tamaño:** en el mes más lluvioso, ¿cuántos mm de más o de menos? (3) **Dirección:** ¿la mayoría sobrestima o subestima, y en qué meses? (4) **Observación:** ¿ERA5 y CORe coinciden?
**Ejemplo de lectura (Manabí, valores reales del cuaderno):** «ERA5 da 323 mm en febrero y 28 mm en agosto. CanESM5 da 766 mm en febrero (+137 %) y 403 mm en agosto: llueve todo el año, como si tuviera una banda de lluvia permanente sobre la costa (doble ZCIT). NorESM2-MM, en cambio, se queda corto: 134 mm en febrero (−58 %).»
**Error frecuente:** decir que un modelo «no reprodujo el año 1998». Esta figura no tiene años: son promedios.

### 4.3 Frases de la lectura guiada y tabla de dos filas (sección 6.1)

**Qué muestran:** para cada modelo, su error medio y sus dos meses con mayor error; y la comparación entre la diferencia ERA5−CORe y el rango entre modelos.
**Cómo se leen:** si el rango entre modelos (en Manabí, 650 mm/mes en promedio) es mucho mayor que la diferencia entre ERA5 y CORe (27 mm/mes), el problema está en los modelos, no en la observación. En la temperatura puede pasar lo contrario: en Manabí ERA5 está 0,9 °C más cálido que CORe, casi lo mismo que el sesgo medio de los modelos frente a ERA5 (−0,8 °C). Entonces no basta decir «los modelos son más fríos»: hay que decir **frente a cuál observación**.
**Atención:** las frases son un punto de partida. No las copie: elija modelos, agregue la causa física (tabla de causas del cuaderno) y escriba con sus palabras.

### 4.4 Figura 3: ECS frente a sesgo (sección 7)

**Qué muestra:** si los modelos más sensibles al CO₂ son también los que más se equivocan hoy en su provincia.
**Cómo se lee:** con 12 modelos, una correlación |r| menor que 0,58 no es estadísticamente significativa (p > 0,05): **no hay relación** demostrable. Eso separa dos incertidumbres: el error **actual** (resolución, parametrizaciones) y el desacuerdo en el calentamiento **futuro** (retroalimentaciones, E4 y E5 del paso 1).
**Va a:** la sección 2.2 y la sección 3.4 (incertidumbre).

### 4.5 Atlas del IPCC (sección 8)

**Qué muestra:** el cambio proyectado por los modelos CMIP6 en la región NWS para 2041–2060 con SSP2-4.5: la **mediana** (el valor del medio) y el **rango** de los percentiles 10 y 90 (el 80 % de los modelos está dentro).
**Cómo se lee:** «Para la región NWS, el Atlas da +___ °C (de ___ a ___) y ___ % de lluvia (de ___ a ___ %). Los modelos coinciden en que se calentará, pero no en el signo del cambio de la lluvia».
**Limitación que debe decir:** la región NWS es mucho más grande que su provincia e incluye Colombia y el norte del Perú. **Galápagos** no está en NWS: use la región oceánica EPO (*Equatorial Pacific Ocean*). Los nombres de los menús del Atlas pueden variar un poco entre versiones.

## 5. Qué entregar en el capítulo 3 (sección 2)

1. **2.1** La tabla de modelos (centro, país, resolución, ECS, celdas) con una lectura de qué implica la resolución.
2. **2.2** Las figuras 1 y 2 numeradas (Figura 2.1, Figura 2.2), con fuente, y una lectura **con números** de las cuatro preguntas; la causa física de al menos dos errores; la comparación ERA5 frente a CORe.
3. **2.3** El resumen del Atlas (mediana y rango) con su cita: IPCC (2021). *Interactive Atlas*. Cambridge University Press.
4. En el anexo B: el enlace a su cuaderno y la lista de archivos.

*Los ejemplos «Buena» son de Manabí. Use los números de su provincia.*

| Débil | Buena |
|---|---|
| «Los modelos no simulan bien la lluvia de la provincia.» | «Diez de los 12 modelos dan más lluvia que ERA5 en cada uno de los meses de junio a noviembre, cuando ERA5 da menos de 60 mm/mes; CanESM5 llega a 923 mm en noviembre (Figura 2.2). Es la firma de la doble ZCIT: una banda de lluvia al sur del ecuador que el modelo mantiene todo el año.» |
| «Los modelos son más fríos.» | «Diez de los 12 modelos dan la provincia más fría que ERA5, entre 0,1 y 1,7 °C (Tabla 2.2). Pero ERA5 está 0,9 °C más cálido que CORe: frente a CORe, 5 modelos quedan por encima y 7 por debajo, todos a menos de 1,1 °C. El sesgo de temperatura de los modelos es, en Manabí, del mismo tamaño que la incertidumbre de la observación.» |

## 6. Si no hay internet o no hay energía

El cuaderno necesita internet **al principio** (código del curso, unos 2 MB de modelos y, en la sección 8, el Atlas). Lo que descargó se queda en su Drive: si se corta la conexión después de la sección 4, puede seguir cuando vuelva sin repetir la descarga.

| Situación | Qué hacer |
|---|---|
| Internet lento | Espere a que termine la sección 4; las demás no descargan nada |
| Se cortó en la sección 4 | Vuelva a ejecutarla: los archivos que ya llegaron no se descargan de nuevo |
| Sin internet ni energía el día de la clase | Haga las secciones 1 a 7 cuando vuelva el servicio. El plazo del borrador se cuenta con la regla de contingencia de la [guía formativa](guia_formativa.md) |

## Anexo A. Preguntas para el capítulo 3 (las mismas del cuaderno)

1. **(Sección 2.1)** ¿Cuántas celdas de cada modelo tocan su provincia y qué resolución tienen? ¿Qué implica que una celda sea más grande que su provincia?
2. **(Sección 2.2)** En la temperatura: ¿la mayoría de los modelos da su provincia más fría o más cálida que ERA5? ¿Cuántos °C? Dé una causa física.
3. **(Sección 2.2)** En la precipitación: ¿qué modelos ubican la estación lluviosa en los mismos meses que ERA5 y cuáles no? Dé dos ejemplos con números (mes, mm y %).
4. **(Sección 2.2)** ¿La media del conjunto está más cerca de ERA5 que la mayoría de los modelos? ¿Por qué cree que pasa eso?
5. **(Sección 2.2)** ¿Qué es mayor en su provincia: la diferencia entre ERA5 y CORe, o el rango entre modelos? ¿Qué significa para la confianza en la observación?
6. **(Secciones 2.2 y 3.4)** Según la figura 3, ¿la ECS explica el sesgo de temperatura de los modelos en su provincia? ¿Qué dos incertidumbres distintas muestra eso?
7. **(Sección 2.3)** ¿Qué dice el Atlas del IPCC para la región NWS en 2041–2060 (mediana y rango)? ¿Coinciden los modelos en el signo del cambio de la lluvia?


## Anexo B. Los archivos que deja el cuaderno y qué tiene cada uno

Los CSV usan «;» como separador y coma decimal: se abren directamente en Excel.

| Archivo | Dónde | Qué tiene | Va a |
|---|---|---|---|
| `cmip6_mensual_<provincia>.csv` | `CC_datos/<provincia>/` | Temperatura (°C) y lluvia (mm/mes) de cada modelo, 1981–2014, promediadas sobre la provincia | Lo leen `IA3_03` y el paso 4 |
| `cmip6_modelos.csv` | `CC_datos/<provincia>/` | Centro, país, resolución, ECS y celdas de cada modelo | `IA3_03` (criterio ECS de la sección 9) |
| `cmip6_nino34.csv` | `CC_datos/<provincia>/` | Temperatura del mar en la región Niño 3.4 de cada modelo | No se usa en Ambiental |
| `IA3_02_modelos_<provincia>.csv` | `CC_Ambiental/practica-3/<provincia>/` | La tabla de la sección 4 | Tabla 2.1 |
| `IA3_02_climatologia_1995_2014_<provincia>.csv` | Ídem | Los 12 meses de cada modelo, de la media del conjunto y de las observaciones, en temperatura y lluvia | 2.2 y anexo B |
| `IA3_02_g1_<provincia>.png`, `IA3_02_g2_<provincia>.png` | Ídem | Ciclo anual de temperatura y de precipitación | Figuras 2.1 y 2.2 |
| `IA3_02_g3_<provincia>.png`, `IA3_02_ecs_sesgo_<provincia>.csv` | Ídem | ECS frente a sesgo de temperatura | 2.2 y 3.4 |
| `IA3_02_atlas_ipcc_NWS.csv` (en Galápagos, `IA3_02_atlas_ipcc_EPO.csv`) | Ídem | Sus seis números del Atlas con la fuente (aparece cuando los completa) | Tabla 2.2 |
| `IA3_02_metadatos.json` | Ídem | Estudiante, provincia, periodo, estación y referencias | Anexo B |

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
