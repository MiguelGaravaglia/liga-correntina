# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
Hoy solo se ven los goles por fecha. Falta saber cómo van los equipos en el torneo.

## Decisiones

- Puntos: 3 por ganar, 1 por empatar, 0 por perder.
- Orden: puntos, diferencia de gol, goles a favor (de mayor a menor) y nombre alfabético.
- Columnas: equipo, PJ, PG, PE, PP, GF, GC, DG, Pts.
- Los partidos sin jugar (goles vacíos) no cuentan para nada.
- Un equipo que todavía no jugó aparece con todo en 0.
- El número de posición se agrega solo al imprimir, sin puestos compartidos.
- `python liga.py` mantiene los goles por fecha y agrega la tabla debajo.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | hincha de la liga | ver la tabla de posiciones al correr `python liga.py` | saber cómo va cada equipo |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | un partido ganado por un equipo y otro empatado | pido las posiciones | cada equipo tiene bien sus 9 columnas, con 3, 1 o 0 puntos por partido |
| CA-2 | HU-1 | equipos empatados en puntos | pido las posiciones | se ordenan por DG, luego GF, luego nombre |
| CA-3 | HU-1 | equipos con partidos jugados y sin jugar | pido las posiciones | los partidos sin jugar no suman en ninguna columna |
| CA-4 | HU-1 | un equipo que solo tiene partidos sin jugar | pido las posiciones | aparece con todo en 0 |

## Fuera de alcance
- Filtrar por fecha, separar local y visitante, resultado entre sí, sanciones y exportar a archivo.
