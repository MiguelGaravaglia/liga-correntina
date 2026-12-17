# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código

- `sql/posiciones.sql`: toda la lógica.
- `liga.py`: solo la función `posiciones` y la impresión. El README del módulo pide los dos archivos.

## Enfoque

- Cada partido se convierte en dos filas, una por equipo, con sus goles a favor y en contra.
- Se agrupa por equipo para contar partidos, resultados y goles.
- Los puntos y la diferencia de gol salen de esos totales; el orden se resuelve en el SQL.
- `liga.py` llama a `consultar` y numera las filas al imprimir.

## Estándares que aplican

- SQL: comentario inicial, sin `SELECT *`, alias con `AS`, máximo 25 líneas.
- Python: type hints, docstring de una línea, funciones de hasta 20 líneas.
- Tests: `test_ca<N>_<frase>`, sin lógica adentro. Un solo E2E.

## Riesgos y casos borde

- Goles `NULL`: los totales de un equipo sin partidos jugados tienen que dar 0, no `NULL`.
- La salida actual de goles por fecha no puede cambiar: la usa el E2E existente.
