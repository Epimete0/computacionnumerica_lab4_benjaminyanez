from datos import Q, RESULTADOS
from p2_vandermonde_lagrange import evaluar, vandermonde


def punto(t, caudal):
    return f"{80+240*t:.2f},{350-caudal/20:.2f}"


RESULTADOS.mkdir(exist_ok=True)
with (RESULTADOS / "crecida.svg").open("w", encoding="utf-8") as archivo:
    def linea(texto):
        print(texto, file=archivo)

    linea('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 410">')
    linea('<rect width="860" height="410" fill="white"/>')
    linea('<g font-family="Arial,sans-serif" font-size="16" fill="#223345">')
    linea('<text x="20" y="26">Caudal (m³/s)</text>')
    linea('<text x="340" y="26" fill="#006e75">Grado 3</text>')
    linea('<text x="470" y="26" fill="#b14119">Grado 2</text>')
    linea('<text x="620" y="26">● Promedio diario</text>')
    for valor in range(0, 6001, 1000):
        y = 350-valor/20
        linea(f'<path d="M80 {y} H800" stroke="#dde3ea"/>')
        linea(f'<text x="65" y="{y+5}" text-anchor="end">{valor}</text>')
    for inicio, color in [(0, "#006e75"), (1, "#b14119")]:
        coef = vandermonde(list(range(inicio, 4)))
        puntos = []
        for i in range(inicio*100, 301):
            t = i/100
            puntos.append(punto(t, evaluar(coef, t)))
        curva = " ".join(puntos)
        linea(f'<polyline points="{curva}" stroke="{color}" fill="none" stroke-width="3"/>')
    for t in range(4):
        x, y = punto(t, Q[t]).split(",")
        linea(f'<circle cx="{x}" cy="{y}" r="5"/>')
        linea(f'<text x="{x}" y="380" text-anchor="middle">{22+t} jun</text>')
    linea('</g></svg>')
