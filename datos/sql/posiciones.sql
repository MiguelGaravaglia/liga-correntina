-- ¿Cómo va cada equipo en el torneo, del primero al último?
WITH resultados AS (
    SELECT local AS equipo, goles_local AS favor, goles_visitante AS contra
    FROM partidos
    UNION ALL
    SELECT visitante AS equipo, goles_visitante AS favor, goles_local AS contra
    FROM partidos
),
totales AS (
    SELECT
        equipo,
        COUNT(favor) AS pj,
        COUNT(CASE WHEN favor > contra THEN 1 END) AS pg,
        COUNT(CASE WHEN favor = contra THEN 1 END) AS pe,
        COUNT(CASE WHEN favor < contra THEN 1 END) AS pp,
        COALESCE(SUM(favor), 0) AS gf,
        COALESCE(SUM(contra), 0) AS gc
    FROM resultados
    GROUP BY equipo
)
SELECT equipo, pj, pg, pe, pp, gf, gc, gf - gc AS dg, pg * 3 + pe AS pts
FROM totales
ORDER BY pts DESC, dg DESC, gf DESC, equipo;
