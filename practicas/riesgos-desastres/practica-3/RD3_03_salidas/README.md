# RD3_03 · Salidas ya corridas, una por provincia

El cuaderno [`RD3_03_downscaling_sesgo`](../RD3_03_downscaling_sesgo.ipynb) ya ejecutado en las 24 provincias. Haga clic en la suya: GitHub muestra las tablas y las figuras sin ejecutar nada. Léala con la [guía de RD3_03](../guia_RD3_03.md) al lado.

**Para qué sirven:** son la base del trabajo sumativo. No hace falta ejecutar el cuaderno, salvo que los modelos que eligieron en la sección 3.6 sean otros.

**Qué debe saber:** las filas «elegidos» usan los tres primeros de la línea base **C1** de `RD3_02` (Rx1day, R95p, CDD y El Niño, con pesos iguales); en Santa Elena, los de la decisión del ejemplo resuelto (criterio C2). Si su equipo eligió con otros pesos, sus modelos pueden ser otros. **Compruebe en la sección 4.1 de la salida si son los suyos.** Si no lo son, usen la **tabla D** de la sección 8, que trae los 12 modelos en cada versión.

**Si GitHub no muestra el cuaderno** («Unable to render»), recargue la página o ábralo en Colab: `https://colab.research.google.com/github/crispaliz/cambio-climatico-espam/blob/main/practicas/riesgos-desastres/practica-3/RD3_03_salidas/<provincia>.ipynb`. En Colab también se lee sin ejecutar.

## Resumen por provincia (los 12 modelos; 1995–2014, salvo CORDEX)

La segunda columna es el Rx1day observado, en mm, según ERA5, CORe y el promedio de las estaciones del INAMHI. Las cuatro últimas son el error del **Rx1day / R95p** frente al juez de la tercera columna. La de CORDEX usa sus 11 corridas y **otro periodo** (1986–2005): no se compara directamente con las demás. En Galápagos no hay CORDEX: su dominio termina cerca de 91° O y solo cubre el 37 % de las islas.

| Provincia | Rx1day: ERA5 / CORe / estaciones (mm) | Juez | CMIP6 sin ajustar | Corregido por cuantiles con ese juez | NEX-GDDP | CORDEX (1986–2005) |
|---|---|---|---|---|---|---|
| [Azuay](azuay.ipynb) | 38 / 26 / 19 | estaciones | +209 % / +237 % | +3 % / −8 % | +52 % / +26 % | +220 % / +381 % |
| [Bolívar](bolivar.ipynb) | 98 / 34 / 36 | estaciones | +102 % / +162 % | +15 % / +14 % | +27 % / +18 % | +28 % / +98 % |
| [Cañar](canar.ipynb) | 35 / 29 / 29 | estaciones | +127 % / +181 % | +8 % / +6 % | +8 % / −3 % | +110 % / +192 % |
| [Carchi](carchi.ipynb) | 75 / 28 / 63 | estaciones | 0 % / +52 % | −17 % / −4 % | −38 % / −25 % | −37 % / −1 % |
| [Chimborazo](chimborazo.ipynb) | 33 / 37 / 18 | estaciones | +233 % / +403 % | −5 % / +6 % | +35 % / +39 % | +324 % / +571 % |
| [Cotopaxi](cotopaxi.ipynb) | 48 / 40 / 28 | estaciones | +142 % / +203 % | −6 % / +3 % | +30 % / +14 % | +102 % / +174 % |
| [El Oro](el_oro.ipynb) | 61 / 21 / 44 | estaciones | +50 % / +105 % | +3 % / −1 % | −30 % / −42 % | −31 % / −1 % |
| [Esmeraldas](esmeraldas.ipynb) | 72 / 27 / 69 | estaciones | +2 % / +23 % | +23 % / +14 % | −23 % / −26 % | −54 % / −23 % |
| [Galápagos](galapagos.ipynb) | 39 / 11 / — | ERA5 | −8 % / +4 % | +30 % / +44 % | +88 % / +85 % | — |
| [Guayas](guayas.ipynb) | 57 / 24 / 44 | estaciones | +60 % / +166 % | −5 % / −13 % | −6 % / −7 % | −28 % / +54 % |
| [Imbabura](imbabura.ipynb) | 48 / 34 / 32 | estaciones | +101 % / +179 % | −4 % / +4 % | +9 % / +15 % | +26 % / +84 % |
| [Loja](loja.ipynb) | 38 / 20 / 39 | estaciones | +48 % / +82 % | +8 % / +2 % | −30 % / −51 % | −3 % / +24 % |
| [Los Ríos](los_rios.ipynb) | 102 / 31 / 66 | estaciones | +16 % / +81 % | −7 % / −11 % | −11 % / −6 % | −58 % / −22 % |
| [Manabí](manabi.ipynb) | 53 / 27 / 40 | estaciones | +71 % / +161 % | −3 % / −6 % | +6 % / +3 % | +26 % / +164 % |
| [Morona Santiago](morona_santiago.ipynb) | 48 / 23 / 57 | estaciones | −2 % / +4 % | −16 % / −8 % | −20 % / −24 % | −58 % / −69 % |
| [Napo](napo.ipynb) | 59 / 30 / 48 | estaciones | +34 % / +33 % | −1 % / 0 % | −5 % / −24 % | −32 % / −49 % |
| [Orellana](orellana.ipynb) | 41 / 20 / 64 | estaciones | −15 % / −12 % | +10 % / +7 % | −26 % / −12 % | −57 % / −59 % |
| [Pastaza](pastaza.ipynb) | 40 / 21 / 54 | estaciones | +1 % / −11 % | +7 % / +2 % | +4 % / −4 % | −55 % / −67 % |
| [Pichincha](pichincha.ipynb) | 38 / 35 / 39 | estaciones | +56 % / +87 % | −3 % / +1 % | −14 % / −26 % | +15 % / +35 % |
| [Santa Elena](santa_elena.ipynb) | 46 / 20 / 28 | estaciones | +144 % / +420 % | +51 % / +28 % | +5 % / +4 % | +99 % / +541 % |
| [Santo Domingo de los Tsáchilas](santo_domingo_de_los_tsachilas.ipynb) | 76 / 35 / 68 | estaciones | +19 % / +38 % | +12 % / +4 % | −13 % / −26 % | −62 % / −51 % |
| [Sucumbíos](sucumbios.ipynb) | 47 / 21 / 65 | estaciones | −20 % / −18 % | 0 % / +4 % | −36 % / −30 % | −60 % / −61 % |
| [Tungurahua](tungurahua.ipynb) | 31 / 38 / 50 | estaciones | +34 % / +95 % | −19 % / −6 % | −46 % / −46 % | +31 % / +95 % |
| [Zamora Chinchipe](zamora_chinchipe.ipynb) | 37 / 22 / 41 | estaciones | +29 % / +32 % | −17 % / −9 % | −35 % / −49 % | −20 % / −26 % |

**Cómo leer la tabla.** +50 % quiere decir una vez y media lo observado; −50 %, la mitad. Un error cercano a 0 % en un promedio de 12 modelos puede esconder modelos que se compensan (unos muy arriba y otros muy abajo): mire los puntos de la figura `g5`. La versión corregida juega de local: se mide con la misma observación con que se corrigió (en otros años). La sección 8 del cuaderno la mide también con las otras.
