# herramientas/reanalisis

| Módulo | Contenido |
|---|---|
| `era5.py` | ERA5 (ECMWF / Copernicus): credencial personal, descarga por celda de las series horarias, paso de horario a diario en hora local, malla y mensual de la zona, terreno |
| `core.py` | CORe (NOAA/NCEP CPC) en su malla nativa (~0,7°), del archivo NODD en Google Cloud: descarga parcial por rangos de bytes; diario o mensual por zona (opción A), diario para Ecuador (docente) y terreno del modelo |
| `release.py` | Opción B: nombres, descarga y recorte de los archivos del release de datos |
| `preparar_releases.py` / `.ipynb` | (Docente) Genera los archivos de las 24 provincias y los publica con `herramientas/publicar.py` |

## Dos opciones, los mismos archivos

| Archivo en `CC_datos/<zona>/` | Opción A (`"propio"`) | Opción B (`"release"`) |
|---|---|---|
| `era5_diario_<zona>.nc` | `era5.descargar_zona`: una solicitud por celda de 0,25° que toca la zona | Release, recortado a la zona |
| `era5_mensual_<zona>.nc` | De los diarios | Release |
| `era5_terreno_<zona>.nc` | `era5.descargar_terreno`: 1 solicitud pequeña | Release |
| `core_diario_<zona>.nc` | `core.diario_zona` (`CORE_DIARIO = True`): 1 archivo diario de NOAA por día, solo los 9 campos; reanudable por mes | Release |
| `core_mensual_<zona>.nc` | De los diarios; o, con `CORE_DIARIO = False`, `core.mensual_zona` (promedios mensuales de NOAA) | Release (de los diarios) |

## Variables (iguales en todas las fuentes)

| Columna | Variable | Unidad |
|---|---|---|
| `tmed`, `tmax`, `tmin` | Temperatura a 2 m | °C |
| `pr` | Precipitación | mm/día (mm/mes en series mensuales) |
| `hr` | Humedad relativa a 2 m | % |
| `q` | Humedad específica a 2 m | g/kg |
| `ps` | Presión en superficie | hPa |
| `u10`, `v10` | Componentes del viento a 10 m | m/s |
| `ws` | Velocidad del viento: media de las velocidades horarias (ERA5) o de 3 h (CORe) | m/s |
| `wd` | Dirección de procedencia, del viento medio vectorial (se calcula en los cuadernos) | ° |

Las fórmulas derivadas están en `herramientas/variables.py`.

## ERA5 por celdas: por qué representa bien la zona

El conjunto `reanalysis-era5-single-levels-timeseries` guarda ERA5 ordenado por lugar (formato ARCO): una celda con 44 años hora a hora se entrega en segundos, mientras que un recorte espacial de los mismos 44 años obliga al CDS a leer cientos de miles de campos globales. Se piden **todas** las celdas que tocan la zona, se pasa de horario a diario y se vuelve a armar la malla. El promedio de la zona pondera cada celda por la fracción de su área dentro del límite (`limites.fracciones` y `limites.promedio_ponderado`).

## Definición del día

| Fuente | Día |
|---|---|
| ERA5 | Hora local (UTC-5) desde `inicio_dia` (0 por defecto; 7 para comparar con lluvia del INAMHI). En el release: 00–24 h |
| CORe | 00–24 UTC = 19:00–19:00 hora local (medias diarias que publica NOAA) |

En ERA5, la precipitación de cada hora es la acumulada en la hora que termina en la marca de tiempo: se asigna a la hora anterior antes de sumar. Solo se guardan días con las 24 horas.

## Cuidado de los servidores

- **CDS:** una solicitud por celda, en serie; reintentos con espera creciente (30 s, 1, 2, 4 min); se detiene si falta aceptar una licencia o el token es inválido; nada se pide dos veces (cada celda queda guardada al llegar).
- **NODD (CORe):** solo los bytes necesarios (rangos HTTP según el `.idx` de cada archivo), cada mensaje validado (`GRIB`, edición 2, largo y `7777`), 3 o 4 hilos que solo descargan, pausa aleatoria, respeto de 429/503 y `Retry-After`. NOAA advierte que la descarga gratuita tiene una cuota mensual: para un curso entero, mejor la opción B.
- **Opción B:** el estudiante descarga un archivo por producto desde GitHub, no desde los servidores de origen.

## CORe: fuente, malla y costo (opción A)

**Fuente.** Archivo oficial de CORe en NOAA Open Data Dissemination (bucket `noaa-nws-ncep-core` de Google Cloud), en la malla de salida nativa: gaussiana regular F128 (512 × 256, ~0,7°), GRIB2, media del ensamble, 1950–presente, con archivos de 3 h, diarios y mensuales. Hasta noviembre de 2026 se usaban los archivos "CDAS look-alike" de CPC (`CDAS_clone_temporary`), que son CORe re-interpolado a la malla T62 del reanálisis NCEP/NCAR R1 (~1,9°) y que CPC marca como temporales: se dejaron por su resolución degradada. El release `datos-v1` se generó con esos archivos.

**Costo.** CORe se distribuye en archivos **globales**, así que el costo no depende del tamaño de la zona: 1981–2024 son ~16 000 archivos diarios; de cada uno (11 MB) se pide el inventario y ~1,3 MB en 4 rangos (NODD acepta un rango por solicitud): ~80 000 solicitudes pequeñas y ~21 GB transferidos. En una prueba (dic. 2026) un mes tardó ~13 s con 4 hilos: calcule **1 a 3 horas**, reanudable por mes.

## Límites conocidos y verificaciones pendientes

- La humedad relativa de CORe se calcula con las medias diarias (o mensuales, con `CORE_DIARIO = False`) de q, T y presión: es una aproximación, porque el archivo diario no trae la HR de cada 3 h.
- CORe es de 3 h, no horario: su día se arma con 8 valores; ERA5, con 24. Su día (00–24 UTC) va 5 h antes que el día local de ERA5: declárelo al comparar valores diarios; en medias mensuales y tendencias no pesa.
- `core.terreno` guarda la altura del terreno del modelo (HGT de superficie del archivo de flujos). En la costa de Ecuador ese campo muestra columnas vecinas con valores idénticos: verifíquelo antes de usarlo para corregir presión o temperatura por altura.
- **Verificar antes del uso masivo:** que el conjunto de series por punto de ERA5 ofrezca las seis variables de `era5.VARIABLES_SERIES` en todo el periodo.


## Release de datos con GitHub Actions

`.github/workflows/datos-release.yml` prepara y publica el release de datos (`datos-v2` desde dic. 2026) sin Colab ni token personal de GitHub:

1. Una sola vez: *Settings › Secrets and variables › Actions › New repository secret*, nombre `CDSAPI_KEY`, valor: el API Token del Climate Data Store del docente (con las licencias de ERA5 aceptadas).
2. Parámetros en `datos/release.json` (etiqueta, periodo, fuentes, provincias). Al subir un cambio de ese archivo, el flujo se ejecuta solo; también se puede lanzar desde *Actions › Release de datos › Run workflow*.
3. Trabajos: `plan` → `era5` (24 provincias, 4 a la vez) y `core-anio` (44 años, 6 a la vez) → `core-provincias` → `publicar`. Duración aproximada: unas 4 a 8 horas, casi todo ERA5 (CORe: unos minutos por año).
4. Para regenerar solo CORe sin volver a pedir ERA5 al CDS: `"fuentes": ["core"]` y `"era5_desde": "datos-v1"` (copia los `era5_*` de ese release). Así se generó `datos-v2`. El repositorio es público: los minutos de Actions no se cobran.
5. Si algún trabajo falla, *Re-run failed jobs* repite solo esos y vuelve a publicar; los archivos ya publicados con el mismo tamaño no se suben de nuevo.

El código es `herramientas/reanalisis/ci.py`, que llama a las mismas funciones que `preparar_releases.py` y que la opción A de los estudiantes.
