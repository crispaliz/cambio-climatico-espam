# Simulador de balance de energía (Práctica 3, paso 1)

Material común a Ingeniería Ambiental (`IA3_01`) e Ingeniería en Riesgos de Desastres (`RD3_01`).

| Archivo | Para qué sirve | Necesita |
|---|---|---|
| [`balance_energia.html`](balance_energia.html) | Simulador en el navegador: cambia CO₂, albedo, sensibilidad y profundidad del océano; grafica, guarda un registro y lo descarga en CSV | Cualquier navegador. **No necesita internet** una vez descargado |
| [`resultados_precalculados.pdf`](resultados_precalculados.pdf) | Los experimentos E0–E8 ya calculados, con gráficas y cálculos para hacer a mano | Nada: se puede imprimir |
| [`generar_resultados_precalculados.py`](generar_resultados_precalculados.py) | (Docente) vuelve a generar el PDF | Python con matplotlib |

El modelo está programado dos veces, en JavaScript (el simulador) y en Python ([`herramientas/modelos/balance.py`](../../../herramientas/modelos/balance.py), que usan los cuadernos). Las dos versiones dan los mismos números: E2 (560 ppm, sensibilidad central) llega a 17,00 °C, es decir +3,00 °C.

## Cómo descargar el simulador para usarlo sin internet

1. Abra [`balance_energia.html`](balance_energia.html) en GitHub.
2. Pulse el botón **Download raw file** (icono de flecha hacia abajo, arriba a la derecha del archivo).
3. Guárdelo en su computadora o en su celular. Para usarlo, ábralo con doble clic: se abre en el navegador, sin conexión.

El registro de simulaciones se guarda en el navegador donde se abrió el archivo. Si cambia de navegador o de equipo, empieza vacío: descargue el CSV antes de cambiar.
