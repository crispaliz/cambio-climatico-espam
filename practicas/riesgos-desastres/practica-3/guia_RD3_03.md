# Guía del equipo — RD3_03 · Downscaling y corrección de sesgo en los extremos de lluvia

**Cambio Climático · Ingeniería en Riesgos de Desastres · ESPAM MFL** · Guía CC-IRD-P3-03-G · Versión 1.0 · diciembre de 2026

| | |
|---|---|
| Salidas ya corridas | **Una por provincia, en [`RD3_03_salidas`](RD3_03_salidas/README.md)**: se leen en el navegador, sin ejecutar nada. Con ellas se hace el trabajo |
| Cuaderno | [`RD3_03_downscaling_sesgo`](https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_03_downscaling_sesgo.ipynb) (versión 1.0), por si necesitan ejecutarlo con otros modelos |
| Paso de la práctica | **Paso 4**: downscaling y corrección de sesgo en el Rx1day y el R95p |
| Pregunta que responde | ¿Cuánto se acerca cada versión del clima a los extremos observados, qué gana y qué arriesga cada método y cuál conviene para diseñar medidas? |
| Necesitan | Su provincia de siempre; los modelos que eligieron en la sección 3.6 (`RD3_02`); la amenaza prioritaria del capítulo 2; una calculadora |
| Va al capítulo 3 | **Sección 4** (4.1, 4.2 y 4.3) y la base de la **5.1** (decisión final) y la **5.2** (limitaciones). Es el criterio 3 de la [guía sumativa](guia_sumativa.md) |
| Nivel | No se programa. El trabajo es **leer e interpretar**: cada frase lleva un número, dice con qué observación se compara y en qué años |

**Cómo usar esta guía.** La sección 2 explica cinco ideas con un ejemplo cotidiano cada una. La sección 3 dice qué hay en cada parte de la salida. La sección 4 enseña a leer cada tabla y cada figura, con el ejemplo resuelto y el error frecuente. La sección 5 dice cómo escribir 4.1, 4.2, 4.3 y 5.1. Los ejemplos son de **Santa Elena**, que no tiene ningún equipo (salida del curso, con los modelos MRI-ESM2-0, CESM2 y MPI-ESM1-2-HR: la alternativa B del ejemplo resuelto de la [guía de RD3_02](guia_RD3_02.md)). **Sus números serán otros**: usen los ejemplos para ver la forma, no para copiar.

## 1. Antes de empezar

- [ ] Abran la [salida de su provincia](RD3_03_salidas/README.md). Si GitHub no la muestra, recarguen la página o ábranla en Colab (la dirección está en ese mismo índice).
- [ ] Vayan a la **sección 4.1 de la salida** y comparen los tres modelos con los de su sección 3.6. La salida usa los tres primeros de la línea base **C1** de `RD3_02` (pesos 1, 1, 1, 1, 0). Si su equipo decidió con otros pesos (C2), es normal que algún modelo sea otro:

| Qué encuentran | Qué hacen |
|---|---|
| Son los mismos | Usen las filas «elegidos» |
| Son otros | **Camino A, sin ejecutar:** promedien sus tres modelos con la **tabla D** de la salida (sección 8), que trae los 12 modelos en cada versión. La cuenta está resuelta en la sección 4.6 de esta guía. **No copien las filas «elegidos»**: son de otros modelos. **Camino B:** ejecuten el cuaderno con sus modelos en `MODELOS_ELEGIDOS` (sección 3 de esta guía) |
| Eligieron «los 12» | Usen las filas «los 12» |

- [ ] Tengan a mano la amenaza prioritaria y las medidas del capítulo 2, y los meses en que ocurre.
- [ ] Repasen Rx1day, R95p y la advertencia de escala en el [glosario de la plantilla](capitulo-3_plantilla.md#glosario-y-fórmulas).

**Decimales:** Python escribe con punto (0.29) y esta guía con coma (0,29). En el capítulo, usen coma.

**Reparto (el de la plantilla).** Los dos leen toda la salida. El integrante 1 redacta la sección 4 y el integrante 2 la revisa: comprueba cada número en la salida. La hoja de trabajo (sección 5.1 de esta guía) la llenan juntos, y juntos deciden la 5.1 del capítulo.

## 2. Cinco ideas antes de leer

1. **Downscaling es acercar la lupa.** Un modelo global describe la provincia con celdas de unos 100 a 500 km. *Es como mirar la provincia en una foto de pocos píxeles.* Hay dos maneras de acercarla:
   - **Dinámica (CORDEX):** un modelo regional vuelve a calcular la física de la atmósfera con celdas de unos 50 km. Recibe en sus bordes lo que dice el modelo global.
   - **Estadística (corrección por cuantiles, NEX-GDDP):** se mide cuánto se equivoca el modelo frente a la observación y se corrige con una cuenta.
2. **Corregir por cuantiles es convertir notas por puesto.** *Un profesor generoso pone 9 al estudiante que quedó en el puesto 90 de 100; uno estricto pone 7 a ese mismo puesto. Para pasar de uno a otro, se cambia la nota del puesto 90 por la del puesto 90.* Aquí los «estudiantes» son los días, del más seco al más lluvioso. Así se corrigen por separado los días débiles y los aguaceros. Un solo factor, en cambio, trata igual a la llovizna y al aguacero. En inglés se llama *quantile mapping*.
3. **Se ajusta con unos años y se comprueba con otros.** La corrección se calcula con **1981–1994** y se prueba en **1995–2014**. *Es estudiar con un cuestionario y rendir con otro.* Por eso el error corregido no sale 0.
4. **La corrección copia a su referencia, con sus errores.** *Quien copia la tarea del compañero copia también lo que está mal.* ERA5 no es una medición y en muchas provincias da días extremos más fuertes que las estaciones. Hay que decir siempre **con qué** se corrigió y **contra qué** se compara.
5. **CORDEX vive en otro periodo.** Sus corridas están forzadas por modelos de **CMIP5** (la generación anterior) y su parte histórica termina en **2005**. Se compara con la observación de **1986–2005**, en una tabla aparte. El curso usa 11 corridas: 10 con el modelo regional RCA4 (Suecia) y 1 con REMO2009 (Alemania).

**Palabras que verán.** **Juez:** la observación contra la que se mide cada versión. **Error de +50 %:** el modelo da una vez y media lo observado; **−50 %:** la mitad. **Error típico:** el promedio de los errores de cada modelo sin signo; con errores de +40 % y −20 %, el error del promedio es +10 % y el error típico, 30 %. **Punto:** la diferencia entre dos porcentajes; de +20 % a +12 % hay 8 puntos. **Extremos en los meses correctos:** cuánto se parece el calendario de los días extremos del modelo al observado, de 0 a 100 (la cuenta está en 4.4). **Percentil 95:** el valor que solo superan 5 de cada 100 días con lluvia. **SAM-44:** el dominio de Sudamérica de CORDEX, con celdas de 0,44° (unos 50 km). **GMFD:** la observación con que la NASA ajustó NEX-GDDP (Universidad de Princeton). **Thiessen:** forma de promediar estaciones en la que cada una pesa según el área que le queda más cerca. **CHIRPS:** lluvia estimada con satélite y estaciones.

## 3. Qué hay en cada sección de la salida

| Sección | Qué hacen ustedes | Qué deben ver | Si algo no calza |
|---|---|---|---|
| **1 y 2.** Datos y entorno | Nada, si leen la salida ya corrida | Su provincia | — |
| **3. Índices y versiones** | Leen las dos tablas: son la base de 4.1 | Texto | — |
| **4. Los datos** | Anotan cuántas estaciones tiene su provincia | Tabla de tres filas: 12 modelos, 12 de NEX-GDDP y 11 corridas de CORDEX | Galápagos no tiene estaciones con serie completa (la corrección es con ERA5) ni CORDEX (el dominio no cubre las islas occidentales) |
| **4.1 Los modelos** | Comprueban si son los suyos | Tres nombres y de dónde salieron | Ver la tabla de la sección 1 de esta guía |
| **5. La observación** | Eligen a su juez y anotan cuánto difieren | Tabla de 3 o 4 observaciones y figura `g1` | ⚠ sobre ERA5: es un hallazgo |
| **6. Un día con la calculadora** | Repiten la cuenta del día B | Dos bloques de tres pasos y figura `g2` | Diferencias en el último decimal son de redondeo |
| **7. Antes y después** | Leen los 12 modelos | Tabla de 12 filas y figura `g3` | ⚠ «EMPEORA»: es un hallazgo, va en 4.3 |
| **7.1 Lo que no arregla** | Leen en qué meses caen los extremos | Dos tablas y figura `g4` | — |
| **7.2 El peso de 1983** | Ven si la corrección depende de un año | Tabla de tres filas y una o dos frases | ⚠: va en 5.2 |
| **8. Todas las versiones** | Copian los números a la hoja de trabajo | Tabla A (1995–2014), tabla B (1986–2005), tabla D (los 12 modelos uno por uno), figura `g5` y la lista de ganadoras | La ganadora cambia con el juez: es lo normal |
| **9. La estación** | Leen el resultado en un punto | Tabla C y figura `g6` | En Galápagos queda vacía |
| **10. Resumen** | Lo usan de lista de control | Entre cuatro y seis frases y una línea por modelo | — |

**Si necesitan ejecutarlo (camino B).** Abran el cuaderno en Colab; **Archivo › Guardar una copia en Drive**; llenen la sección 1 (nombres, provincia y modelos separados por comas, por ejemplo `MRI-ESM2-0, CESM2, MIROC6`); **Entorno de ejecución › Ejecutar todas**; acepten la conexión con Drive. Tarda unos dos minutos. Basta con que lo ejecute un integrante. Si antes ejecutaron `RD3_02` en ese mismo Drive y dejan vacío `MODELOS_ELEGIDOS`, el cuaderno toma los tres primeros del **último** criterio que ejecutaron: comprueben que sea el de su decisión.

## 4. Cómo leer cada salida

### 4.1 La observación, figura `g1` (sección 5) → 4.2 y 5.2

**Qué muestra:** el Rx1day y el R95p según ERA5, CORe, el promedio de las estaciones y un punto.

**Ejemplo (Santa Elena, 1995–2014):**

| Observación | Rx1day (mm) | R95p (mm/año) |
|---|---|---|
| ERA5 | 46 | 297 |
| CORe | 20 | 215 |
| Promedio de 21 estaciones | 28 | 111 |
| Un punto: General Ulpiano Páez | 15 | 34 |

**Cómo se lee:** «ERA5 da 1,7 veces el Rx1day y 2,7 veces el R95p de las estaciones. Para los extremos de Santa Elena usamos como juez las estaciones, porque parten de pluviómetros, y mostramos ERA5 como contraste».

**Cómo elegir a su juez:**

| Qué les salió | Qué conviene |
|---|---|
| Aviso ⚠: ERA5 da 1,5 veces o más que las estaciones en algún índice | Juez principal: las estaciones. No presenten el valor de ERA5 como el de la provincia |
| Aviso ⚠: ERA5 **se queda corto** (0,67 veces o menos) | Juez principal: las estaciones. Con ERA5, un modelo que se queda corto parecería bueno. Si su provincia tiene pocas estaciones, digan también la limitación de la fila «Pocas estaciones» |
| ERA5 y las estaciones se parecen | Cualquiera de los dos; digan cuál y muestren el otro |
| Pocas estaciones (Amazonía) | Las estaciones siguen siendo lo más cercano a una medición, pero representan pocos puntos: díganlo en 5.2 |
| No hay estaciones (Galápagos) | ERA5, con CORe como contraste. Es la primera limitación |

**Cuidado también con las estaciones.** Los días sin dato se rellenaron con estaciones vecinas y con satélite, y el archivo no distingue los medidos de los rellenados. Son la referencia más cercana a una medición que tenemos, no la verdad.
**Error frecuente:** escribir «el Rx1day observado es 28 mm» sin decir según quién.

### 4.2 Un día con la calculadora, figura `g2` (sección 6) → 4.1

**Ejemplo (Santa Elena, CanESM5, marzo, corregido con las estaciones):**
- **Día B, el más lluvioso:** el modelo da 126,1 mm. Supera su percentil 99,5 (120,6 mm); el de las estaciones es 40,2 mm. Razón = 40,2 ÷ 120,6 = 0,334 (con esos decimales da 0,333). Corregido = 126,1 × 0,334 = 42,1 mm.
- **Día A, lluvioso corriente:** el modelo da 46,2 mm, entre sus percentiles 89,5 (45,0 mm) y 90,5 (46,3 mm). En las estaciones esos puestos valen 12,4 y 13,3 mm. Corregido = 13,2 mm.

**Cómo se lee:** el día A se multiplicó por 0,29 y el B por 0,33: cada puesto tiene su corrección. En la figura, la flecha baja del modelo a la observación **sin cambiar de puesto**.
**Para 4.1 alcanza una frase:** «La corrección por cuantiles cambia cada día del modelo por el que ocupa el mismo puesto en \_\_\_, con los años 1981–1994».
**Si en su salida los dos multiplicadores se parecen,** ese modelo se equivoca casi igual en los días corrientes y en los extremos, y un solo factor habría bastado en ese mes. Si son distintos, el factor único fallaría. El modelo y el mes del ejemplo los eligió el curso porque la diferencia se ve bien; no tienen que ser los suyos.
**Error frecuente:** decir que «se resta el error». No se resta: se cambia por el del mismo puesto.

### 4.3 Antes y después, figura `g3` (sección 7) → 4.2 y 5.1

**Qué muestra:** los 12 modelos sin ajustar, con un factor por mes y por cuantiles.
**Ejemplo (Santa Elena; estaciones: Rx1day 28 mm):** «Sin ajustar, el Rx1day de los 12 modelos va de 24 a 152 mm; con un factor por mes, de 16 a 64; por cuantiles, de 34 a 60. Los cuantiles juntan a los modelos, pero en Santa Elena los dejan a todos **por encima** de las estaciones».
**Cómo se lee:** que se junten no los hace buenos: se los obligó. La calidad de un modelo se juzga con las columnas **sin ajustar**.
**Los modelos elegidos** llevan una ★ en la tabla y son las líneas azules de la figura. Si los suyos son otros, busquen sus filas.
**Si aparece «⚠ EMPEORA»:** ese modelo ya estaba cerca, o los años de cálculo fueron distintos de los de comprobación. Es un buen número para 4.3.
**Error frecuente:** «después de corregir, los 12 modelos son confiables».

### 4.4 Lo que la corrección no arregla, figura `g4` (sección 7.1) → 4.3

**Ejemplo (Santa Elena, ACCESS-CM2):** «Sin ajustar, el mes con más días extremos es septiembre; en las estaciones es marzo. Solo 34 de cada 100 días extremos caen en los meses correctos. Corregido con una sola curva para el año, el R95p baja de 543 a 135 mm (estaciones: 111 mm), pero el mes pasa a ser julio y siguen siendo solo 33 de cada 100. Con una curva por mes sube a 77 de cada 100, porque se le impuso el calendario observado».
**Cómo se lee:** *es pintar una pared con humedad: se ve bien, pero la humedad sigue.* El tamaño del aguacero se corrige; la época en que el modelo lo produce, no. Para riesgos importa: con esa serie se prepararían los albergues en el mes equivocado. Es la idea que pide el criterio 3 (c).
**Qué es «extremos en los meses correctos».** Compara dos calendarios. En cada mes se toma el **menor** de dos números: de cada 100 días extremos, cuántos caen en ese mes en el modelo y cuántos en la observación. Luego se suman los 12 meses. *Ejemplo con dos meses: el modelo pone 70 en marzo y 30 en julio; la observación, 90 y 10. Los menores son 70 y 10: coinciden 80 de cada 100.*
**Si en su provincia el mes con más extremos es el mismo** en el modelo y en la observación (pasa en Galápagos), no escriban «el mes equivocado»: usen el número de los meses correctos.
**El Rx1day con una sola curva** puede acercarse o alejarse de la observación. Digan qué pasó en su tabla.
**La racha seca.** La segunda tabla muestra algo que nadie pidió corregir: en Santa Elena, el error del CDD pasa de −67 % a −19 %. Aquí mejora; en otras provincias empeora (en Orellana pasa de +1 % a +42 %), y la salida lo dice. El método cambia cuánto llueve cada día, no el orden de los días.
**Error frecuente:** presentar los 77 de cada 100 como mérito del modelo.

### 4.5 El peso de un solo año (sección 7.2) → 5.2

**Ejemplo (Santa Elena):** «Corregidos con 1981–1994, los modelos elegidos quedan a +50,7 % en el Rx1day y +30,8 % en el R95p. Si se quita 1983, el año de El Niño, quedan a +17,5 % y −8,7 %. Un solo año de los 14 mueve el resultado 33,3 y 39,5 puntos».
**Cómo se lee:** en una provincia seca hay pocos aguaceros para aprender, y El Niño de 1983 aporta varios de los más fuertes. No quiere decir que haya que borrar 1983: quiere decir que 14 años son pocos y que el valor corregido no es exacto.
**En la mayoría de las provincias** la frase dirá que ese año no domina la corrección. También es un resultado: escríbanlo.

### 4.6 Tablas A y B, figura `g5` (sección 8) → 4.2

**Ejemplo (Santa Elena, modelos elegidos; error frente a las estaciones):**

| Versión | Periodo | Rx1day (mm) | Error (mm) | Error (%) | R95p (mm/año) | Error (mm/año) | Error (%) |
|---|---|---|---|---|---|---|---|
| CMIP6 sin ajustar | 1995–2014 | 54 | +26 | +92 | 335 | +224 | +202 |
| Corregido con las estaciones | 1995–2014 | 42 | +14 | +51 | 145 | +34 | +31 |
| Corregido con ERA5 | 1995–2014 | 45 | +17 | +61 | 243 | +132 | +119 |
| NEX-GDDP | 1995–2014 | 32 | +4 | +13 | 128 | +17 | +16 |
| CORDEX, las 11 corridas | **1986–2005** | 60 | +30 | +99 | 784 | +662 | +541 |
| CORDEX, solo RCA4 | **1986–2005** | 61 | +31 | +101 | 848 | +725 | +593 |
| CORDEX, solo REMO2009 | **1986–2005** | 53 | +23 | +76 | 152 | +30 | +24 |
| CMIP6 sin ajustar, en los años de CORDEX | **1986–2005** | 51 | +21 | +70 | 323 | +200 | +164 |

**Cómo se leen, en cinco reglas:**
1. **Digan el juez en la misma frase que el número.** Con las estaciones, los modelos sin ajustar se pasan 92 % en el Rx1day; con ERA5, solo 16 %. No es que mejoraron: cambió el juez.
2. **Cada versión corregida juega de local con su juez.** Suele tener ventaja, pero no siempre gana: los años de cálculo y los de comprobación son distintos. Miren cómo le va con los otros. NEX-GDDP tampoco rinde una prueba independiente: su ajuste ya usó 1995–2014, con otra observación (GMFD).
3. **Los modelos elegidos juegan con ventaja ante ERA5:** en `RD3_02` se eligieron comparándolos con ERA5.
4. **Nunca comparen un número de la tabla A con uno de la B.** CORDEX se compara con las filas de CMIP6 de su misma tabla.
5. **Un error cercano a 0 % en un promedio puede ser una compensación.** Miren los puntos de `g5` y el error típico.

**Cómo se lee `g5`.** Cada punto es un modelo; los azules son los elegidos. La raya **azul** es el promedio de los elegidos (las filas «elegidos» de las tablas) y la **naranja**, el de todos los puntos (las filas «los 12»). En Santa Elena, sin ajustar, la azul está en 54 mm y la naranja en 68 mm. Las líneas horizontales que cruzan todo el panel son las observaciones. Si las dos rayas casi coinciden, la azul tapa a la naranja.

**Lectura del ejemplo:** «Frente a las estaciones, NEX-GDDP es la versión más cercana en los dos índices (+13 % en el Rx1day y +16 % en el R95p). La corrección por cuantiles con las estaciones reduce mucho el error del R95p (de +202 % a +31 %) y menos el del Rx1day (de +92 % a +51 %), en parte por el peso de El Niño de 1983. CORDEX no mejora a los modelos globales: en 1986–2005 da +541 % en el R95p frente a +164 %. El problema es sobre todo de RCA4 (+593 %); REMO2009 da +24 %, pero es una sola corrida».
**Frase modelo:** «En 1995–2014 y frente a \_\_\_, los modelos elegidos sin ajustar se equivocan en \_\_\_ mm (\_\_\_ %) en el Rx1day y en \_\_\_ mm/año (\_\_\_ %) en el R95p. Corregidos por cuantiles con \_\_\_, en \_\_\_ y \_\_\_. NEX-GDDP, en \_\_\_ y \_\_\_. La versión más cercana es \_\_\_; con el juez \_\_\_, en cambio, es \_\_\_».
**Error frecuente:** «la corregida es la mejor», sin decir frente a quién.

**Camino A: la cuenta con sus propios modelos (tabla D).** *Supongamos que en Santa Elena el equipo hubiera elegido MRI-ESM2-0, NorESM2-MM y CESM2, que no son los de la salida.* Para el Rx1day sin ajustar:

1. Busquen sus tres modelos en la tabla D, columna «CMIP6 sin ajustar»: 64, 24 y 59 mm.
2. Promedien: (64 + 24 + 59) ÷ 3 = 49 mm.
3. Resten la observación de su juez (las estaciones, 28 mm; está en el título de la tabla A): 49 − 28 = +21 mm.
4. Dividan para la observación: 21 ÷ 28 = 0,75, es decir, +75 %.
5. Repitan con cada columna. Corregido con las estaciones: (41 + 42 + 39) ÷ 3 = 40,7 mm; 40,7 − 28 = +12,7 mm; 12,7 ÷ 28 = +45 %.
6. Hagan lo mismo con el R95p. Para «CMIP6 sin ajustar, 1986–2005» resten la observación del título de la **tabla B**, que es la de esos años.

Con números redondeados, el porcentaje puede variar en 1 o 2 puntos frente al del cuaderno. CORDEX no cambia: sus corridas no dependen de los modelos que eligieron. Lo que **no** podrán calcular a mano es el efecto de 1983 (sección 7.2) y la racha seca: citen los de la salida y digan que son de los modelos del curso.

### 4.7 La estación, figura `g6` (sección 9) → 4.2 y 5.2

**Ejemplo (Santa Elena, estación General Ulpiano Páez):** «En ese punto el Rx1day medio es 15 mm. Sin ajustar, los modelos dan 54 mm (+258 %); corregidos con la estación, 19 mm (+29 %). El valor vale para ese punto, no para la provincia: el promedio de las 21 estaciones es 28 mm».
**Cuándo usarlo:** si su medida del capítulo 2 está cerca de la estación.
**Error frecuente:** escribir «el Rx1day de la provincia es el de la estación».

## 5. Cómo escribir la sección 4 y la 5.1

### 5.1 Hoja de trabajo (llénenla antes de redactar)

**Juez elegido: \_\_\_\_\_\_** (las estaciones, o ERA5 si su provincia no las tiene) · **Modelos: \_\_\_\_\_\_**

| Versión | Periodo | Rx1day (mm) | Error (mm) | Error (%) | R95p (mm/año) | Error (mm/año) | Error (%) |
|---|---|---|---|---|---|---|---|
| Observación (juez) | 1995–2014 | | — | — | | — | — |
| CMIP6 sin ajustar | 1995–2014 | | | | | | |
| Corregido con las estaciones | 1995–2014 | | | | | | |
| Corregido con ERA5 | 1995–2014 | | | | | | |
| NEX-GDDP | 1995–2014 | | | | | | |
| Observación (juez), años de CORDEX | 1986–2005 | | — | — | | — | — |
| CORDEX, las 11 corridas | 1986–2005 | | | | | | |
| CMIP6 sin ajustar, años de CORDEX | 1986–2005 | | | | | | |

**Galápagos:** dejen vacías la fila «Corregido con las estaciones» (no hay) y la de CORDEX, y escriban la razón: el dominio de Sudamérica termina cerca de 91° O y solo cubre el 37 % del área de las islas.

Con **otro juez** (\_\_\_\_\_\_), la versión más cercana es: Rx1day \_\_\_\_\_\_; R95p \_\_\_\_\_\_.
Días extremos en los meses correctos, sin ajustar: \_\_\_\_\_\_ (modelo \_\_\_\_\_\_). Efecto de quitar 1983: \_\_\_\_\_\_ puntos en el Rx1day.

### 5.2 Qué va en cada apartado

| Apartado | Qué escriben | De dónde sale | Preguntas |
|---|---|---|---|
| **4.1** Las versiones | Una frase por versión: de dónde sale, qué hace el método y con qué se ajustó. Una frase con la advertencia de CORDEX | Secciones 3 y 6 | 1 y 2 |
| **4.2** Cuánto cambian | La hoja de trabajo como tabla, la figura `g5` y un párrafo por índice. Cierren con cuál se parece más, **según qué juez**, y si cambia con otro | Secciones 5, 7, 8 y 9 | 3 a 5 |
| **4.3** Qué gana y qué arriesga | Una ventaja y un riesgo por método, cada uno con un número suyo; la figura `g4`; y qué método conviene para diseñar medidas | Secciones 7, 7.1 y tabla de la sección 10 | 6 y 7 |
| **5.1** Decisión final | ¿Mantienen o cambian los modelos de la 3.6? ¿Con qué método trabajarán en la Unidad IV? ¿Qué número lo sustenta? | Sección 10 y todo lo anterior | 8 |
| **5.2** Limitaciones | Las que les salieron: juez incierto, pocos años, El Niño de 1983, CORDEX de CMIP5, un solo punto | Avisos ⚠ | — |

**La «corrección con la estación» que pide el criterio 3 (a)** es la fila «Corregido con las estaciones» de la tabla A. La corrección con una sola estación (tabla C) es un complemento. En Galápagos no hay estaciones con años suficientes: escriban esa razón y usen «Corregido con ERA5». Tampoco hay CORDEX: escriban por qué, y la advertencia de que está forzado por CMIP5 y termina en 2005 va igual en 4.1.

### 5.3 Ejemplos de redacción (Santa Elena)

| Débil | Buena |
|---|---|
| «La corrección de sesgo mejoró los modelos.» | «Frente a las estaciones, la corrección por cuantiles baja el error del R95p de +202 % a +31 % en 1995–2014, años que no usó para calcularse. En el Rx1day mejora menos: de +92 % a +51 % (Tabla 4.1).» |
| «CORDEX es mejor porque tiene más resolución.» | «En 1986–2005, CORDEX da +99 % en el Rx1day y los modelos globales elegidos, +70 %. Con más resolución, el modelo regional no mejora los extremos de Santa Elena.» |
| «La corrección tiene limitaciones.» | «La corrección no arregla la época: con una sola curva para el año, ACCESS-CM2 sigue con solo 33 de cada 100 días extremos en los meses correctos (Figura 4.2).» |
| «Usaremos NEX-GDDP porque es de la NASA.» | «Usaremos NEX-GDDP porque frente a las estaciones se pasa 13 % en el Rx1day y 16 % en el R95p. El riesgo es que se ajustó con otra observación y con estos mismos años.» |

### 5.4 Qué método conviene para diseñar medidas

No hay una respuesta única. Decidan con estas cuatro preguntas y escriban la respuesta con números:

1. **¿Qué índice manda en su medida?** Drenaje, alcantarillas y taludes: el **Rx1day**. Inundación por acumulación y manejo de cuencas: el **R95p**.
2. **¿Qué versión se equivoca menos en ese índice frente a su juez?** ¿Se mantiene con otro juez?
3. **¿Hacia qué lado se equivoca?** Quedarse corto lleva a una obra pequeña que falla: lo paga la población expuesta. Pasarse lleva a una obra más cara: lo paga el presupuesto. *Ejemplo: en Santa Elena, NEX-GDDP y la corrección se pasan; el error es hacia el lado de la seguridad, pero encarece la obra.*
4. **¿Es para un lugar o para la provincia?** Para un lugar cerca de una estación, miren la tabla C.

**Advertencia para el capítulo.** El Rx1day de este cuaderno es un **promedio de 20 años**. Sirve para comparar versiones; **no es un caudal ni una lluvia de diseño**. Una obra se diseña con periodos de retorno y datos del sitio.

**Plantilla para 5.1:** «Mantenemos / cambiamos los modelos \_\_\_, \_\_\_ y \_\_\_ de la sección 3.6, porque antes de corregir se equivocan en \_\_\_ y ponen \_\_\_ de cada 100 días extremos en los meses correctos. En la Unidad IV trabajaremos con el método \_\_\_, porque frente a \_\_\_ (juez) su error en el \_\_\_ (índice de nuestra amenaza) es \_\_\_. Aceptamos el riesgo de que \_\_\_».

**Tres reglas para decidir sin equivocarse:**
1. Los **modelos** se eligen por su desempeño **antes** de corregir; el **método**, por lo que vieron en este cuaderno.
2. Un modelo que produce sus aguaceros en la época equivocada no se rescata corrigiéndolo.
3. Ninguna versión es «la verdad». Digan frente a qué juez es la más cercana.

## 6. Señales de alerta

| Mensaje | Qué significa | Qué hacen |
|---|---|---|
| «⚠ ERA5 da … veces el Rx1day y … veces el R95p de las estaciones» | ERA5 exagera los extremos frente a los pluviómetros | Usen las estaciones como juez principal y díganlo |
| «⚠ ERA5 se queda corto…» | ERA5 da extremos más débiles que los pluviómetros | Igual: las estaciones como juez principal |
| «⚠ En NEX-GDDP los modelos discrepan mucho…» | El resultado depende de cuáles modelos se elijan | Den el rango en 4.2 y el riesgo en 4.3 |
| «Racha seca… Aquí EMPEORA» | Corregir la cantidad no corrige el orden de los días | Buen número para 4.3 |
| «⚠ La corrección por cuantiles EMPEORA el … en: …» | En esos modelos corregir no ayudó | Úsenlo en 4.3. Si uno es suyo, vuelvan a pensarlo en 5.1 |
| «⚠ Quitar UN año de los 14 cambia…» | La corrección depende de El Niño de 1983 | Limitación para 5.2 |
| «⚠ Aun corregidos, los modelos elegidos quedan a…» | La corrección no alcanzó | Den ese error en 4.2; no presenten el valor corregido como exacto |
| «⚠ La versión más cercana CAMBIA según la observación o el índice» | La respuesta depende del juez | Digan con qué juez concluyen y por qué |
| «⚠ … los modelos SIN ajustar son los más cercanos» | Con ese juez, ajustar no mejoró | Si el juez es ERA5, recuerden que esos modelos se eligieron comparándolos con él |
| «⚠ Con el mismo modelo global, un modelo regional da 1,5 veces o más…» | CORDEX depende del modelo regional | Escriban «CORDEX con RCA4» o «con REMO2009» |
| «⚠ Galápagos…» | Las islas son más pequeñas que una celda | Es la primera limitación de su capítulo |
| «⚠ Su provincia no tiene CORDEX…» (Galápagos) | El dominio de Sudamérica no cubre las islas occidentales | Escriban la razón en 4.1 y no respondan la comparación de la pregunta 5: expliquen por qué no se puede |
| «⚠ Los datos diarios de CORDEX no están…» (solo si ejecutan) | Falta actualizar el código del curso | **Entorno de ejecución › Desconectar y eliminar**, y ejecuten de nuevo |
| «No reconozco estos modelos» (solo si ejecutan) | Un nombre está mal escrito | Copien los nombres de la lista del mensaje |

## 7. Qué pasa después

En la **Unidad IV** proyectarán la amenaza de su provincia con los modelos y el método de su sección 5.1. La corrección de hoy supone que el error del pasado será el mismo en el futuro: el riesgo que escriban en 4.3 es también un riesgo de su proyección. Los archivos `RD3_03_*` y las tablas de esta salida son el punto de partida.

## Anexo A. Preguntas para el capítulo 3 (las mismas del cuaderno)

1. **(4.1)** ¿De dónde sale cada versión, qué le hace el método a los datos y con qué observación se corrigió? ¿Cuál es dinámica y cuáles son estadísticas?
   *Empiecen así:* «La versión \_\_\_ proviene de \_\_\_ y \_\_\_».
2. **(4.1)** ¿Por qué CORDEX se compara en 1986–2005 y no en 1995–2014?
   *Empiecen así:* «Porque sus corridas históricas \_\_\_».
3. **(4.2)** ¿Cuánto valen el Rx1day y el R95p de su provincia según cada observación? ¿Cuál usarán como juez y por qué?
   *Empiecen así:* «Según las estaciones, \_\_\_; según ERA5, \_\_\_».
4. **(4.2)** ¿Cuánto se equivoca cada versión en el Rx1day y en el R95p, en mm y en %? ¿Cuál se parece más y cambia la respuesta con otro juez?
   *Usen la frase modelo de la sección 4.6.*
5. **(4.2)** ¿CORDEX mejora a los modelos globales sin ajustar en su provincia? Usen solo la tabla B. En Galápagos, expliquen por qué no se puede comparar.
   *Empiecen así:* «En 1986–2005, CORDEX se equivoca en \_\_\_, y los modelos globales en \_\_\_».
6. **(4.3)** ¿Qué gana y qué arriesga cada método? Usen el modelo de la sección 7.1 para mostrar lo que la corrección no arregla.
   *Empiecen así:* «El método \_\_\_ gana \_\_\_, pero arriesga \_\_\_: en nuestra provincia, \_\_\_».
7. **(4.3)** ¿Qué método conviene para diseñar medidas en su provincia? ¿Hacia qué lado se equivoca y quién asume ese error?
   *Usen las cuatro preguntas de la sección 5.4.*
8. **(5.1)** ¿Mantienen o cambian los modelos de la sección 3.6? ¿Con qué método trabajarán en la Unidad IV y qué número lo sustenta?
   *Usen la plantilla de la sección 5.4.*

## Anexo B. Tablas, figuras y archivos

| Figura | Qué muestra | Dónde va |
|---|---|---|
| `RD3_03_g1` | El día más lluvioso de cada año según cada observación | 4.2 (opcional) |
| `RD3_03_g2` | Cómo se corrige un día por cuantiles | 4.1 (opcional) |
| `RD3_03_g3` | Los 12 modelos sin ajustar, con un factor por mes y por cuantiles | 4.2 |
| `RD3_03_g4` | En qué meses caen los días extremos: lo que la corrección no arregla | 4.3 |
| `RD3_03_g5` | Todas las versiones y las observaciones, en los dos periodos | **4.2 (principal)** |
| `RD3_03_g6` | Los extremos en la estación (no aparece en Galápagos) | 4.2 (opcional) |

**Para sacar una figura de la salida ya corrida:** clic derecho sobre ella y **Guardar imagen como…** (en el teléfono, manténganla presionada). En el pie, escriban la fuente que trae la figura.

| Archivo (solo si ejecutan el cuaderno; termina en `_<provincia>.csv`) | Qué tiene |
|---|---|
| `RD3_03_observacion` | Los índices de cada observación |
| `RD3_03_antes_despues` | Los 12 modelos antes y después de corregir |
| `RD3_03_no_arregla` | Los meses de los días extremos del modelo de la sección 7.1 |
| `RD3_03_peso_1983` | La corrección con 1983 y sin 1983 |
| `RD3_03_versiones` | Las tablas A y B, con su periodo |
| `RD3_03_estacion` | La tabla C (no aparece en Galápagos) |
| `RD3_03_por_modelo` | Los índices de cada modelo en cada versión, incluida cada corrida de CORDEX |
| `RD3_03_metadatos.json` | Equipo, provincia, modelos, periodos y método |

**En el anexo B del capítulo:** si usaron la salida ya corrida, pongan su enlace y digan «salida del curso». Si ejecutaron el cuaderno, compártanlo («cualquier persona con el enlace») y pongan el suyo.

## Anexo C. Fuentes del método

- Cannon, A. J., Sobie, S. R. y Murdock, T. Q. (2015). Bias correction of GCM precipitation by quantile mapping: how well do methods preserve changes in quantiles and extremes? *Journal of Climate*, 28, 6938–6959. https://doi.org/10.1175/JCLI-D-14-00754.1
- Gudmundsson, L., Bremnes, J. B., Haugen, J. E. y Engen-Skaugen, T. (2012). Downscaling RCM precipitation to the station scale using statistical transformations: a comparison of methods. *Hydrology and Earth System Sciences*, 16, 3383–3390. https://doi.org/10.5194/hess-16-3383-2012
- Maraun, D. (2013). Bias correction, quantile mapping, and downscaling: revisiting the inflation issue. *Journal of Climate*, 26, 2137–2143. https://doi.org/10.1175/JCLI-D-12-00821.1
- Thrasher, B., Wang, W., Michaelis, A., Melton, F., Lee, T. y Nemani, R. (2022). NASA global daily downscaled projections, CMIP6. *Scientific Data*, 9, 262. https://doi.org/10.1038/s41597-022-01393-4
- Zhang, X. y otros (2011). Indices for monitoring changes in extremes based on daily temperature and precipitation data. *WIREs Climate Change*, 2, 851–870. https://doi.org/10.1002/wcc.147
