import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_el_script_muestra_la_tabla_de_posiciones():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    filas = [linea.split() for linea in salida.stdout.splitlines()[-8:]]
    assert filas == [
        ["1", "boca-unidos", "2", "1", "1", "0", "4", "1", "3", "4"],
        ["2", "sportivo", "2", "1", "1", "0", "3", "1", "2", "4"],
        ["3", "camba-cua", "2", "1", "1", "0", "4", "3", "1", "4"],
        ["4", "mandiyu", "2", "1", "1", "0", "2", "1", "1", "4"],
        ["5", "alvear", "2", "1", "0", "1", "1", "3", "-2", "3"],
        ["6", "boca", "2", "0", "2", "0", "3", "3", "0", "2"],
        ["7", "river", "2", "0", "0", "2", "1", "3", "-2", "0"],
        ["8", "curupay", "2", "0", "0", "2", "0", "3", "-3", "0"],
    ]
