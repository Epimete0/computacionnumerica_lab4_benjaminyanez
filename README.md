# Laboratorio 4 de Computación Numérica

**Benjamín Manuel Yáñez Suárez · Sección 2**  
Universidad Católica del Maule

El trabajo estudia el temporal de junio de 2023. Con la lluvia acumulada en Talca se estima un dato faltante y se calcula la intensidad. Con el caudal diario del Maule cerca de Constitución se estima el máximo de la crecida y el volumen que pasó en doce días.

[Informe con los cálculos y respuestas](informe.md)

![Caudal del Maule del 22 al 25 de junio de 2023](results/crecida.svg)

## Archivos

- [data](data) contiene las tablas de la guía en CSV. La celda de las 48 h queda vacía. Se incluyen las horas 77 y 79 para la pregunta 3.
- [src](src) contiene un programa por pregunta y datos.py para leer y escribir los CSV.
- [results](results) contiene las tablas y el gráfico de la crecida.
- requirements.txt indica las dependencias y .gitignore excluye el entorno local.

## Ejecución

Probado con Python 3.14.6. Se usa solo la biblioteca estándar. Desde la carpeta principal ejecutar

```bash
python -m pip install -r requirements.txt
python src/p1_newton.py
python src/p2_vandermonde_lagrange.py
python src/p3_derivacion.py
python src/p4_integracion.py
python src/p5_volumenes.py
python src/grafico.py
python src/verificar.py
```

En Linux se puede cambiar python por python3. Los programas muestran resultados por consola y vuelven a generar las tablas en results.

## Uso de IA

Codex (GPT-6) para analizar la guía, programar, redactar y comprobar los resultados. El detalle está en [Prompts utilizados](informe.md#prompts-utilizados).
