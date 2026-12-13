import csv
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
RESULTADOS = BASE / "results"


def leer(nombre):
    with (BASE / "data" / nombre).open(encoding="utf-8-sig") as archivo:
        filas = csv.reader(archivo)
        next(filas)
        return {int(f[-2]): float(f[-1]) for f in filas if f[-1]}


def guardar(nombre, encabezado, filas):
    RESULTADOS.mkdir(exist_ok=True)
    with (RESULTADOS / nombre).open("w", newline="", encoding="utf-8") as archivo:
        salida = csv.writer(archivo, lineterminator="\n")
        salida.writerow(encabezado)
        for fila in filas:
            salida.writerow([f"{x:.4f}" if isinstance(x, float) else x for x in fila])


P = leer("lluvia_talca.csv")
Q = leer("caudal_maule.csv")
AREA = 232 * 10**6  # m²
