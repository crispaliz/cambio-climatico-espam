# herramientas/modelos

Modelos climáticos y sus salidas (Unidad III).

| Módulo | Qué contiene | Lo usan |
|---|---|---|
| [`balance.py`](balance.py) | Modelo de balance de energía de una caja (el mismo del [simulador HTML](../../practicas/comun/simulador/balance_energia.html)), experimentos E0–E8, albedo por uso del suelo y factor de Clausius-Clapeyron | `IA3_01`, `RD3_01` |
| [`cmip6.py`](cmip6.py) | 12 modelos CMIP6 (histórico 1981–2014) leídos de Pangeo (`gs://cmip6`) y promediados por provincia: tas y pr mensuales, pr diaria, Niño 3.4. Release `cmip6-v1` ([flujo](../../.github/workflows/cmip6-release.yml), [`datos/cmip6.json`](../../datos/cmip6.json)) con respaldo de extracción directa | `IA3_02`, `IA3_03`, `RD3_02` |
| [`extremos_sesgo.py`](extremos_sesgo.py) | Corrección por cuantiles de la lluvia diaria (calibra 1981–1994, comprueba 1995–2014), índices Rx1day y R95p, y lectura de `datos/extremos/` | `RD3_03` |
| [`preparar_extremos.py`](preparar_extremos.py), [`bajar_cordex_diario.py`](bajar_cordex_diario.py) | Docente: preparan la lluvia diaria de las observaciones, NEX-GDDP-CMIP6 y CORDEX SAM-44 en [`datos/extremos`](../../datos/extremos/README.md) | — |
| [`salidas_rd3_03.py`](salidas_rd3_03.py) | Docente: corre `RD3_03` en las 24 provincias y guarda las [salidas ya corridas](../../practicas/riesgos-desastres/practica-3/RD3_03_salidas/README.md) | — |
| [`evaluacion.py`](evaluacion.py) | Climatología 1995–2014, métricas (sesgo, RMSE, r, cociente de desviaciones), ranking, diagrama de Taylor, ONI propio de cada modelo y factor de El Niño, índices de extremos; ranking con pesos y tabla de alternativas para la decisión (RD3_02, sección 12; IA3_03, sección 9) | `IA3_02`, `IA3_03`, `RD3_02` |

Próximamente: corrección de sesgo y downscaling (paso 4).
