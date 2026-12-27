# datos/downscaling

Datos ya preparados del paso 4 de la Práctica 3 (`IA3_04`). Los escribe [`preparar_downscaling.py`](../../herramientas/modelos/preparar_downscaling.py). CSV con «;» y coma decimal.

| Archivo | Contenido |
|---|---|
| `versiones_<provincia>.csv` | Climatología de 12 meses (temperatura en °C, lluvia en mm/mes) de cada modelo de NEX-GDDP (1995–2014) y de CORDEX (1986–2005), promediada sobre la provincia |
| `observacion_<provincia>.csv` | Series mensuales 1981–2014: ERA5, CORe, la estación del curso (`EST_*`) y el promedio de las estaciones del INAMHI (`INAMHI_pr`) |
| `estaciones.json` | Estación elegida y número de estaciones del INAMHI de cada provincia |
| `productos.csv` | Versión, miembro, celdas usadas y porcentaje de la provincia cubierto, por producto y modelo |
| `cordex_sam44_ecuador_1986_2005.npz` | Climatología de cada corrida de CORDEX en su malla original, recorte del Ecuador |

**Fuentes.** NEX-GDDP-CMIP6 v2.0 (NASA; Thrasher et al., 2022, doi:10.1038/s41597-022-01393-4). CORDEX SAM-44 histórico (ESGF). ERA5 (ECMWF, Copernicus) y CORe (NOAA), del release `datos-v2`. Estaciones: [`datos/estaciones`](../estaciones/README.md).

**Limitaciones.** El promedio de estaciones usa polígonos de Thiessen con las estaciones de la misma provincia, sin corrección por altura, y excluye las de coordenadas por revisar. Las series del INAMHI (1964–2018) tienen los vacíos rellenados con Climatol y CHIRPS. Galápagos no tiene estaciones del INAMHI con serie completa ni CORDEX: el dominio SAM-44 termina cerca de 91° O y solo cubre el 37 % del área de las islas. NEX-GDDP no está validado en islas pequeñas.
