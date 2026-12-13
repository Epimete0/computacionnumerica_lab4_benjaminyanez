from math import isclose
from datos import P, Q
from p1_newton import nodos, newton, estimado, real
from p2_vandermonde_lagrange import evaluar, lagrange, vandermonde
from p3_derivacion import central
from p4_integracion import integrar, reglas, DIA

assert len(P) == 34 and 48 not in P and len(Q) == 31
assert isclose(newton(nodos, 48), estimado)
assert isclose(estimado, 82.91)
for t in nodos:
    assert isclose(newton(nodos, t), P[t])

for x in [[0, 1, 2, 3], [1, 2, 3]]:
    coef = vandermonde(x)
    for t in x + [2.5]:
        assert isclose(evaluar(coef, t), lagrange(x, t))
    for t in x:
        assert isclose(evaluar(coef, t), Q[t])

assert isclose(central(P, 78, 1), 3.6)
assert isclose(central(P, 78, 3), 4.5)
assert central(Q, 2, 1) > 0 > central(Q, 3, 1)

# Cada regla debe integrar exactamente los monomios hasta su grado de exactitud.
for regla, grado in zip(reglas, [1, 3, 3, 5]):
    nombre, factor, pesos = regla
    for n in range(grado+1):
        datos = {t: t**n for t in range(13)}
        exacta = 12**(n+1)/(n+1) * DIA / 10**6
        assert isclose(sum(integrar(datos, factor, pesos)), exacta), nombre

for dato in [estimado, real]:
    assert isclose((dato-P[24]) + (P[72]-dato), 60.2)
print("Comprobaciones correctas")
print(f"Referencia de 12 medias diarias: {sum(Q[i] for i in range(12))*DIA/10**6:.4f} Mm³")

# La suma de medias y el trapecio solo difieren en los extremos.
medias = sum(Q[i] for i in range(12)) * DIA / 10**6
trapecio = sum(integrar(Q, 0.5, [1, 1]))
ajuste = (Q[12] - Q[0]) * DIA / (2 * 10**6)
assert isclose(trapecio - medias, ajuste)
print(f"Diferencia entre trapecio y medias = {ajuste:.4f} Mm³")
