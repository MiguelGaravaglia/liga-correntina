import liga

ENCABEZADO = "fecha,local,visitante,goles_local,goles_visitante\n"


def cargar_partidos(carpeta, partidos):
    ruta = carpeta / "partidos.csv"
    ruta.write_text(ENCABEZADO + partidos, encoding="utf-8")
    return liga.cargar(ruta)


def test_ca1_calcula_las_columnas_y_los_puntos(tmp_path):
    base = cargar_partidos(tmp_path, "1,ceibo,lapacho,3,1\n2,lapacho,ceibo,2,2\n")

    tabla = liga.posiciones(base)

    assert tabla == [
        ("ceibo", 2, 1, 1, 0, 5, 3, 2, 4),
        ("lapacho", 2, 0, 1, 1, 3, 5, -2, 1),
    ]


def test_ca2_desempata_por_diferencia_goles_a_favor_y_nombre(tmp_path):
    base = cargar_partidos(
        tmp_path,
        "1,acacia,rival-e,5,4\n1,delta,rival-a,2,0\n1,alfa,rival-b,2,0\n"
        "1,beta,rival-c,3,1\n1,gama,rival-d,3,0\n",
    )

    tabla = liga.posiciones(base)

    assert [fila[0] for fila in tabla[:5]] == ["gama", "beta", "alfa", "delta", "acacia"]


def test_ca3_los_partidos_sin_jugar_no_suman(tmp_path):
    base = cargar_partidos(tmp_path, "1,ceibo,lapacho,1,0\n2,lapacho,ceibo,,\n")

    tabla = liga.posiciones(base)

    assert tabla == [
        ("ceibo", 1, 1, 0, 0, 1, 0, 1, 3),
        ("lapacho", 1, 0, 0, 1, 0, 1, -1, 0),
    ]


def test_ca4_el_equipo_que_no_jugo_aparece_en_cero(tmp_path):
    base = cargar_partidos(tmp_path, "1,ceibo,lapacho,1,0\n2,timbo,ceibo,,\n")

    tabla = liga.posiciones(base)

    assert ("timbo", 0, 0, 0, 0, 0, 0, 0, 0) in tabla
