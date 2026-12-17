import csv
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).parent
COLUMNAS = ("Equipo", "PJ", "PG", "PE", "PP", "GF", "GC", "DG", "Pts")
FORMATO_FILA = "{:>2}  {:<14}" + "{:>4}" * 8


def cargar(ruta_csv=RAIZ / "data" / "partidos.csv"):
    """Carga el CSV en una base SQLite en memoria."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    with open(ruta_csv, encoding="utf-8", newline="") as archivo:
        filas = [
            (
                int(f["fecha"]),
                f["local"],
                f["visitante"],
                int(f["goles_local"]) if f["goles_local"] else None,
                int(f["goles_visitante"]) if f["goles_visitante"] else None,
            )
            for f in csv.DictReader(archivo)
        ]
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def consultar(base, nombre):
    """Ejecuta sql/<nombre>.sql y devuelve las filas."""
    sql = (RAIZ / "sql" / f"{nombre}.sql").read_text(encoding="utf-8")
    return base.execute(sql).fetchall()


def goles_por_fecha(base):
    return consultar(base, "goles_por_fecha")


def posiciones(base: sqlite3.Connection) -> list[tuple]:
    """Devuelve la tabla de posiciones, del primero al último."""
    return consultar(base, "posiciones")


def imprimir_posiciones(tabla: list[tuple]) -> None:
    """Imprime la tabla con el número de posición de cada equipo."""
    print(FORMATO_FILA.format("#", *COLUMNAS))
    for puesto, fila in enumerate(tabla, start=1):
        print(FORMATO_FILA.format(puesto, *fila))


if __name__ == "__main__":
    base_liga = cargar()
    for fecha, goles in goles_por_fecha(base_liga):
        print(f"Fecha {fecha}: {goles} goles")
    print()
    imprimir_posiciones(posiciones(base_liga))
