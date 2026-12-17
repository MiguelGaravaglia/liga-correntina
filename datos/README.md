# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones

`python liga.py` muestra los goles por fecha y, debajo, la tabla de posiciones.

- Puntos: 3 por ganar, 1 por empatar, 0 por perder.
- Orden: puntos, diferencia de gol, goles a favor y nombre.
- Los partidos sin jugar no cuentan; un equipo que no jugó aparece en 0.
- Código: `sql/posiciones.sql` y `posiciones` en `liga.py`. Spec: `specs/tabla-posiciones/spec.md`.
- Tests: `python -m pytest -m "not e2e"` y `python -m pytest -m e2e`.
