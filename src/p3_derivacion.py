from datos import P, Q, AREA, guardar


def central(datos, t, h):
    return (datos[t+h] - datos[t-h]) / (2*h)


if __name__ == "__main__":
    lluvia = []
    for t in [6, 18, 30, 54, 78]:
        lluvia.append([t, 3, central(P, t, 3)])
    mayor = max(fila[2] for fila in lluvia)
    print(f"Máxima con h=3 h: {mayor:.4f} mm/h, {mayor*AREA/1000:.4f} m³/h")
    lluvia.append([78, 1, central(P, 78, 1)])
    for t, h, intensidad in lluvia:
        print(f"t = {t} h, h = {h} h, intensidad = {intensidad:.4f} mm/h")
    guardar("intensidad.csv", ["t_h", "h_h", "i_mm_h"], lluvia)
    rio = []
    for t in range(1, 8):
        rio.append([t, central(Q, t, 1)])
        print(f"Día {t}, variación = {rio[-1][1]:.4f} (m³/s)/día")
    guardar("variacion.csv", ["t_dias", "dQ_m3_s_dia"], rio)
