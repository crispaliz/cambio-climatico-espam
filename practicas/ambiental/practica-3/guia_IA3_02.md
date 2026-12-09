# Guía del estudiante — IA3_02 · Los modelos CMIP6 frente a su provincia

**Cambio Climático · Ingeniería Ambiental · ESPAM MFL** · Guía CC-IAM-P3-02-G · Versión 1.0 · diciembre de 2026

| | |
|---|---|
| Cuaderno | [`IA3_02_historico_cmip6`](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_02_historico_cmip6.ipynb) (versión 1.0) |
| Pregunta que responde | ¿Los modelos climáticos reproducen la temperatura y la lluvia de mi provincia? ¿En qué meses, cuánto y en qué dirección se equivocan? |
| Cuándo | Miércoles 16 de diciembre de 2026, 11:00–13:00 (2 horas con el docente) y 1 hora sin docente |
| Tiempo | Con el docente (2 h): secciones 1 a 5 (≈ 25 min), sección 6 (40 min), sección 7 (15 min), sección 8 (20 min), guardar (5 min). Sin docente (1 h): las preguntas, con números, en el borrador de la sección 2 |
| Necesita | La provincia de las prácticas 1 y 2; haber ejecutado **CR01 y CR02** con esa provincia (práctica 1); internet para el Atlas del IPCC (sección 8) |
| Deja en su Drive | En `Mi unidad/CC_datos/<provincia>/`: los 3 archivos `cmip6_*` (se reutilizan en `IA3_03` y en el paso 4). En `Mi unidad/CC_Ambiental/practica-3/<provincia>/`: climatologías, tabla de modelos, resumen del Atlas, metadatos y 3 figuras |
| Va al capítulo 3 | Sección 2, «Los modelos CMIP6 frente a su provincia» (2.1 modelos, 2.2 climatología y ciclo anual, 2.3 Atlas del IPCC) |
| Nivel | Básico: no hay que programar, solo completar formularios, ejecutar y leer resultados |

## 1. Antes de empezar

- [ ] Ejecutó en la práctica 1 los cuadernos comunes **CR01** y **CR02** con su provincia. Compruébelo: en `Mi unidad/CC_datos/<provincia>/` debe estar `serie_mensual_<provincia>.csv`. Si no está, ejecute CR01 (opción B, «release») y CR02 antes de la clase: tardan unos 5 minutos.
- [ ] Repasó la sesión 3.1 (malla, resolución, parametrizaciones, doble ZCIT) y el **glosario de la [plantilla del capítulo 3](capitulo-3_plantilla.md#glosario-y-fórmulas)**: sesgo, CMIP6, ERA5, doble ZCIT, región NWS.
- [ ] Tiene a mano el resultado del paso 1 (E4 y E5) y, de su capítulo 1, el nombre de la estación que usó.

**Decimales:** Python escribe con punto (24.3) y esta guía con coma (24,3). Es el mismo número. En la sección 8, **escriba los números con punto**.

## 2. Tres ideas que debe tener claras antes de ejecutar

1. **Una simulación histórica no copia los años reales.** El modelo recibe el CO₂, los aerosoles y los volcanes de cada año, pero genera su propio tiempo: su «1998» no es el 1998 real. Por eso se compara el **promedio de cada mes en 1995–2014** (la climatología, 12 valores) y **nunca** un año o un mes concreto.
2. **El periodo es 1995–2014**, no el 1981–2024 de su capítulo 1: el histórico de CMIP6 termina en 2014. El cuaderno recalcula la observación para ese periodo.
3. **Un modelo y la observación deben representar la misma zona.** Por eso la referencia principal es ERA5 promediado sobre la provincia, no la estación (que es un punto).

## 3. Paso a paso

| Sección del cuaderno | Qué hace usted | Qué debe ver | Si algo sale mal |
|---|---|---|---|
| **1. Datos** | Escribe su nombre, elige la provincia y deja `ARCHIVO_ESTACION` vacío (o escribe la estación de su capítulo 1, o `ninguna`) | Una línea con su nombre y la provincia | — |
| **2. Entorno** | Ejecuta y acepta el permiso de Drive con la cuenta del curso | Dos rutas que terminan en su provincia | Si falla el permiso, ejecute de nuevo |
| **3. Simulación histórica** | Lee | — | — |
| **4. Modelos CMIP6** | Ejecuta | Tabla de 12 modelos y `12 modelos · 1981-01 a 2014-12` | Si dice «El release no respondió», espere: extrae los modelos de Google Cloud en 5 a 10 minutos. Si se corta, ejecute de nuevo: con el release, lo ya descargado no se repite; la extracción desde Google Cloud empieza de nuevo |
| **5. Observación** | Ejecuta | Una línea sobre la estación y una tabla con 20 años de ERA5 y CORe | «Faltan datos… CR01/CR02»: ejecute esos cuadernos con la misma provincia y vuelva |
| **6. Ciclo anual** | Ejecuta y responde por escrito las 4 preguntas de lectura | Dos figuras (temperatura y precipitación) y dos tablas | Si una línea de modelo se sale mucho de las demás, no es un error: es ese modelo |
| **6.1 Lectura guiada** | Ejecuta, elige 3 o 4 modelos y explica la causa física | 24 frases, una tabla de dos filas y dos líneas sobre la diferencia entre ERA5 y CORe | — |
| **7. ECS frente a sesgo** | Ejecuta | Figura de 12 puntos con su nombre y un valor de r | — |
| **8. Atlas del IPCC** | Sigue los 8 pasos en el Atlas, escribe seis números y ejecuta | Tabla de dos filas y una frase con los cambios | «⚠ Falta completar»: escriba los números que faltan, con punto decimal |
| **Guardar** | Ejecuta | Lista de archivos `IA3_02_*` | — |
| **Preguntas** | Las responde en el borrador de la sección 2 | — | — |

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

© 2026 Cristian Omar Paliz Acosta · ESPAM MFL · Todos los derechos reservados
