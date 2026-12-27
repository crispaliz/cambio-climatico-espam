# datos

Archivos pequeños, fijos y versionados que necesitan los cuadernos. Los conjuntos grandes (reanálisis, modelos, satélite) no van aquí: se descargan desde su fuente o desde un *release* del repositorio.

| Carpeta | Contenido |
|---|---|
| `limites/` | Provincias y cantones del Ecuador en GeoJSON (EPSG:4326) |
| `eventos/` | Registros de desastres: DesInventar Ecuador 1970–2007 y ECU 911 desde julio de 2021 (ver `herramientas/eventos`) |
| `estaciones/` | Series diarias de más de mil estaciones (INAMHI, SYNOP, METAR, HIDRONACIÓN, CELEC, GYE, CCS y ESPAM MFL) en el formato del curso, con su índice; las del INAMHI se descargan de la rama `estaciones` |
| `downscaling/` | Climatologías por provincia de NEX-GDDP-CMIP6 y CORDEX SAM-44, y series mensuales de ERA5, CORe y estaciones, para `IA3_04` |
