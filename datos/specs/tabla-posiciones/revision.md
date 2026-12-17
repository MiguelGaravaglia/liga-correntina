# Revisión: Tabla de posiciones

**Módulo:** datos
**Fecha:** 2026-12-17
**Hecha por:** agente `revisor`, contra `spec.md`, `docs/estandares/general.md` y `docs/estandares/datos.md`

**Resultado:** HU-1 y CA-1 a CA-4 cumplidos según la lectura del código. No hay incumplimientos graves. Hay un test que conviene reforzar (CA-2) y observaciones menores.

**Alcance:** revisión estática. El revisor no corrió los tests ni `python liga.py`, y no vio el diff de git. Recalculó a mano la tabla desde `data/partidos.csv` y coincide con las 8 filas que espera el E2E.

## Historia y criterios


| ID   | Código   | Test                          | ¿El test lo prueba?                                                           |
| ---- | -------- | ----------------------------- | ----------------------------------------------------------------------------- |
| HU-1 | Cumplida | `tests/test_e2e.py:18`        | Sí: posición, orden y 9 columnas de los 8 equipos. No verifica el encabezado. |
| CA-1 | Cumplido | `tests/test_posiciones.py:12` | Sí: ganado, empatado y perdido, con las 9 columnas.                           |
| CA-2 | Cumplido | `tests/test_posiciones.py:23` | **En parte**, ver hallazgo 1.                                                 |
| CA-3 | Cumplido | `tests/test_posiciones.py:34` | Sí.                                                                           |
| CA-4 | Cumplido | `tests/test_posiciones.py:45` | Sí.                                                                           |


## Hallazgos


| #   | Gravedad | Dónde                            | Motivo                                                                                                                                                                                                                                                                         |
| --- | -------- | -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | Media    | `tests/test_posiciones.py:26-31` | El test no prueba que DG va antes que GF. Con GF antes que DG, el orden sale igual (gama, beta, alfa, delta), así que pasaría con ese error. El E2E sí lo detecta: sportivo (DG 2, GF 3) va antes que camba-cua (DG 1, GF 4). Se arregla con un equipo de menor DG y mayor GF. |
| 2   | Baja     | `tests/test_e2e.py:21`           | Solo mira las últimas 8 líneas. Ningún test cubre el encabezado (`liga.py:6` y `liga.py:49`). Que los goles por fecha siguen saliendo lo cubre el E2E previo (línea 14), pero nadie prueba que la tabla va debajo.                                                             |
| 3   | Baja     | `sql/posiciones.sql:12-17`       | `datos.md:40` pide tratar los `NULL` explícitamente. `COALESCE` lo hace, pero PJ, PG, PE y PP dependen de que `COUNT` y las comparaciones ignoren `NULL`. El resultado es correcto. `goles_por_fecha.sql:3` usa `IS NOT NULL`.                                                 |


## Dudas de interpretación (no cuentan como incumplimiento)

- **Dos archivos de código:** `general.md:46` pide uno por tarea y se tocaron `sql/posiciones.sql` y `liga.py`. Lo pide el README del módulo (línea 6) y `plan.md:9` lo justifica.
- **Números literales:** `pg * 3` (`sql/posiciones.sql:21`) y el `* 8` y los anchos de `liga.py:7`, frente a "sin números mágicos" (`general.md:29`). El 3 está documentado en la spec y el formato ya es una constante con nombre.
- **`for` en tests:** hay comprensiones de lista en `tests/test_posiciones.py:31` y `tests/test_e2e.py:21`, frente a "sin lógica" (`general.md:38`). Solo extraen datos, no deciden nada.
- **E2E atado a `data/partidos.csv`:** si cambia el CSV, falla. El E2E anterior ya tenía la misma dependencia.

## Estándares sin observaciones

- **SQL:** comentario inicial, columnas explícitas, alias con `AS`, 23 líneas (máximo 25).
- **Python:** type hints y docstrings en las funciones nuevas, límites de tamaño y `posiciones` solo llama a `consultar`.
- **Tests:** un test por criterio con su ID, un solo E2E nuevo, marcado y con `HU-1` en el nombre.

## Proceso y alcance

- **Orden de las tareas:** T1 a T5 están marcadas y coinciden con los archivos. El orden (rojo antes que verde, T3 antes que T4) no se puede comprobar desde los archivos: está todo sin commitear. El revisor pide que la persona confirme su OK de la T3.
- **Caso borde sin test ni decisión en la spec:** un partido con un solo gol cargado. Contaría como jugado (PJ) para un equipo y no para el otro, sin resultado para ninguno. No pasa en el CSV actual.
- **Código solo para que pase un test:** no hay.
- **Cambios fuera de la spec:** no se encontraron en los archivos indicados.

## Sugerencia

Corregir el hallazgo 1. El resto es opcional. Como implica cambiar un test ya en verde, conviene que lo apruebe la persona.

## Cambios después de la revisión

**Fecha:** 2026-12-17. Sección agregada después del informe; lo de arriba es lo que escribió el revisor.

- **Qué encontró el revisor (hallazgo 1):** el test de CA-2 no probaba que la diferencia de gol va antes que los goles a favor. Con los equipos que tenía, el orden salía igual con los dos criterios invertidos, así que ese test habría pasado con el desempate mal hecho. Solo lo habría detectado el E2E.
- **Qué se cambió:** en `tests/test_posiciones.py`, el test de CA-2 suma a `acacia`, que gana 5 a 4: tiene menos diferencia de gol (1) pero más goles a favor (5) que los otros ganadores, y tiene que quedar última entre ellos. El código (`liga.py` y `sql/posiciones.sql`) no se tocó. El cambio lo aprobó la persona.
- **Resultado de los tests:** pasan los 7 (5 unitarios y 2 E2E). Además, en una copia temporal con los dos criterios invertidos en el SQL, el test de CA-2 falla, como corresponde.
- **Otros hallazgos, sin cambios:** la persona pidió reforzar solo CA-2. El 2 y el 3 son de gravedad baja y el revisor los marcó como opcionales.
  - Hallazgo 2 (encabezado y ubicación de la tabla sin test): es presentación, y se vio bien en la prueba humana.
  - Hallazgo 3 (`NULL` en el SQL): el resultado es correcto y lo cubren CA-3 y CA-4; cambiarlo implicaba tocar el código.
  - Partido con un solo gol cargado: no pasa en el CSV actual y la spec no lo define; habría que decidirlo antes de programarlo.

## Comentarios para la clase

- No usé RTK a propósito: quería ver cuál era el gasto real de tokens de esta tarea sin nada que lo redujera.

