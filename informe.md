# Laboratorio 4 de Computación Numérica

Benjamín Manuel Yáñez Suárez · Sección 2 · Universidad Católica del Maule

La lluvia se mide en horas desde el 22 de junio de 2023 a las 00:00. Para el río, el mismo día corresponde a $t=0$ en días. Se usan los datos de las tablas 1 y 2 de la guía (ERA5 y GloFAS vía Open-Meteo). Los cálculos conservan la precisión hasta presentar los resultados.

## 1. Lluvia acumulada a las 48 horas

### 1.1. Diferencias divididas

Entre 45 y 51 h hay 6 h de separación. Por eso en cada columna se divide por la distancia entre los extremos que corresponden a esa diferencia.

$$
D_{i,0}=P(x_i),\qquad D_{i,j}=\frac{D_{i+1,j-1}-D_{i,j-1}}{x_{i+j}-x_i}
$$

Por ejemplo, $D_{2,1}=(90.6-78.4)/(51-45)=2.0333$ mm/h y $D_{1,2}=(12.2/6-1.3/3)/(51-42)=0.1778$ mm/h².

| t (h) | P (mm) | D1 (mm/h) | D2 (mm/h²) | D3 (mm/h³) | D4 (mm/h⁴) |
|---:|---:|---:|---:|---:|---:|
|39|74.4000|0.9000|−0.0778|0.0213|−0.0024|
|42|77.1000|0.4333|0.1778|−0.0145||
|45|78.4000|2.0333|0.0037|||
|51|90.6000|2.0667||||
|54|96.8000|||||

### 1.2. Newton regresivo

Desde 48 h hay 6 h hasta 54 y 9 h hasta 39. Conviene empezar por 54. Tomando la última diferencia disponible de cada orden y usando fracciones para evitar el redondeo queda

$$
\begin{aligned}
N_4(t)={}&96.8+\frac{31}{15}(t-54)+\frac{1}{270}(t-54)(t-51)\\
&-\frac{47}{3240}(t-54)(t-51)(t-45)\\
&-\frac{29}{12150}(t-54)(t-51)(t-45)(t-42).
\end{aligned}
$$

$$
N_4(48)=96.8+\frac{31}{15}(-6)+\frac{18}{270}-\frac{47(54)}{3240}-\frac{29(324)}{12150}=82.9100\ \text{mm}.
$$

El resultado queda entre 78.4000 y 90.6000 mm, como se espera de una lluvia acumulada. La forma progresiva da el mismo resultado porque hay un único polinomio de grado a lo más cuatro que pasa por esos cinco puntos.

### 1.3. Estimación del error

Al agregar (57, 102.2), las nuevas diferencias de orden 1 a 5 son 1.8000, −0.0444, −0.0040, 0.0007 y 0.0002, en mm/h elevado al orden correspondiente en el denominador. La última vale exactamente $1/5832$ mm/h⁵ con los datos tabulados.

$$
N_5(48)-N_4(48)=\frac{(48-39)(48-42)(48-45)(48-51)(48-54)}{5832}
=\frac{2916}{5832}=+0.5000\ \text{mm}.
$$

El sexto punto sube la estimación a 83.4100 mm.

### 1.4. Comparación con el respaldo

Se toma el error con signo como dato real menos aproximación.

$$
e=82.4-82.91=-0.5100\ \text{mm},\qquad |e|=0.5100\ \text{mm},\qquad
100\frac{|e|}{82.4}=0.6189\%.
$$

Las magnitudes difieren en 0.0100 mm, pero la corrección apunta al lado contrario. De hecho, al agregar el sexto nodo el error absoluto sube a 1.0100 mm. El resto de grado cuatro supone suficiente suavidad para usar la quinta derivada. La intensidad puede cambiar bruscamente y los datos están redondeados a décimas. No hay garantía de que la diferencia de quinto orden con 57 h represente bien lo que pasó a las 48 h.

## 2. Máximo de la crecida

### 2.1. Sistema de Vandermonde

Para $P_3(t)=a_3t^3+a_2t^2+a_1t+a_0$ se reemplaza cada día en una fila.

$$
\begin{pmatrix}0&0&0&1\\1&1&1&1\\8&4&2&1\\27&9&3&1\end{pmatrix}
\begin{pmatrix}a_3\\a_2\\a_1\\a_0\end{pmatrix}=
\begin{pmatrix}1072.99\\3442.50\\5481.77\\5210.95\end{pmatrix}
$$

De la primera fila sale $a_0=1072.99$. Restando el término constante y dividiendo las otras filas por 1, 2 y 3 se obtiene

$$
\begin{aligned}
a_3+a_2+a_1&=2369.51\\
4a_3+2a_2+a_1&=2204.39\\
9a_3+3a_2+a_1&=1379.32.
\end{aligned}
$$

Al restar filas consecutivas quedan $3a_3+a_2=-165.12$ y $5a_3+a_2=-825.07$. De aquí $2a_3=-659.95$. Sustituyendo hacia atrás se obtiene el caudal en m³/s

$$
P_3(t)=-329.9750t^3+824.8050t^2+1874.6800t+1072.9900.
$$

### 2.2. Lagrange

Cada término vale el caudal de su nodo en ese día y cero en los otros tres.

$$
\begin{aligned}
L(t)={}&1072.99\frac{(t-1)(t-2)(t-3)}{-6}+3442.50\frac{t(t-2)(t-3)}{2}\\
&+5481.77\frac{t(t-1)(t-3)}{-2}+5210.95\frac{t(t-1)(t-2)}{6}.
\end{aligned}
$$

$$
L(2.5)=1072.99(0.0625)-3442.50(0.3125)+5481.77(0.9375)+5210.95(0.3125)=5758.8619\ \text{m³/s}.
$$

$$
P_3(2.5)=-329.975(2.5)^3+824.805(2.5)^2+1874.68(2.5)+1072.99=5758.8619\ \text{m³/s}.
$$

Las dos formas coinciden también entre los nodos.

### 2.3. Máximo del polinomio cúbico

$$
P_3'(t)=-989.925t^2+1649.61t+1874.68=0
$$

$$
t=\frac{-1649.61\pm\sqrt{1649.61^2-4(-989.925)(1874.68)}}{2(-989.925)}.
$$

Las raíces son −0.7755 y 2.4419 días. La primera queda fuera de [0,3]. En la segunda, $P_3''(t)=-1979.85t+1649.61=-3185.0249$ (m³/s)/día². Es un máximo y supera ambos extremos del intervalo.

Con la raíz sin redondear, $P_3(t^*)=5764.2986$ m³/s. La fracción de día equivale a $(t^*-2)24=10.6061$ h. Tomando la medianoche GMT como origen, resulta el **24 de junio de 2023 a las 10:36 GMT**. La hora depende de cómo se ubican los promedios diarios en el eje de tiempo.

### 2.4. Comparación con grado dos

Con los días 1, 2 y 3 la segunda diferencia dividida es $(-270.82-2039.27)/2=-1155.0450$. Entonces

$$
P_2(t)=3442.50+2039.27(t-1)-1155.045(t-1)(t-2).
$$

$$
P_2'(t)=-2310.09t+5504.405=0,\qquad t^*=\frac{5504.405}{2310.09}=2.3828\ \text{días}.
$$

Como $P_2''=-2310.0900$ (m³/s)/día², el vértice es máximo. Al evaluar la expresión anterior se obtiene $P_2(t^*)=5650.9958$ m³/s. La fracción de día da 9.1864 h, el **24 de junio a las 09:11 GMT**.

Ambos cálculos son interpolaciones porque los máximos están entre los días 2 y 3. La cúbica da 113.3027 m³/s más y ubica el máximo 1.4197 h después. Esa diferencia muestra cuánto influye incluir el día 22 en el ajuste.

## 3. Tasas de variación

### 3.1. Intensidad de lluvia

Se usa la diferencia central $f'(t)\approx [f(t+h)-f(t-h)]/(2h)$. Con $h=3$ h, cada cálculo abarca seis horas.

| t (h) | Reemplazo (mm/h) | P′ (mm/h) |
|---:|---|---:|
|6|(23.6 − 1.4)/6|3.7000|
|18|(53.0 − 36.7)/6|2.7167|
|30|(70.7 − 55.8)/6|2.4833|
|54|(102.2 − 90.6)/6|1.9333|
|78|(149.7 − 122.7)/6|4.5000|

Entre los cinco horarios, la mayor intensidad corresponde al 25 de junio a las 06:00. En las seis horas alrededor de ese momento cayeron 27.0000 mm.

### 3.2. Efecto del paso

$$
P'(78)\approx\frac{P(79)-P(77)}{2}=\frac{148.7-141.5}{2}=3.6000\ \text{mm/h}.
$$

La estimación bajó 0.9000 mm/h. Para las 06:00 conviene el paso de una hora porque considera de 05:00 a 07:00. Entre las 05:00 y las 06:00 cayeron 6.7000 mm y en la hora siguiente solo 0.5000 mm. Con un cambio así, incluso el promedio corto oculta variaciones. Para una función suave el error central es de orden $O(h^2)$, pero reducir el paso también aumenta el efecto del redondeo de las lecturas.

### 3.3. Agua por hora sobre Talca

$$
\dot V=\frac{i}{1000}A=\frac{4.5000}{1000}(232\cdot10^6)=1\,044\,000.0000\ \text{m³/h}.
$$

Este valor supone que en los 232 km² llovió con la misma intensidad que en el punto de referencia.

### 3.4. Variación del caudal

Con $h=1$ día, $Q'(t)\approx[Q(t+1)-Q(t-1)]/2$.

| t (días) | Junio | Reemplazo | Q′ ((m³/s)/día) |
|---:|---:|---|---:|
|1|23|(5481.77 − 1072.99)/2|2204.3900|
|2|24|(5210.95 − 3442.50)/2|884.2250|
|3|25|(3530.83 − 5481.77)/2|−975.4700|
|4|26|(2414.46 − 5210.95)/2|−1398.2450|
|5|27|(1980.53 − 3530.83)/2|−775.1500|
|6|28|(1658.59 − 2414.46)/2|−377.9350|
|7|29|(1457.81 − 1980.53)/2|−261.3600|

La subida más rápida fue el 23 y la bajada más rápida el 26. El cambio de positivo a negativo entre el 24 y el 25 concuerda con los dos máximos de la pregunta 2. El día de mayor caudal medio y el de mayor aumento son distintos.

## 4. Volumen del río Maule

Hay 13 datos desde $Q_0$ hasta $Q_{12}$, por lo que se integran 12 intervalos. En cada regla se muestra el primer bloque y se repite el cálculo desplazando el índice $j$ según el ancho del bloque. Se usa $k=h/10^6=86400/10^6=0.0864$ para obtener Mm³. Los totales se suman antes de redondear.

### 4.1. Trapecio

$$
T_j=\frac{k}{2}(Q_j+Q_{j+1}),\quad T_0=\frac{0.0864}{2}(1072.99+3442.50)=195.0692\ \text{Mm³}.
$$

Se unen los caudales de días consecutivos con rectas. La suma de los 12 trapecios da **2652.2549 Mm³**.

### 4.2. Simpson 1/3

$$
S_j=\frac{k}{3}(Q_j+4Q_{j+1}+Q_{j+2})
$$

$$
S_0=\frac{0.0864}{3}(1072.99+4(3442.50)+5481.77)=585.3531\ \text{Mm³}.
$$

Los seis bloques suman **2666.1292 Mm³**. El mayor aporte corresponde a los días 2 a 4, alrededor del máximo.

### 4.3. Simpson 3/8

$$
C_j=\frac{3k}{8}(Q_j+3Q_{j+1}+3Q_{j+2}+Q_{j+3})
$$

$$
C_0=\frac{3(0.0864)}8(1072.99+3(3442.50)+3(5481.77)+5210.95)=1071.0387\ \text{Mm³}.
$$

Los cuatro bloques suman **2666.2148 Mm³**, apenas 0.0856 Mm³ por encima de Simpson 1/3.

### 4.4. Newton-Cotes cerrado de grado 4 (Boole)

$$
B_j=\frac{2k}{45}(7Q_j+32Q_{j+1}+12Q_{j+2}+32Q_{j+3}+7Q_{j+4})
$$

$$
B_0=\frac{2(0.0864)}{45}[7(1072.99)+32(3442.50)+12(5481.77)+32(5210.95)+7(3530.83)]=1439.6866\ \text{Mm³}.
$$

Los tres bloques suman **2659.9633 Mm³**. Más de la mitad del volumen pasó en los primeros cuatro días según esta regla.

Cada columna se lee de arriba hacia abajo. El bloque 1 empieza en cero y cada bloque siguiente empieza donde termina el anterior.

| Bloque | Trapecio (1 día) | Simpson 1/3 (2 días) | Simpson 3/8 (3 días) | Boole (4 días) |
|---:|---:|---:|---:|---:|
|1|195.0692|585.3531|1071.0387|1439.6866|
|2|385.5285|859.8643|810.8861|725.8538|
|3|461.9255|436.8730|410.1574|494.4228|
|4|377.6449|290.0938|374.1325| |
|5|256.8365|234.7724| | |
|6|189.8636|259.1726| | |
|7|157.2100| | | |
|8|134.6285| | | |
|9|120.4096| | | |
|10|116.8845| | | |
|11|125.7047| | | |
|12|130.5495| | | |
|**Total (Mm³)**|**2652.2549**|**2666.1292**|**2666.2148**|**2659.9633**|

### 4.5. Exceso respecto al caudal base

$$
V_b=268.15(12)(86400)/10^6=278.0179\ \text{Mm³}
$$

$$
V_e=V_{1/3}-V_b=2666.1292-278.0179=2388.1113\ \text{Mm³}
$$

$$
100\frac{V_e}{1544}=154.6704\%.
$$

El exceso acumulado en doce días equivale a aproximadamente 1.5467 veces la capacidad de Colbún. Esta comparación es de volúmenes y no indica cuánto había almacenado en el embalse.

## 5. Lluvia sobre Talca

### 5.1. Volumen total

$$
V=\frac{P(96)-P(0)}{1000}A=\frac{155.8-0}{1000}(232000000)=36\,145\,600.0000\ \text{m³}.
$$

$$
N=36145600/2500=14\,458.2400\ \text{piscinas}.
$$

La estimación extiende la lluvia puntual a toda la comuna. Parte del agua puede infiltrarse o quedar retenida en el suelo.

### 5.2. Lluvia por día

Para el 23 se resta $P(48)-P(24)$ y para el 24 se resta $P(72)-P(48)$. El cambio es el valor corregido menos el estimado.

| Día | Con Newton (mm) | Con respaldo (mm) | Cambio (mm) |
|---|---:|---:|---:|
|23 de junio|82.91 − 54.60 = 28.3100|82.40 − 54.60 = 27.8000|−0.5100|
|24 de junio|114.80 − 82.91 = 31.8900|114.80 − 82.40 = 32.4000|+0.5100|

El total de los dos días sigue siendo 60.2000 mm. La misma cantidad que se descontó al día 23 se agregó al día 24 porque ambos comparten el dato de medianoche.

### 5.3. Relación entre derivar e integrar

Por el teorema fundamental del cálculo, si $i(t)=P'(t)$ y el acumulado es suficientemente regular,

$$
\int_0^{96} i(t)\,dt=P(96)-P(0)=155.8-0=155.8000\ \text{mm}.
$$

En la pregunta 3 se parte de una cantidad acumulada y se calcula su tasa. En la 4 se hace el camino inverso con el río. Al integrar m³/s durante segundos se acumulan m³. La lluvia y el caudal corresponden a zonas distintas, por lo que sus volúmenes no tienen por qué coincidir.

### 5.4. Elección del método

Si cada media representa su día completo, del 22 de junio al inicio del 4 de julio se obtiene $0.0864\sum_{j=0}^{11} Q_j=2634.3109$ Mm³.  
Entre los cuatro métodos elegiría trapecio (2652.2549 Mm³), el más cercano a esa referencia. Solo cambia el peso de los extremos.  
Para funciones suaves el error global es de orden dos en trapecio, cuatro en ambos Simpson y seis en Boole.  
Los promedios ocultan la variación dentro de cada día, así que el mayor orden no garantiza una mejor estimación.

## Comprobación personal y uso de IA

Usé Codex (GPT-6) para dividir la guía en preguntas más concretas. Primero había que distinguir qué medía cada tabla. La lluvia ya estaba acumulada en milímetros y el caudal era una tasa en m³/s. Esa diferencia explica por qué se resta la lluvia de dos horas para calcular cuánto cayó entre ellas, mientras que para obtener el volumen del río hay que integrar el caudal en segundos.

La guía fijaba los métodos. Con ayuda de la IA organicé los datos en CSV y el desarrollo en un archivo de Python por pregunta. En P1 se usaron diferencias divididas porque faltaba la lectura intermedia y los nodos tenían distinta separación. En P2 se compararon dos formas de construir el mismo polinomio y luego se cambió el grado para ver cuánto variaba la hora del máximo. En P3 se compararon dos pasos de tiempo y en P4 se mantuvieron los mismos doce intervalos para las cuatro reglas.

Revisé los cálculos del laboratorio. El siguiente cuadro resume las relaciones que permiten comprobar los resultados por otra vía.

| Pregunta | Comprobación | Resultado |
|---|---|---|
| P1 | Restar la estimación al dato recuperado, 82.4000 − 82.9100 | −0.5100 mm. El polinomio sobreestima la lluvia. |
| P2 | Evaluar por separado Vandermonde y Lagrange a los 2.5000 días | Ambos dan 5758.8619 m³/s. La coincidencia comprueba el ajuste, pero no permite conocer la hora real de la crecida. |
| P3 | Separar las seis horas en dos tramos de tres horas | (25.5000 + 1.5000) / 6 = 4.5000 mm/h. |
| P4 | Comparar el trapecio con la suma de las doce medias diarias | La diferencia es 0.0864 × (1488.3600 − 1072.9900) / 2 = 17.9440 Mm³. Solo cambian los pesos de los extremos. |
| P5 | Sumar la lluvia de los dos días antes y después de corregir el dato | 28.3100 + 31.8900 = 27.8000 + 32.4000 = 60.2000 mm. P(48) se suma un día y se resta al siguiente. |

Las pruebas automáticas de [verificar.py](src/verificar.py) se ejecutaron con Codex. La IA también ayudó a programar los métodos, redactar el informe, revisar la rúbrica, corregir el formato de consola y subir los archivos a GitHub para agilizar la entrega por el tiempo disponible.

## Prompts utilizados

| N.º | Pregunta e inciso | Herramienta y modelo | Prompt textual | Qué se usó | Cómo se verificó |
|---|---|---|---|---|---|
|1|General y 1.2 a 1.4|Codex GPT-6|Analizalo|Desglose de la pauta y primera estimación de lluvia.|Comparación del cálculo preliminar con Newton en ambos sentidos.|
|2|Entrega|Codex GPT-6|[https://github.com/Epimete0/evaluacion2-busqueda-raices](https://github.com/Epimete0/evaluacion2-busqueda-raices)<br>[https://github.com/Epimete0/problema2-dolar-sii](https://github.com/Epimete0/problema2-dolar-sii)<br><br>Asi he staod trbajando los ut,imos trbakjso de eeso y me ha ido del un 6.5 y 6.5 neceito quie me digas el nombre del repositorio que tiene que tner tengo menos de 15 minutos|Nombre del repositorio.|Contraste con la regla de la página 1 y el nombre configurado en Git.|
|3|1.1–1.4, 2.1–2.4, 3.1–3.4, 4.1–4.5 y 5.1–5.4|Codex GPT-6|[https://github.com/Epimete0/computacionnumerica_lab4_benjaminyanez](https://github.com/Epimete0/computacionnumerica_lab4_benjaminyanez)]]<br><br>Este e el repo. adelante|Transcripción, código, cálculos, tablas e informe.|Ejecución de los cinco scripts, interpolación en los nodos, pruebas de diferencias e integración y balance de lluvia.|
|4|README y desarrollo de las cinco preguntas|Codex GPT-6|Seccion 2.<br>La diea es que npo parezxca ia por eso te envie los repos anterio5r4es la idea es que sea lo menos optmizado poosbible pero que cumpla con todos los reuisitos solcitados por el siteam|Sección, estilo de redacción y métodos con ciclos simples.|Comparación con los README anteriores y ejecución sin librerías externas.|
|5|Revisión general|Codex GPT-6|Ahora compartalodo con la rubcira ve si cumlpimos toods los requisitos|Revisión de los once criterios y detección de decimales sin formato.|Comparación del informe con la guía y ejecución de los programas del README.|
|6|P1 a P5 y entrega|Codex GPT-6|Ver si puedes, o sea, el tema de los cumplimientos. Termina con la verificación personal. Eso necesito que lo hagas. Y bueno, el tema de formatealo, ¿cierto? El tema de los cuadros decimales. Y bueno, el otro console de la guía. Sí, claro, o sea, hazse mi comprobación, ¿cierto?, que utilizábamos modelos de guía para poder, primero que nada, analizar lo que viene siendo el problema para poder bajarlo a algo más lógico, para poder empezar a trabajarlo, para desarrollar, para ver la estructura, para ver cómo funcionaba, qué modelo, por qué. Explica eso. El historial de COVID ya no podemos hacer nada por el tema del tiempo, ¿cierto? Así que ahora también que estuvo finalizado para poder subirlo a GitHub de manera más rápida debido al tiempo. Eso. Lo quiero todo completo.|Explicación de los métodos y del uso de IA, comprobaciones y formato.|Comparación de las salidas de consola con las tablas generadas.|
|7|Revisión final|Codex GPT-6|Si ya estan vericfiacosd los alculos y asi poorfavor lo tengo que entegar hrao|Confirmación de revisión del estudiante.|Se distinguen la confirmación personal y las pruebas automáticas.|

Una limitación del análisis inicial fue que comparar el orden teórico de las fórmulas no resolvía por sí solo la elección de 5.4. La comparación con las medias diarias permite comprobar cuánto cambia el resultado al tratarlas como valores puntuales.
