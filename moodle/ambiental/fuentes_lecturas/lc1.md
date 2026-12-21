# Lectura complementaria 1 — El sistema climático y el dato: estación, reanálisis, climatología y anomalía en la Costa ecuatoriana

**Oct, 2026 · \@CristianPaliz**

Todo el proyecto de este semestre se apoya en una pregunta sencilla: ¿cómo es el clima de su provincia y cuánto se aparta un año cualquiera de lo normal? Para responderla hay que saber qué es el clima, de dónde salen los datos y cómo se calculan dos números que usará en todas las prácticas: la climatología y la anomalía. La lectura termina con el clima de la Costa, explicado con datos reales de Manabí. Código CCA-LC-01 · versión 1.0 · © 2026 Cristian Omar Paliz Acosta, ESPAM MFL.

## Datos de la actividad

| Aspecto | Detalle |
|---|---|
| Asignatura | Cambio Climático, Ingeniería Ambiental (sexto nivel) |
| Unidad y semana | Unidad I, semana 1 (6 de octubre de 2026): sistema climático y datos climáticos |
| Tipo de recurso | Lectura complementaria elaborada por el docente. Acompaña a la presentación didáctica de la semana 1 y prepara el paso 1 de la Práctica 1 |
| Tiempo estimado | 45 minutos de lectura y 30 minutos de cuestionario |
| Modalidad | Individual. Es autosuficiente: no hace falta internet |
| Materiales | Esta lectura, una calculadora o el celular y papel |
| Entrega | El cuestionario del final, en la fecha que indique el docente |

Al terminar la lectura, usted podrá:

1.  Distinguir tiempo atmosférico y clima, y explicar por qué el clima se describe con 20 o 30 años de datos.
2.  Nombrar los cinco componentes del sistema climático y dar un ejemplo de cómo interactúan en la Costa.
3.  Comparar una estación meteorológica con un reanálisis como ERA5: qué mide cada uno, qué ventajas tiene y qué errores puede traer.
4.  Calcular una climatología mensual y una anomalía, en grados para la temperatura y en porcentaje para la lluvia.
5.  Explicar por qué la Costa tiene una época lluviosa y una seca, y por qué El Niño la cambia tanto.

## 1. Tiempo y clima: el humor y el carácter

El **tiempo atmosférico** es lo que pasa hoy: si llueve en Portoviejo esta tarde o si mañana hará 32 °C en Manta. El **clima** es el comportamiento habitual de ese tiempo en un lugar: cuánto llueve normalmente en febrero, qué tan caluroso suele ser agosto y cuánto varía de un año a otro.

Una analogía ayuda: el tiempo es el **humor** de una persona y el clima es su **carácter**. Un día de mal humor no cambia el carácter; para conocer el carácter hay que observar a la persona durante mucho tiempo. Por eso el IPCC define el clima como la descripción estadística del tiempo, en términos de la media y la variabilidad, durante un periodo largo; el periodo clásico es de **30 años** (IPCC, 2021, glosario).

Dos periodos de referencia aparecerán en el curso:

-   **1991–2020**, la normal climatológica vigente de la Organización Meteorológica Mundial (OMM, 2017). Es la que usan los servicios meteorológicos, como el INAMHI, para decir si un mes fue «normal».
-   **1995–2014**, el periodo de referencia del Sexto Informe del IPCC (AR6) para comparar el clima reciente con las proyecciones. Es el que usará en todas las prácticas, porque así sus resultados se pueden comparar con los del IPCC y con los modelos CMIP6 de la Unidad III.

> **Para pensar.** Un estudiante dice: «Este febrero llovió muy poco en mi cantón; el clima está cambiando». ¿Qué le falta a ese razonamiento?

## 2. El sistema climático: una orquesta de cinco secciones

El clima no lo decide solo la atmósfera. El **sistema climático** tiene cinco componentes que intercambian energía, agua y carbono (IPCC, 2021, glosario):

| Componente | Qué incluye | Un ejemplo en la Costa |
|---|---|---|
| Atmósfera | El aire, sus nubes y sus gases | Las nubes de la época lluviosa que llegan con la zona de convergencia intertropical |
| Hidrosfera | Océanos, ríos, lagos y agua subterránea | El mar frente a Manabí, que se calienta con El Niño y se enfría con la corriente de Humboldt |
| Criosfera | Hielo y nieve | Los glaciares de los Andes, que alimentan ríos de la Sierra (lejos de la Costa, pero parte del mismo sistema) |
| Litosfera (superficie terrestre) | Suelos, relieve y rocas | La cordillera costera, que obliga al aire húmedo a subir y llover en sus laderas |
| Biosfera | Seres vivos, incluidos los humanos | Los manglares y el bosque seco, que intercambian agua y carbono con la atmósfera |

Tabla 1. Los cinco componentes del sistema climático.

Como en una **orquesta**, ninguna sección suena sola: el motor es la energía del Sol, y la «música» que oímos en un lugar (su clima) resulta de cómo se combinan todas. Cuando el mar del Pacífico oriental se calienta (hidrosfera), el aire sobre él se vuelve más húmedo e inestable (atmósfera), llueve sobre los suelos de la Costa (litosfera) y cambian los cultivos y los ecosistemas (biosfera). Eso es, en pocas palabras, El Niño.

## 3. De dónde sale el dato: la estación y el reanálisis

### La estación meteorológica

Una estación mide en un punto: la temperatura del aire con un termómetro dentro de un abrigo ventilado, a una altura de entre 1,25 y 2 m sobre el suelo, y la lluvia con un pluviómetro que recoge el agua que cae en una boca de área conocida (OMM, 2018). En el Ecuador, la red oficial es la del **INAMHI**.

**Ventaja:** es la medida directa, la que «vio» lo que pasó en ese lugar. **Limitaciones:** representa un punto y no una provincia; tiene huecos (meses sin dato por fallas o falta de personal); y puede cambiar de sitio, de instrumento o de entorno (una ciudad que crece alrededor), lo que crea saltos que no son climáticos.

### El reanálisis ERA5

Un **reanálisis** combina un modelo del tiempo con millones de observaciones (estaciones, globos sonda, barcos, aviones y satélites) para reconstruir el estado de la atmósfera hora por hora en una malla regular. A ese proceso se le llama **asimilación de datos**. ERA5, del Centro Europeo de Pronósticos a Medio Plazo, tiene celdas de 0,25° (unos 28 km en el ecuador) y datos horarios desde 1940 (Hersbach et al., 2020; Soci et al., 2024).

Analogía: el reanálisis es como la **aplicación de navegación de su celular** (GPS más mapa). La aplicación no ve la calle; combina un mapa (el modelo) con las señales que recibe (las observaciones) y le da su posición aunque una señal falle. Si en una zona hay pocas señales, la posición es menos precisa.

**Ventaja:** no tiene huecos, cubre toda la provincia y es igual para todo el mundo. **Limitaciones:** la lluvia de ERA5 la produce el modelo, guiado por las observaciones de otras variables; por eso puede equivocarse donde el relieve es complejo o donde hay pocas estaciones, como en buena parte de la Costa. La temperatura suele ser más confiable que la lluvia.

| | Estación | Reanálisis ERA5 |
|---|---|---|
| Qué representa | Un punto | Una celda de unos 28 km |
| Huecos | Frecuentes | Ninguno |
| Lluvia | Medida directa | Calculada por el modelo |
| Cambios de sitio o instrumento | Posibles saltos | No, pero sí cambios en las observaciones que asimila |
| Uso en el curso | Contraste y validación local (Práctica 1, paso 2) | Climatología de la provincia (Práctica 1, paso 1) |

Tabla 2. Dos fuentes, dos fortalezas. Lo correcto es usarlas juntas.

> **Para pensar.** Si la estación de su cantón registra 20 % más lluvia anual que la celda de ERA5 que la contiene, ¿quién tiene razón? Piense en qué representa cada número antes de responder.

## 4. Climatología y anomalía: lo normal y la sorpresa

La **climatología** de un mes es el promedio de ese mes calendario en el periodo de referencia. Por ejemplo, la climatología de marzo en 1995–2014 es el promedio de los 20 meses de marzo de esos años:

> Climatología de marzo = (marzo 1995 + marzo 1996 + … + marzo 2014) / 20

La **anomalía** dice cuánto se aparta un mes concreto de su climatología. Para la temperatura se usa la diferencia; para la lluvia, el porcentaje, porque 50 mm de más no significan lo mismo en febrero (mes muy lluvioso) que en agosto (mes seco):

> Anomalía de temperatura = valor del mes − climatología del mes (en °C)
>
> Anomalía de lluvia = (valor del mes / climatología del mes − 1) × 100 (en %)

La figura 1 muestra la climatología de Manabí calculada con ERA5. Son los mismos números que obtendrá en el paso 1 de la Práctica 1 si su provincia es Manabí.

![Figura 1. Climatología mensual de Manabí, 1995–2014: lluvia (barras) y temperatura media (línea). Elaboración propia con ERA5 (Hersbach et al., 2020) promediado sobre la provincia, repositorio del curso.](lc1_climatologia.png){width="6in"}

**Ejemplo resuelto (datos reales de ERA5, promedio de Manabí).** En marzo de 1998, en pleno El Niño 1997–98, llovieron 569 mm y la temperatura media fue de 25,77 °C. La climatología de marzo (1995–2014) es de 288,5 mm y 25,15 °C.

1.  Anomalía de temperatura: 25,77 − 25,15 = **+0,62 °C**.
2.  Anomalía de lluvia: (569 / 288,5 − 1) × 100 = (1,97 − 1) × 100 = **+97 %**. Llovió casi el doble de lo normal.

Un detalle que no debe olvidar: el periodo de referencia (1995–2014) **incluye** los años 1997 y 1998. Eso sube un poco la climatología. El periodo 1991–2020 también incluye 1997 y 1998, pero entre 30 años pesan menos, y los valores cambiarían algo. Por eso, en el capítulo 1 siempre debe decir contra qué periodo calculó sus anomalías.

La figura 2 muestra la anomalía de la lluvia de cada año. Los tres años más lluviosos coinciden con El Niño fuerte: 1983 (+120 %), 1997 (+91 %) y 1998 (+89 %). Note también que 31 de los 44 años quedan **bajo** la climatología de 1995–2014: unos pocos años muy lluviosos suben el promedio, y por eso el año «típico» llueve menos que el promedio de referencia.

![Figura 2. Anomalía de la lluvia anual de Manabí frente a 1995–2014, de 1981 a 2024. Elaboración propia con ERA5, repositorio del curso.](lc1_anomalias.png){width="6in"}

> **Para pensar.** En 1998 la lluvia anual fue de 2922 mm (+89 %), pero la temperatura media del año apenas se apartó 0,2 °C de la climatología. ¿Por qué un mismo fenómeno puede cambiar tanto la lluvia y tan poco la temperatura del año?

## 5. El clima de la Costa ecuatoriana

### Dos épocas, no cuatro estaciones

En la Costa no hay primavera ni otoño: hay una **época lluviosa**, de diciembre a mayo, y una **época seca**, de junio a noviembre. En Manabí, diciembre a mayo reúnen el **83 %** de la lluvia del año (figura 1). Dos piezas del sistema climático explican ese ritmo:

1.  **La zona de convergencia intertropical (ZCIT).** Es una franja de nubes y lluvias donde se encuentran los vientos alisios de ambos hemisferios. Sigue al Sol con algunas semanas de retraso: entre enero y abril alcanza su posición más al sur, cerca del ecuador, y trae las lluvias más fuertes; de junio a noviembre se mantiene al norte.
2.  **El mar y la corriente de Humboldt.** De junio a noviembre los alisios del sureste se refuerzan, y la corriente de Humboldt y el afloramiento de aguas profundas traen agua fría. El mar frío enfría el aire de abajo, lo estabiliza y dificulta que se formen nubes de lluvia: dominan el cielo gris y la garúa, una llovizna fina que casi no suma milímetros. Desde diciembre los alisios se debilitan, llega agua más cálida del norte y el mar se calienta; el aire se vuelve inestable y empiezan las lluvias.

### Del norte húmedo al suroeste seco

La lluvia de la Costa disminuye de norte a sur y de la cordillera hacia el mar. Esmeraldas, más cerca de la ZCIT y de aguas más cálidas, es húmeda casi todo el año; la península de Santa Elena, bajo la influencia del agua fría, es de las zonas más secas del país. Dentro de Manabí, ERA5 muestra celdas de unos 660 mm por año junto al mar, cerca de Manta, y de casi 2900 mm al pie de la cordillera: más de cuatro veces de diferencia dentro de la misma provincia. Por eso, al describir el clima de su provincia, el promedio provincial no basta: hay que mirar cómo cambia dentro de ella.

### El Niño: el mar caliente cambia las reglas

Durante **El Niño**, el agua frente a la costa se calienta varios grados. El mar caliente evapora más agua y calienta el aire desde abajo; el aire sube con facilidad y llueve mucho más, incluso en meses que normalmente son secos. En noviembre de 1997, Manabí recibió 394 mm, unas siete veces su climatología de noviembre (56 mm). El más reciente, un El Niño costero, empezó en marzo de 2023 y se extendió a todo el Pacífico hasta inicios de 2024. Con **La Niña** ocurre lo contrario: el mar se enfría más de lo normal y suele llover menos.

El Niño es **variabilidad natural**: va y viene cada dos a siete años. No es, por sí mismo, cambio climático. La Unidad I le enseñará a separar las dos cosas: una tendencia de largo plazo frente a las subidas y bajadas de un año a otro.

| Concepto | Pregunta que responde | Unidad del resultado |
|---|---|---|
| Climatología | ¿Qué es lo normal en este mes? | mm o °C |
| Anomalía | ¿Cuánto se apartó este mes de lo normal? | % (lluvia) o °C (temperatura) |
| Variabilidad (El Niño, La Niña) | ¿Por qué unos años se apartan tanto? | Años o meses afectados |
| Tendencia | ¿Lo normal está cambiando? | °C o % por década |

Tabla 3. Cuatro conceptos que se confunden con frecuencia.

## 6. Vínculo con su práctica

| Tema de la lectura | Dónde lo usa |
|---|---|
| Periodo de referencia 1995–2014 (sección 1) | Toda la Práctica 1 y las Unidades III y IV |
| Estación y reanálisis (sección 3) | Práctica 1, paso 2 (`IA1_02`): contraste estación–reanálisis |
| Climatología y anomalía (sección 4) | Práctica 1, paso 1 (`IA1_01`): climatología de su provincia con ERA5 |
| Épocas, gradientes y El Niño (sección 5) | Práctica 1, paso 3 (`IA1_03`), y capítulo 1, sección de diagnóstico |

## Cuestionario

Responda primero sin volver a la lectura; luego revísela y corrija en otro color. Entregue ambas versiones: así se ve qué aprendió al repasar.

1.  Explique con la analogía del humor y el carácter la diferencia entre tiempo y clima.
2.  ¿Por qué el curso usa 1995–2014 como periodo de referencia y no 1991–2020?
3.  Nombre los cinco componentes del sistema climático y describa, con un ejemplo de la Costa, cómo interactúan dos de ellos.
4.  ¿Cuál de estas afirmaciones sobre ERA5 es correcta?
    a.  Es una red de estaciones del INAMHI.
    b.  Combina un modelo con observaciones y no tiene huecos.
    c.  Su lluvia es tan exacta como la de un pluviómetro.
    d.  Solo tiene datos desde 1995.
5.  Dé dos razones por las que la lluvia anual de una estación puede diferir de la de la celda de ERA5 que la contiene.
6.  En febrero de 2024, Manabí recibió 459 mm según ERA5. La climatología de febrero es de 323,3 mm. Calcule la anomalía en porcentaje.
7.  En agosto de 2023 la temperatura media de Manabí fue de 26,24 °C y la climatología de agosto es de 23,43 °C. Calcule la anomalía. ¿Coincide con un año de El Niño?
8.  ¿Por qué la anomalía de lluvia se expresa en porcentaje y la de temperatura en grados?
9.  Explique por qué en la Costa llueve de diciembre a mayo y casi nada de junio a noviembre. Use la ZCIT y la corriente de Humboldt.
10. **Pregunta sobre su provincia.** Sin calcular nada todavía: a) ¿en qué meses espera la época lluviosa?; b) ¿dónde cree que llueve más dentro de su provincia y por qué?; c) ¿qué año de El Niño recuerda su familia y qué pasó? Al terminar el paso 1 de la Práctica 1, compare estas respuestas con sus resultados.

## Para profundizar

-   IPCC (2021), Anexo VII, glosario del AR6 GTI: definiciones de clima, sistema climático, reanálisis y anomalía.
-   OMM (2017), *Guidelines on the calculation of climate normals*, capítulos 1 y 2: por qué 30 años y cómo se calcula una normal.
-   Hersbach et al. (2020), secciones 1 y 2: cómo se construye ERA5.

## Referencias

-   Hersbach, H., et al. (2020). The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, 146(730), 1999–2049. https://doi.org/10.1002/qj.3803
-   IPCC (2021). Annex VII: Glossary. En *Climate Change 2021: The Physical Science Basis. Contribution of Working Group I to the Sixth Assessment Report*. Cambridge University Press, pp. 2215–2256. https://doi.org/10.1017/9781009157896.022
-   Soci, C., et al. (2024). The ERA5 global reanalysis from 1940 to 2022. *Quarterly Journal of the Royal Meteorological Society*, 150(764), 4014–4048. https://doi.org/10.1002/qj.4803
-   OMM (2017). *WMO Guidelines on the Calculation of Climate Normals* (WMO-No. 1203). Organización Meteorológica Mundial.
-   OMM (2018). *Guide to Instruments and Methods of Observation*, Volume I (WMO-No. 8). Organización Meteorológica Mundial.
