# IA3_04 · Salidas ya corridas, una por provincia

El cuaderno [`IA3_04_downscaling_sesgo`](../IA3_04_downscaling_sesgo.ipynb) ya ejecutado en las 24 provincias. Haga clic en la suya: GitHub muestra las tablas y las figuras sin ejecutar nada. Léalas con la [guía de IA3_04](../guia_IA3_04.md).

**Para qué sirven:** para leer e interpretar si no tiene internet estable o si Colab falla. Para llevarla en el teléfono o el computador, ábrala y use el botón de descarga.

**Qué debe saber:** las filas «elegidos» usan los tres primeros modelos del ranking del curso (temperatura y lluvia). Si en la sección 3.5 eligió otros, ejecute el cuaderno: esas filas cambian. Las filas «los 12» son iguales para todos.

## Resumen por provincia (1995–2014, salvo CORDEX)

La segunda columna es la lluvia observada en mm/mes según ERA5, CORe y el promedio de las estaciones del INAMHI. Las cuatro últimas son el sesgo de la temperatura y de la lluvia **frente a ERA5**: las de CMIP6 y NEX-GDDP, con los tres primeros modelos del ranking; la de CORDEX, con sus 11 corridas y en **otro periodo** (1986–2005), así que no se compara directamente con las demás.

| Provincia | Lluvia: ERA5 / CORe / estaciones | CMIP6 sin ajustar | CMIP6 corregido con ERA5 | NEX-GDDP | CORDEX (1986–2005) |
|---|---|---|---|---|---|
| [Azuay](azuay.ipynb) | 273 / 184 / 83 | +3,9 °C / −7 % | +0,3 °C / 0 % | +1,3 °C / −65 % | −0,2 °C / +45 % |
| [Bolívar](bolivar.ipynb) | 789 / 218 / 129 | +0,7 °C / −42 % | +0,2 °C / −12 % | +2,3 °C / −81 % | 0,0 °C / −50 % |
| [Cañar](canar.ipynb) | 292 / 199 / 107 | +3,0 °C / −20 % | +0,2 °C / +2 % | +2,1 °C / −63 % | +0,6 °C / +13 % |
| [Carchi](carchi.ipynb) | 645 / 239 / 171 | +3,4 °C / −18 % | +0,2 °C / −4 % | +1,5 °C / −74 % | −0,5 °C / −62 % |
| [Chimborazo](chimborazo.ipynb) | 366 / 231 / 66 | +8,7 °C / −13 % | +0,4 °C / −4 % | +2,6 °C / −74 % | +0,1 °C / +2 % |
| [Cotopaxi](cotopaxi.ipynb) | 383 / 282 / 117 | +3,2 °C / −17 % | +0,3 °C / −2 % | +2,3 °C / −66 % | −0,5 °C / −13 % |
| [El Oro](el_oro.ipynb) | 260 / 114 / 94 | −1,0 °C / −13 % | +0,4 °C / +8 % | +2,5 °C / −74 % | +0,6 °C / −47 % |
| [Esmeraldas](esmeraldas.ipynb) | 325 / 205 / 232 | −0,7 °C / +4 % | +0,2 °C / −6 % | +1,8 °C / −38 % | −0,9 °C / +41 % |
| [Galápagos](galapagos.ipynb) | 44 / 29 / — | +0,5 °C / −43 % | +0,5 °C / +36 % | −0,7 °C / +71 % | +1,5 °C / +52 % |
| [Guayas](guayas.ipynb) | 256 / 128 / 102 | −0,9 °C / −13 % | +0,3 °C / −11 % | +2,4 °C / −61 % | +0,4 °C / +14 % |
| [Imbabura](imbabura.ipynb) | 310 / 289 / 115 | +1,5 °C / −24 % | +0,2 °C / +3 % | +1,3 °C / −54 % | −1,2 °C / −17 % |
| [Loja](loja.ipynb) | 157 / 118 / 106 | +0,8 °C / +10 % | +0,3 °C / +12 % | +0,6 °C / −61 % | −0,9 °C / +38 % |
| [Los Ríos](los_rios.ipynb) | 560 / 195 / 183 | −0,9 °C / −50 % | +0,3 °C / −12 % | +3,3 °C / −70 % | −0,9 °C / −57 % |
| [Manabí](manabi.ipynb) | 129 / 136 / 115 | 0,0 °C / +60 % | +0,3 °C / 0 % | +1,2 °C / −10 % | −0,2 °C / +362 % |
| [Morona Santiago](morona_santiago.ipynb) | 230 / 172 / 229 | 0,0 °C / −18 % | +0,3 °C / +8 % | +1,4 °C / −14 % | −0,6 °C / −66 % |
| [Napo](napo.ipynb) | 285 / 242 / 258 | −0,1 °C / −23 % | +0,4 °C / +4 % | +3,2 °C / −30 % | −0,6 °C / −59 % |
| [Orellana](orellana.ipynb) | 260 / 173 / 257 | −1,0 °C / −5 % | +0,1 °C / +9 % | +2,0 °C / +8 % | −0,3 °C / −57 % |
| [Pastaza](pastaza.ipynb) | 234 / 180 / 269 | −0,9 °C / −4 % | +0,2 °C / +11 % | +1,6 °C / +23 % | +0,1 °C / −61 % |
| [Pichincha](pichincha.ipynb) | 269 / 308 / 167 | +2,7 °C / −8 % | +0,2 °C / 0 % | +1,4 °C / −50 % | −1,6 °C / −6 % |
| [Santa Elena](santa_elena.ipynb) | 103 / 68 / 43 | +0,6 °C / +44 % | +0,4 °C / −14 % | +1,3 °C / −50 % | +0,6 °C / +468 % |
| [Santo Domingo de los Tsáchilas](santo_domingo_de_los_tsachilas.ipynb) | 298 / 274 / 239 | −1,9 °C / −10 % | +0,2 °C / 0 % | +2,2 °C / −34 % | −2,0 °C / −28 % |
| [Sucumbíos](sucumbios.ipynb) | 257 / 188 / 287 | −0,5 °C / −11 % | +0,2 °C / +12 % | +1,9 °C / −3 % | −0,7 °C / −54 % |
| [Tungurahua](tungurahua.ipynb) | 196 / 259 / 142 | +5,1 °C / +15 % | +0,4 °C / +6 % | +2,4 °C / −47 % | −1,6 °C / +51 % |
| [Zamora Chinchipe](zamora_chinchipe.ipynb) | 185 / 158 / 165 | +0,9 °C / +4 % | +0,5 °C / +6 % | +2,5 °C / −49 % | −0,6 °C / −32 % |

**Cómo leer la tabla.** Donde la lluvia de ERA5 es mucho mayor que la de las estaciones, un sesgo cercano a 0 % frente a ERA5 **no** quiere decir que la lluvia sea correcta. Mire la sección 7.1 del cuaderno.
