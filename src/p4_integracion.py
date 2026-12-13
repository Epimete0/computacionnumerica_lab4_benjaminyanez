from datos import Q, guardar

DIA = 86400
# Nombre, coeficiente que multiplica a h y pesos de un bloque
reglas = [
    ("Trapecio", 1/2, [1, 1]),
    ("Simpson 1/3", 1/3, [1, 4, 1]),
    ("Simpson 3/8", 3/8, [1, 3, 3, 1]),
    ("Boole", 2/45, [7, 32, 12, 32, 7])
]


def integrar(datos, factor, pesos):
    paso = len(pesos) - 1
    bloques = []
    for inicio in range(0, 12, paso):
        suma = 0
        for j in range(paso+1):
            suma += pesos[j] * datos[inicio+j]
        volumen = DIA * factor * suma / 10**6
        bloques.append(volumen)
    return bloques


if __name__ == "__main__":
    filas = []
    for nombre, factor, pesos in reglas:
        bloques = integrar(Q, factor, pesos)
        paso = len(pesos) - 1
        for i, valor in enumerate(bloques):
            filas.append([nombre, i*paso, (i+1)*paso, valor])
        total = sum(bloques)
        print(nombre, " | ".join(f"{v:.4f}" for v in bloques), "Mm³")
        print(f"Total = {total:.4f} Mm³")
        if nombre == "Simpson 1/3":
            base = Q[-1] * 12 * DIA / 10**6
            exceso = total - base
            print(f"Base {base:.4f} Mm³, exceso {exceso:.4f} Mm³, {100*exceso/1544:.4f} %")
    guardar("bloques.csv", ["regla","inicio_dia","fin_dia","volumen_Mm3"], filas)
