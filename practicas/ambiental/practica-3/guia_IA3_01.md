# Guía del estudiante — IA3_01 · Modelo de balance de energía

**Cambio Climático · Ingeniería Ambiental · ESPAM MFL** · Guía CC-IAM-P3-01-G · Versión 1.0 · diciembre de 2026

| | |
|---|---|
| Cuaderno | [`IA3_01_balance_energia`](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/ambiental/practica-3/IA3_01_balance_energia.ipynb) (versión 1.0) |
| Simulador sin internet | [`balance_energia.html`](../../comun/simulador/balance_energia.html) (el mismo modelo, en el navegador) |
| Pregunta que responde | ¿Cuánto calienta el CO₂ y cuánto el albedo, por qué los modelos difieren y qué significa eso para el uso del suelo de mi provincia? |
| Cuándo | Miércoles 9 de diciembre de 2026, 11:00–13:00 (2 horas con el docente) y 1 hora sin docente |
| Tiempo | Con el docente (2 h): secciones 1 a 9 del cuaderno (≈ 15 min las secciones 1–3; 45 min la 4; 20 min las 5–6; 25 min la 7; 10 min la 8; 5 min la 9). Sin docente (1 h): las respuestas de la sección 10, con números |
| Necesita | La provincia de las prácticas 1 y 2; para la sección 7, **dos cambios de uso del suelo** de su provincia con su área y su fuente; para la sección 8, la **tendencia de temperatura** de su provincia (°C por década, de `IA1_03`) y el periodo en que la calculó |
| Deja en su Drive | `Mi unidad/CC_Ambiental/practica-3/<provincia>/`: el registro de simulaciones, la tabla de uso del suelo, los metadatos y 4 gráficas |
| Va al capítulo 3 | Sección 1, «El modelo más simple», y anexo de evidencia de la TAC (registro de simulaciones) |
| Nivel | Básico: no hay que programar, solo completar formularios, ejecutar y leer resultados |

## 1. Antes de empezar

- [ ] Tiene una cuenta de Google con espacio en Drive (los resultados pesan menos de 2 MB).
- [ ] Tiene a mano su capítulo 1 con la **tendencia de temperatura** de su provincia (°C por década, de `IA1_03`) y el periodo en que la calculó.
- [ ] Buscó **antes de la clase** dos cambios de uso del suelo de su provincia (por ejemplo, bosque → pasto o manglar → camaronera), con el área en km² y su fuente: [MapBiomas Ecuador](https://ecuador.mapbiomas.org/) o el mapa de cobertura y uso de la tierra del MAATE. Necesitan internet, por eso conviene traerlos listos.
- [ ] Si su provincia **no es de la Costa**: la radiación solar diaria de su provincia en el Atlas Solar del Ecuador (CONELEC, 2008), en kWh/m² al día.
- [ ] Descargó el simulador [`balance_energia.html`](../../comun/simulador/balance_energia.html) a su computadora o celular (botón **Download raw file** en GitHub). Así puede trabajar aunque se corte internet.
- [ ] Repasó la presentación de la sesión 3.1: balance de energía, forzamiento, retroalimentaciones y jerarquía de modelos.

**Una advertencia sobre los decimales:** Python escribe los decimales con **punto** (17.00) y esta guía con **coma** (17,00). Es el mismo número.

## 2. Paso a paso

| Sección del cuaderno | Qué hace usted | Qué debe ver | Si algo sale mal |
|---|---|---|---|
| **1. Datos** | Escribe su nombre y elige la provincia | Una línea con su nombre y la provincia | — |
| **2. Entorno** | Ejecuta. Acepta el permiso de Drive con la cuenta del curso | `Resultados en: …/CC_Ambiental/practica-3/<provincia>` | Si falla el permiso, vuelva a ejecutar la celda. Si no hay internet, pase al simulador HTML (sección 5 de esta guía) |
| **3. La ecuación** | Lee la tabla de símbolos y ejecuta | −18,6 °C sin efecto invernadero y 14,00 °C con él | — |
| **4. Experimentos E0–E8** | Ejecuta las tres celdas y responde las preguntas «Léala así» en su cuaderno de notas | Tabla de 9 filas (E0: 0,00 · E2: 3,00 · E3: 1,11 °C) y las gráficas 1 y 2 | Si E0 no da 0,00, avise al docente: el modelo estaría mal |
| **5. Experimento propio** | Elige valores con los deslizadores y escribe **por qué** | Gráfica 3 y una tabla vertical | El aviso «⚠ Falta escribir por qué» desaparece cuando llena `POR_QUE` |
| **6. Inercia del océano** | Ejecuta | Gráfica 4: las tres curvas terminan en +3 °C; recorren el 63 % del camino en ~1,1, ~5,3 y ~21 años con 10, 50 y 200 m | — |
| **7. Uso del suelo** | Elige dos cambios de uso del suelo de su provincia, con el área y su fuente | Dos líneas con ΔF local y ΔF global, y una tabla | Si no encuentra el área, deje 1000 y escriba «área supuesta» en la fuente |
| **8. Capítulo 1** | Escribe la tendencia de temperatura, su periodo (formato `1981–2024`) y su fuente | Tres líneas: su provincia, el global observado y el modelo | Escriba solo dos años de 4 cifras separados por un guion, sin otras palabras: `1981-2024` |
| **9. Guardar** | Ejecuta | Lista de archivos en su carpeta | — |
| **10. Preguntas** | Las responde en el borrador del capítulo 3 | — | — |

**Los avisos «⚠ Falta…»** no son errores de Python: le recuerdan un dato o una fuente que todavía no escribió. El cuaderno sigue funcionando, pero el capítulo no se puede calificar sin ese dato.

## 3. Cómo leer cada salida

### 3.1 Registro de simulaciones (`IA3_01_registro_simulaciones_<provincia>.csv`)

**Qué muestra:** una fila por experimento con lo que cambió (CO₂, albedo, sensibilidad) y lo que resultó (forzamiento, temperatura de equilibrio, años al 63 %).
**Cómo se lee una fila:** «En E2, con 560 ppm, el forzamiento es 3,71 W/m² y la Tierra llega a 17,00 °C, 3,00 °C más que el preindustrial; recorre el 63 % de ese cambio en 5,3 años».
**Para qué sirve:** es la **evidencia de la TAC** (simulación digital). Va completo en el anexo del capítulo 3.

### 3.2 Gráficas 1 y 2 (CO₂, retroalimentaciones y albedo)

**Qué muestran:** el panel A muestra la temperatura año a año (la línea punteada es el equilibrio al que tiende); el panel B, el desequilibrio de energía N, que empieza grande y baja a cero.
**Cómo se leen:** compare **dónde termina** cada curva (el equilibrio, que depende del forzamiento y de las retroalimentaciones) y **qué tan rápido llega** (depende del océano y de las retroalimentaciones).
**Error frecuente:** decir que «las retroalimentaciones aumentan el forzamiento». No: el forzamiento es el mismo (3,71 W/m²) en E2, E3, E4 y E5. Las retroalimentaciones cambian **cuánto se calienta la Tierra por cada W/m²**.

### 3.3 Gráfica 4 (inercia del océano)

**Qué muestra:** el mismo cambio de CO₂ con 10, 50 y 200 m de océano.
**Cómo se lee:** todas llegan a +3 °C; la profundidad solo cambia el tiempo que tardan.
**Error frecuente:** pensar que más océano «absorbe» el calentamiento y lo evita. Solo lo **retrasa**.

### 3.4 Uso del suelo (sección 7)

**Qué muestra:** cuánta energía extra (o menos) recibe el suelo de un área cuando cambia su cobertura, y cuánto representa eso repartido en todo el planeta.
**Cómo se calcula:** ΔF local = −187 × (albedo después − albedo antes). El signo menos está porque, si el albedo **sube**, se refleja más luz y el suelo recibe **menos** energía.
**Error frecuente:** concluir que «deforestar enfría» porque el pasto refleja más que el bosque. El albedo es solo uno de tres efectos; el bosque tropical también enfría al evaporar agua y guarda carbono. En total, la deforestación tropical calienta (Bonan, 2008). El modelo no tiene esos procesos, y eso se escribe como limitación.

### 3.5 Comparación con el capítulo 1 (sección 8)

**Qué muestra:** tres números que **no deben coincidir**: la tendencia de su provincia (pocas décadas, un lugar), el calentamiento global observado (desde 1850, todo el planeta) y el modelo (equilibrio, solo CO₂).
**Cómo se lee:** el modelo da más (1,82 °C) que el calentamiento observado de largo plazo (+1,34 a +1,41 °C; WMO, 2025). La razón principal es que 1,82 °C es el **equilibrio** y la Tierra real todavía no llega a él: el océano profundo sigue absorbiendo calor. Además, el modelo solo tiene CO₂, mientras que en la realidad los aerosoles enfrían y otros gases (metano, óxido nitroso) calientan. Su provincia se compara con el ritmo mundial reciente (≈ 0,2 °C por década desde 1980; IPCC AR6).

## 4. Qué entregar en el capítulo 3 (sección 1)

1. La ecuación del modelo con la explicación de cada término (puede copiar la tabla de la sección 3 del cuaderno, con sus palabras).
2. Las respuestas de la sección 10 del cuaderno, **con números**.
3. Las gráficas 1, 2 y la tabla de uso del suelo, numeradas y con su fuente («Elaboración propia con el modelo de balance de energía IA3_01»).
4. En el anexo: el registro de simulaciones completo.

**Cómo se ve una respuesta que sirve:**

| Débil (no demuestra que simuló) | Buena |
|---|---|
| «Las retroalimentaciones aumentan el calentamiento.» | «Duplicar el CO₂ produce 3,71 W/m². Con la sensibilidad central llega a +3,00 °C (E2); sin retroalimentaciones, a +1,11 °C (E3). Las retroalimentaciones multiplican por 2,7 el efecto directo del CO₂.» |
| «El océano retrasa el calentamiento.» | «Con 50 m de océano, el 63 % del cambio llega en 5,3 años; con 200 m, en 21,1. La profundidad no cambia el +3 °C final, solo cuánto tarda (gráfica 4).» |

## 5. Si no hay internet o no hay energía

| Situación | Qué hacer | Qué entrega igual |
|---|---|---|
| Hay energía pero no internet | Abra `balance_energia.html` (ya descargado). **Sección 3:** léala en el anexo B de esta guía (los −18,6 °C y 14 °C están ahí). **Sección 4:** pulse **E0** a **E8**; en cada uno, **Simular**, escriba una observación y **Agregar al registro** (los botones ya ponen océano = 50 m y 100 años). **Sección 5:** su experimento propio, con su nombre (P1). **Sección 6:** cargue E2 y simule con 10, 50 y 200 m de océano; anote los «Años al 63 %». **Sección 8:** haga la comparación con los números del anexo. Descargue el CSV cada 2 o 3 experimentos y las gráficas (PNG) de las que use. Las gráficas del simulador no son idénticas a las del cuaderno: muestran su simulación (en azul) y hasta 5 anteriores (en gris). Para la sección 7, haga el cálculo del uso del suelo con calculadora (fórmula de la sección 3.4). | El mismo registro (renombre el CSV como `IA3_01_registro_simulaciones_<provincia>.csv`) y gráficas equivalentes. Súbalos a `CC_Ambiental/practica-3/<provincia>/` cuando vuelva la conexión |
| No hay energía | Use la hoja impresa [`resultados_precalculados.pdf`](../../comun/simulador/resultados_precalculados.pdf) y esta guía impresa: copie la tabla como su registro, lea las gráficas y haga los cálculos a mano. Para su experimento propio use la aproximación ΔT ≈ ECS × ΔF / 3,71 (explicada en la hoja) | El registro copiado a mano y las respuestas. Cuando vuelva la energía, compruebe sus números con el simulador |
| Solo tiene celular | El simulador funciona en el navegador del celular (gire la pantalla para ver las gráficas) | Igual que con computadora |

En el simulador, los botones **E0** a **E8** cargan exactamente los mismos experimentos del cuaderno. Escriba en «Observación» una frase sobre lo que notó antes de pulsar «Agregar al registro».

**Para el docente:** distribuya `balance_energia.html` y `resultados_precalculados.pdf` por el aula virtual o por WhatsApp antes de la clase, porque en la vista de GitHub del celular el botón de descarga no siempre aparece.

## Anexo A. Preguntas de la práctica (las mismas del cuaderno)

Sirven para trabajar sin computadora. Respóndalas en su cuaderno de notas con los números del registro o de la hoja de resultados ya calculados.

### A.1 Gráfica 1: CO₂ y retroalimentaciones

1. El forzamiento es **el mismo** en las cuatro curvas (3,71 W/m²). ¿Por qué entonces terminan en temperaturas distintas? (Pista: la única diferencia es $\lambda_r$.)
2. Divida el ΔT de E2 entre el de E3. Ese número dice cuántas veces **amplifican** las retroalimentaciones el efecto directo del CO₂.
3. Mire el panel B: ¿cuál curva tarda más en llegar a N = 0? ¿Por qué un clima más sensible también responde más lento? (Pista: con retroalimentaciones fuertes, la Tierra pierde **menos** energía neta por cada grado que sube, así que N baja más despacio. Una cuenta aproximada: tiempo de respuesta ≈ C × ECS / 3,71. Con 50 m y ECS = 3 °C: 2,09 × 10⁸ × 3 / 3,71 = 1,69 × 10⁸ s ≈ 5,4 años; la tabla da 5,3.)
4. La diferencia entre E4 (2,5 °C) y E5 (4 °C) es **incertidumbre de modelo**: los GCM de CMIP6 difieren entre sí sobre todo por las nubes. La verá otra vez en el paso 3, al comparar modelos.

### A.2 Gráfica 2: albedo

1. Un cambio de solo **0,01** en el albedo de todo el planeta produce un forzamiento de 340,25 × 0,01 = **3,4 W/m²**. Compárelo con el de duplicar el CO₂ (3,71 W/m²).
2. ¿Por qué el enfriamiento de E6 (−3,0 °C) no es exactamente igual al calentamiento de E7 (+2,8 °C)? (Pista: la emisión depende de **T⁴**, no de T.)
3. Ojo: es el albedo de **todo el planeta**. Un cambio en una provincia es una fracción minúscula de la superficie de la Tierra; lo calculará en la sección 7.

### A.3 Sección 7

1. El efecto de su provincia sobre la **temperatura del planeta** por albedo es despreciable, pero el efecto **local** es de decenas de W/m². El cambio de uso del suelo es sobre todo un problema de **clima local**. Cuidado al comparar con el CO₂ (2,2 W/m²): ese valor está repartido en todo el planeta y medido en el tope de la atmósfera, mientras que el ΔF local es solo sobre el área que cambió y en el suelo. Compárelos solo en **orden de magnitud**.
2. **Cuidado con la conclusión «deforestar enfría».** El albedo es solo una parte. En el trópico, el bosque también enfría al **evaporar agua** (evapotranspiración) y guarda **carbono**. Al talarlo se pierde ese enfriamiento y se emite CO₂: en el balance total, la deforestación tropical **calienta** (Bonan, 2008, *Science* 320:1444). Este modelo no tiene evaporación ni ciclo del carbono, así que **no puede** mostrarlo.
3. Esto es un ejemplo de lo que se discutió en la sesión 3.1: un modelo simple responde bien unas preguntas y mal otras. Saber cuáles es parte de evaluarlo.

### A.4 Preguntas para el capítulo 3 (sección 10 del cuaderno)

Responda con **números** de sus resultados. Una respuesta sin número no demuestra que hizo la simulación.

1. **El modelo.** Explique con sus palabras cada término de la ecuación y qué representa el equilibrio. ¿Por qué sin efecto invernadero la Tierra estaría a unos −18 °C?
2. **El CO₂.** ¿Cuánto calienta duplicar el CO₂ (E2) y cuánto de ese calentamiento se debe a las retroalimentaciones (compare con E3)?
3. **La incertidumbre.** ¿Qué rango de calentamiento dan E4 y E5? ¿Qué parte del sistema climático explica ese rango y por qué los GCM no se ponen de acuerdo?
4. **El albedo.** Compare el forzamiento de ±0,01 de albedo planetario con el de duplicar el CO₂. Luego, con los dos cambios de uso del suelo de su provincia, explique por qué el efecto es grande en lo local y despreciable en lo global.
5. **Lo que el modelo no ve.** ¿Por qué no se puede concluir con este modelo que la deforestación de su provincia «enfría»? Nombre dos procesos que faltan.
6. **La inercia y el CO₂ cuádruple.** Con la gráfica 4, explique por qué la temperatura sigue subiendo después de que la concentración de CO₂ deja de cambiar. Con E8, explique por qué cuadruplicar el CO₂ no cuadruplica el calentamiento.
7. **Contraste con el capítulo 1.** ¿Su provincia se calentó más rápido o más lento que el promedio mundial reciente? ¿Por qué el modelo de una caja no puede responder esa pregunta y qué tipo de modelo sí podría?
8. **Su experimento propio.** ¿Qué quiso probar y qué encontró?

**Para el informe:** la ecuación con sus términos, el registro de simulaciones (anexo de evidencia de la TAC), las gráficas 1, 2 y la tabla de uso del suelo, y la comparación con el capítulo 1.

## Anexo B. La ecuación del modelo y sus términos

Toda la Tierra se trata como **un solo punto** con una temperatura **T**. Cada año, T cambia según la diferencia entre la energía que **entra** y la que **sale**:

$$C\,\frac{\Delta T}{\Delta t} = \underbrace{\frac{S_0}{4}(1-\alpha)}_{\text{entra: Sol absorbido}} \; - \; \underbrace{\varepsilon\,\sigma\,T^4}_{\text{sale: emisión al espacio}} \; + \; \underbrace{\Delta F_{CO_2}}_{\text{forzamiento}} \; + \; \underbrace{\lambda_r\,(T-T_0)}_{\text{retroalimentaciones}}$$

| Símbolo | Qué es | Valor en el modelo | De dónde sale |
|---|---|---|---|
| $S_0$ | Energía del Sol que llega al tope de la atmósfera | 1361 W/m² | Medición satelital (Kopp y Lean, 2011) |
| $S_0/4$ | La misma energía repartida en toda la esfera (la Tierra intercepta un círculo pero tiene superficie de esfera: 4 veces más área) | 340,25 W/m² | Geometría |
| $\alpha$ | Albedo planetario: fracción de la luz que se refleja | 0,30 | Medición satelital |
| $\sigma$ | Constante de Stefan-Boltzmann | 5,67 × 10⁻⁸ W/(m²·K⁴) | Física |
| $\varepsilon$ | Emisividad efectiva: qué fracción de la emisión de la superficie escapa al espacio. Resume el **efecto invernadero natural** | 0,618 | Se ajusta para que el clima preindustrial esté a 14 °C |
| $\Delta F_{CO_2}$ | **Forzamiento radiativo** del CO₂: cuánta energía extra (W por m²) recibe la Tierra porque cambió algo externo al clima, **antes** de que la temperatura reaccione. ΔF = 5,35 × ln(CO₂ / 280) | 0 W/m² con 280 ppm; 3,71 W/m² con 560 ppm | Myhre et al. (1998) |
| $\lambda_r$ | Retroalimentaciones (vapor de agua, nubes, hielo): energía extra que retiene el propio calentamiento | Depende de la sensibilidad elegida | Se ajusta para que 2×CO₂ dé 2,5, 3 o 4 °C (rango del IPCC AR6) |
| $C$ | Capacidad calorífica: cuánta energía hace falta para calentar 1 °C la capa superior del océano | 2,09 × 10⁸ J/(m²·K) con 50 m | 1000 kg/m³ × 4186 J/(kg·K) × 50 m |
| $T_0$ | Temperatura media preindustrial | 14 °C = 287,15 K | Valor de referencia |

**Otros términos que se usan en esta práctica:**
- **Equilibrio:** entra lo mismo que sale ($\Delta T / \Delta t = 0$); la temperatura ya no cambia.
- **ln:** logaritmo natural (tecla «ln» de la calculadora). Con él, **cada duplicación** del CO₂ añade el mismo forzamiento: 280 → 560 ppm da 3,71 W/m², y 560 → 1120 ppm da otros 3,71 W/m².
- **Respuesta de Planck:** una Tierra más caliente emite más energía al espacio ($\sigma T^4$). Es el freno natural del calentamiento. «Solo Planck» quiere decir que no hay ningún otro proceso que lo amplifique.
- **Retroalimentación:** un proceso que el propio calentamiento activa y que lo aumenta o lo reduce. Ejemplo: el aire más caliente tiene más vapor de agua, que es un gas de efecto invernadero, y eso calienta más.
- **Sensibilidad climática de equilibrio (ECS):** cuánto sube la temperatura, ya en equilibrio, si se duplica el CO₂. El IPCC (AR6) da 3 °C como mejor estimación y 2,5–4 °C como rango probable.
- **K (kelvin):** T(K) = T(°C) + 273,15. La ley de Stefan-Boltzmann ($T^4$) exige kelvin.
- **W/m²:** vatios por metro cuadrado: energía por segundo sobre cada m² de la Tierra. **ppm:** partes por millón; 423 ppm = 423 moléculas de CO₂ por cada millón de moléculas de aire.

Sin efecto invernadero (ε = 1): T = (238,2 / 5,67 × 10⁻⁸)^(1/4) = 254,6 K = −18,6 °C. Con el efecto invernadero natural (ε = 0,618): T = 287,15 K = 14,00 °C.
