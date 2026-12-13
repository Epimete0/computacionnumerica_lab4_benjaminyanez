from math import sqrt
from datetime import datetime, timedelta
from datos import Q, guardar


def vandermonde(x):
    n = len(x)
    matriz = []
    for t in x:
        matriz.append([t**j for j in range(n-1, -1, -1)] + [Q[t]])

    # Eliminación de Gauss con intercambio de filas
    for k in range(n):
        pivote = k
        for i in range(k+1, n):
            if abs(matriz[i][k]) > abs(matriz[pivote][k]):
                pivote = i
        matriz[k], matriz[pivote] = matriz[pivote], matriz[k]
        for i in range(k+1, n):
            factor = matriz[i][k] / matriz[k][k]
            for j in range(k, n+1):
                matriz[i][j] -= factor * matriz[k][j]

    a = [0.0]*n
    for i in range(n-1, -1, -1):
        suma = 0
        for j in range(i+1, n):
            suma += matriz[i][j]*a[j]
        a[i] = (matriz[i][n] - suma) / matriz[i][i]
    return a


def lagrange(x, t):
    suma = 0
    for i in x:
        base = 1
        for j in x:
            if i != j:
                base *= (t-j)/(i-j)
        suma += Q[i]*base
    return suma


def evaluar(coef, t):
    valor = 0
    for a in coef:
        valor = valor*t + a
    return valor


if __name__ == "__main__":
    x = [0, 1, 2, 3]
    cubica = vandermonde(x)
    cuadratica = vandermonde(x[1:])
    for coef in [cubica, cuadratica]:
        print(f"Grado {len(coef)-1}, t en días y caudal en m³/s")
        for i, valor in enumerate(reversed(coef)):
            print(f"a{i} = {valor:.4f} (m³/s)/día^{i}")
    print(f"Vandermonde en 2.5000 días = {evaluar(cubica, 2.5):.4f} m³/s")
    print(f"Lagrange en 2.5000 días = {lagrange(x, 2.5):.4f} m³/s")
    a, b, c, d = cubica
    raiz = sqrt(4*b*b - 12*a*c)
    for t in [(-2*b+raiz)/(6*a), (-2*b-raiz)/(6*a)]:
        print(f"Raíz = {t:.4f} días, segunda derivada = {6*a*t+2*b:.4f} (m³/s)/día²")
        if 0 <= t <= 3 and 6*a*t+2*b < 0:
            t3 = t
    t2 = -cuadratica[1]/(2*cuadratica[0])
    filas = []
    for grado, coef, t in [(3, cubica, t3), (2, cuadratica, t2)]:
        fecha = datetime(2023, 6, 22) + timedelta(seconds=round(t*86400))
        filas.append([grado, t, fecha, evaluar(coef,t)])
        print(f"Grado {grado}, {fecha} GMT, t = {t:.4f} días, máximo = {evaluar(coef,t):.4f} m³/s")
    guardar("maximos.csv", ["grado","t_dias","fecha_GMT","Q_m3_s"], filas)
