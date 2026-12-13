from datos import P, AREA, guardar
from p1_newton import estimado, real


if __name__ == "__main__":
    volumen = (P[96]-P[0]) * AREA / 1000
    print(f"{volumen:.4f} m³, {volumen/2500:.4f} piscinas")
    filas = []
    for dia, previo, corregido in [(23, estimado-P[24], real-P[24]),
                                   (24, P[72]-estimado, P[72]-real)]:
        filas.append([dia, previo, corregido, corregido-previo])
        print(f"Junio {dia}: {previo:.4f} mm, {corregido:.4f} mm, cambio {corregido-previo:.4f} mm")
    guardar("lluvia_diaria.csv", ["junio","estimada_mm","real_mm","cambio_mm"], filas)
