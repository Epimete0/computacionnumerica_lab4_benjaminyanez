from datos import P, guardar


def diferencias(x):
    tabla = [[P[t]] for t in x]
    for j in range(1, len(x)):
        for i in range(len(x) - j):
            valor = (tabla[i+1][j-1] - tabla[i][j-1]) / (x[i+j] - x[i])
            tabla[i].append(valor)
    return tabla


def newton(x, t):
    coef = diferencias(x)[0]
    valor = coef[0]
    producto = 1
    for i in range(1, len(x)):
        producto *= t - x[i-1]
        valor += coef[i] * producto
    return valor


nodos = [39, 42, 45, 51, 54]
estimado = newton(nodos[::-1], 48)
real = 82.4

if __name__ == "__main__":
    x = nodos + [57]
    filas = []
    print("t (h) | P (mm) | D1 (mm/h) | D2 (mm/h²) | D3 (mm/h³) | D4 (mm/h⁴) | D5 (mm/h⁵)")
    for t, fila in zip(x, diferencias(x)):
        print(t, " | ".join(f"{v:.4f}" for v in fila), sep=" | ")
        filas.append([t] + [f"{v:.4f}" for v in fila] + [""]*(6-len(fila)))
    guardar("diferencias.csv", ["t_h", "P_mm"] + [f"D{i}_mm_h{i}" for i in range(1,6)], filas)
    error = real - estimado
    print(f"P(48) = {estimado:.4f} mm")
    print(f"Corrección = {newton(x, 48)-estimado:+.4f} mm")
    print(f"Error real = {error:.4f} mm, absoluto = {abs(error):.4f} mm")
    print(f"Relativo = {100*abs(error)/real:.4f} %")
