# Lluvia diaria para los extremos (RD3_03)

Lluvia de cada día (mm/día) promediada sobre cada provincia. La usa el cuaderno `RD3_03_downscaling_sesgo`. CSV comprimidos (`.csv.gz`) con «;», coma decimal y UTF-8 con BOM; pandas los abre sin descomprimir.

| Archivo | Columnas | Años | Fuente |
|---|---|---|---|
| `observacion_diaria_<provincia>.csv.gz` | `ERA5`, `CORe`, `estaciones` (media de Thiessen de las estaciones del INAMHI), `estacion` (la elegida: un punto) | 1981–2014 | Release `datos-v2` y `datos/estaciones/` |
| `nex_diario_<provincia>.csv.gz` | 12 modelos | 1995–2014 | NEX-GDDP-CMIP6 (NASA), 0,25° |
| `cordex_diario_<provincia>.csv.gz` | 11 corridas (10 con RCA4, 1 con REMO2009) | 1986–2005 | CORDEX SAM-44 (ESGF), históricas de CMIP5. No hay archivo de Galápagos: el dominio termina cerca de 91° O y cubre el 37 % de las islas |
| `modelos_c1.json` | Los tres primeros modelos de cada provincia con la línea base C1 de `RD3_02` (pesos 1, 1, 1, 1, 0); en Santa Elena, los del ejemplo resuelto | 1995–2014 (El Niño: 1981–2014) | CMIP6 frente a ERA5. El ONI observado se calculó con ERSSTv5 y el método de NOAA (anomalía de Niño 3.4 con base móvil de 30 años, media de 3 meses) |
| `estaciones.json` | Estación elegida, años con dato y número de estaciones del INAMHI | — | — |

**Límites.** Las series del INAMHI están rellenadas (estaciones vecinas y CHIRPS) y no distinguen los días medidos. Un promedio de provincia suaviza los aguaceros locales: su Rx1day no es el de un punto ni una lluvia de diseño. En los modelos con calendario de 360 días quedan 5 o 6 días vacíos por año. El miembro de CESM2 en NEX-GDDP es `r4i1p1f1`.

**Cómo se regeneran (docente):** `herramientas/modelos/preparar_extremos.py` (etapas `obs`, `nex` y `cordex`). La lluvia diaria de CORDEX se baja antes con `herramientas/modelos/bajar_cordex_diario.py`, desde un equipo con acceso a ESGF. Las salidas ya corridas se rehacen con `herramientas/modelos/salidas_rd3_03.py`.
