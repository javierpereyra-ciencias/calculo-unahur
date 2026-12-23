# Unidad 8 · Teoremas con derivadas

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-8.pdf)

Los números de ejercicio son los de la guía de problemas de Cálculo 2026. Las consignas están reformuladas. Intentá resolver cada ejercicio antes de abrir la solución.

## Lo que hay que saber

Los dos teoremas piden que $`f`$ sea **continua en** $`[a, b]`$ y **derivable en** $`(a, b)`$.

- **Teorema de Rolle:** si además $`f(a) = f(b)`$, entonces existe al menos un $`c \in (a, b)`$ con $`f'(c) = 0`$. En algún punto intermedio la tangente es horizontal.
- **Teorema de Lagrange**, o del valor medio: existe al menos un $`c \in (a, b)`$ tal que:

<div align="center">

$`\displaystyle f'(c) = \frac{f(b) - f(a)}{b - a}`$

</div>

En algún punto intermedio, la tangente es paralela a la recta que une los extremos del gráfico.

**Cómo leerlos:**

- Las *hipótesis* son lo que hay que verificar antes. La *tesis* es lo que el teorema asegura después.
- Aseguran que hay **al menos un** $`c`$. Puede haber más.
- Si falla una hipótesis, el teorema no dice nada: el $`c`$ puede existir o no.

---

## Problemas básicos

### Ejercicio 8.1

- **a)** Probar que $`f(x) = x^3 - 9x^2 + 20x - 12`$ cumple las hipótesis de Rolle en $`[0, 4]`$ y hallar un $`c`$ de la tesis.
- **b)** Probar que $`f(x) = \ln(x)`$ cumple las hipótesis de Lagrange en $`[1, e]`$ y hallar un $`c`$ de la tesis.
- **c)** Para $`f(x) = x^{2/3} - 1`$, mostrar que $`f(1) = f(-1) = 0`$ pero $`f'`$ no se anula en $`(-1, 1)`$. ¿Qué hipótesis de Rolle falla?
- **d)** Para $`f(x) = \frac{x}{x - 1}`$, mostrar que $`f(0) = 0`$, que $`f(2) = 2`$ y que no hay ningún $`c \in (0, 2)`$ con $`f'(c) = 1`$. ¿Qué hipótesis de Lagrange falla?

> **Sobre el inciso d.** En la guía de 2026 la función figura como $`x`$ dividido por $`\frac{x}{x - 1}`$. Así escrita no está definida en $`0`$, y en $`2`$ vale $`1`$, de modo que no cumple lo que pide el enunciado. Con $`\frac{x}{x - 1}`$ se cumple todo, y por eso se resuelve así.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Primero se verifican las hipótesis, una por una. Después se deriva y se despeja $`c`$, controlando que esté **dentro** del intervalo.

**a)** Las hipótesis:

- *Continua en* $`[0, 4]`$ *y derivable en* $`(0, 4)`$: se cumple, porque es un polinomio.
- *Mismo valor en los extremos:* $`f(0) = -12`$ y $`f(4) = 64 - 144 + 80 - 12 = -12`$. Se cumple.

Buscamos dónde se anula la derivada:

<div align="center">

$`\displaystyle f'(x) = 3x^2 - 18x + 20 = 0`$

</div>

<div align="center">

$`\displaystyle \begin{aligned} x &= \frac{18 \pm \sqrt{324 - 240}}{6} \\[6pt] &= \frac{18 \pm \sqrt{84}}{6} = 3 \pm \frac{\sqrt{21}}{3} \end{aligned}`$

</div>

Los valores son $`x \approx 1\text{,}47`$ y $`x \approx 4\text{,}53`$. El segundo queda fuera de $`(0, 4)`$. Entonces:

<div align="center">

$`\displaystyle c = 3 - \frac{\sqrt{21}}{3} \approx 1\text{,}47`$

</div>

**b)** Las hipótesis: el logaritmo es continuo y derivable en todos los positivos, y $`[1, e]`$ está incluido ahí. Se cumplen.

La pendiente entre los extremos es:

<div align="center">

$`\displaystyle \frac{\ln(e) - \ln(1)}{e - 1} = \frac{1 - 0}{e - 1} = \frac{1}{e - 1}`$

</div>

Como $`f'(x) = \frac{1}{x}`$, hay que resolver $`\frac{1}{c} = \frac{1}{e - 1}`$:

<div align="center">

$`\displaystyle c = e - 1 \approx 1\text{,}718`$

</div>

*Verificación:* $`1 < 1\text{,}718 < e \approx 2\text{,}718`$, así que está dentro del intervalo.

![Los puntos c de los incisos a y b](img/8-1-rolle-lagrange.png)

**c)** Escribimos $`x^{2/3} = \sqrt[3]{x^2}`$, que está definida en todo $`ℝ`$. En los dos extremos, $`\sqrt[3]{1} - 1 = 0`$.

Para $`x \neq 0`$, la derivada es:

<div align="center">

$`\displaystyle f'(x) = \frac{2}{3} x^{-1/3} = \frac{2}{3\sqrt[3]{x}}`$

</div>

El numerador es siempre $`2`$, así que nunca se anula. Falta ver qué pasa en $`x = 0`$, con la definición:

<div align="center">

$`\displaystyle \frac{f(h) - f(0)}{h} = \frac{h^{2/3}}{h} = \frac{1}{\sqrt[3]{h}}`$

</div>

Tiende a $`+\infty`$ por derecha y a $`-\infty`$ por izquierda: $`f'(0)`$ no existe.

**La hipótesis que falla** es que sea derivable en todo $`(-1, 1)`$, porque no lo es en $`0`$. Las otras dos se cumplen: es continua en $`[-1, 1]`$ y vale lo mismo en los extremos.

**d)** Los valores pedidos: $`f(0) = \frac{0}{-1} = 0`$ y $`f(2) = \frac{2}{1} = 2`$. La pendiente entre los extremos es:

<div align="center">

$`\displaystyle \frac{f(2) - f(0)}{2 - 0} = \frac{2}{2} = 1`$

</div>

Pero la derivada es:

<div align="center">

$`\displaystyle f'(x) = \frac{1 \cdot (x - 1) - x \cdot 1}{(x - 1)^2} = \frac{-1}{(x - 1)^2}`$

</div>

Es negativa en todo su dominio, así que nunca puede valer $`1`$.

**La hipótesis que falla** es la continuidad en $`[0, 2]`$: la función ni siquiera está definida en $`x = 1`$, donde tiene una asíntota vertical. Por lo mismo, tampoco es derivable en todo $`(0, 2)`$.

![Las funciones de los incisos c y d, donde falla una hipótesis](img/8-1-fallas.png)

> **Error típico.** En **a)**, dar los dos valores de $`c`$ sin mirar el intervalo. En **c)** y **d)**, decir que «falla el teorema»: el teorema es correcto, lo que falla es una hipótesis.

</details>

---

## Problemas avanzados

### Ejercicio 8.2

Sea $`f(x) = x(x + 1)(x + 2)(x + 3)`$. Demostrar, sin derivar, que la ecuación $`f'(x) = 0`$ tiene exactamente tres soluciones reales.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** «Exactamente tres» son dos afirmaciones: que hay **al menos** tres y que hay **a lo sumo** tres. La primera sale de Rolle y la segunda, del grado.

**Al menos tres.** La función está factorizada, y sus raíces se leen directamente: $`-3`$, $`-2`$, $`-1`$ y $`0`$.

Es un polinomio, así que es continua y derivable en todo $`ℝ`$. Además vale $`0`$ en las cuatro raíces. Entonces se puede aplicar Rolle en cada intervalo entre raíces vecinas:

| Intervalo | Rolle asegura |
|:-:|:-:|
| [−3, −2] | un cero de f′ en (−3, −2) |
| [−2, −1] | un cero de f′ en (−2, −1) |
| [−1, 0] | un cero de f′ en (−1, 0) |

Los tres intervalos abiertos no se tocan, así que son tres soluciones **distintas**.

**A lo sumo tres.** Al multiplicar los cuatro factores, el término de mayor grado es $`x^4`$. La derivada de un polinomio de grado 4 es un polinomio de grado 3, y un polinomio de grado 3 tiene como máximo tres raíces reales.

Juntando las dos partes, $`f'(x) = 0`$ tiene **exactamente tres** soluciones reales.

![La función, con sus cuatro raíces y tres tangentes horizontales](img/8-2-tres-soluciones.png)

*Verificación:* calculadas con computadora, las soluciones son aproximadamente $`-2\text{,}618`$, $`-1\text{,}5`$ y $`-0\text{,}382`$, una en cada intervalo.

> **Error típico.** Aplicar Rolle tres veces y dar por terminada la demostración. Con eso solo se prueba que hay tres o más.

</details>

### Ejercicio 8.3

Decidir si cada afirmación es verdadera o falsa. Justificar, con un contraejemplo si es falsa.

- **a)** Si $`f`$ es continua en $`[0, 4]`$, derivable en $`(0, 4)`$ y $`f(0) = f(4)`$, entonces hay un único $`c \in (0, 4)`$ con $`f'(c) = 0`$.
- **b)** Si $`f, g : [a, b] \to ℝ`$ cumplen $`f'(x) = g'(x)`$ para todo $`x \in (a, b)`$, entonces $`f(x) = g(x)`$ para todo $`x \in (a, b)`$.
- **c)** Si $`f(a) = f(b)`$, entonces hay un $`c \in (a, b)`$ con $`f'(c) = 0`$.
- **d)** Si $`f`$ es derivable en $`c \in (a, b)`$ y $`f'(c) = 0`$, entonces $`f`$ tiene un extremo local en $`c`$.
- **e)** Si $`f'(x) > 0`$ para todo $`x \in ℝ`$, entonces $`f(a) < f(b)`$ siempre que $`a < b`$.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Comparar cada afirmación con el teorema al que se parece y buscar qué cambió: una hipótesis que falta, un «único» que sobra o una implicación leída al revés.

**a) Falsa.** Rolle asegura que hay *al menos* uno, no que sea único. Un contraejemplo:

<div align="center">

$`\displaystyle f(x) = x(x - 2)(x - 4) = x^3 - 6x^2 + 8x`$

</div>

Es un polinomio y $`f(0) = f(4) = 0`$. Su derivada es $`f'(x) = 3x^2 - 12x + 8`$, que se anula en dos puntos de $`(0, 4)`$:

<div align="center">

$`\displaystyle x = 2 \pm \frac{2\sqrt{3}}{3} \approx 0\text{,}85 \; \text{ y } \; 3\text{,}15`$

</div>

Otro ejemplo, todavía más simple, es una función constante: su derivada se anula en todos los puntos.

**b) Falsa.** $`f(x) = x`$ y $`g(x) = x + 1`$ tienen la misma derivada, $`1`$, pero son distintas en todos los puntos.

Lo que sí es cierto es que $`f`$ y $`g`$ difieren en una constante en $`(a, b)`$. La derivada de $`f - g`$ es cero, y por Lagrange una función con derivada cero en un intervalo es constante.

**c) Falsa.** Es la tesis de Rolle, pero faltan las otras hipótesis. Con $`f(x) = |x|`$ en $`[-1, 1]`$ se cumple $`f(-1) = f(1) = 1`$. Sin embargo, la derivada vale $`-1`$ a la izquierda de $`0`$, vale $`1`$ a la derecha y en $`0`$ no existe. Nunca es cero.

**d) Falsa.** Con $`f(x) = x^3`$ y $`c = 0`$ se cumple $`f'(0) = 0`$. Pero $`f`$ es negativa a la izquierda de $`0`$ y positiva a la derecha, así que en $`0`$ no hay máximo ni mínimo.

La que vale es la recíproca: si hay un extremo local en $`c \in (a, b)`$ y $`f`$ es derivable ahí, entonces $`f'(c) = 0`$.

![Contraejemplos de los incisos a, c y d](img/8-3-contraejemplos.png)

**e) Verdadera.** Tomemos $`a < b`$. Como $`f`$ es derivable en todo $`ℝ`$, también es continua, y se puede aplicar Lagrange en $`[a, b]`$. Existe un $`c \in (a, b)`$ tal que:

<div align="center">

$`\displaystyle f(b) - f(a) = f'(c) \cdot (b - a)`$

</div>

Los dos factores de la derecha son positivos: $`f'(c) > 0`$ por hipótesis y $`b - a > 0`$ porque $`a < b`$. Entonces $`f(b) - f(a) > 0`$, es decir, $`f(a) < f(b)`$.

**Respuestas:**

| a | b | c | d | e |
|:-:|:-:|:-:|:-:|:-:|
| F | F | F | F | V |

> **Error típico.** En **e)**, justificar con «si la derivada es positiva, la función crece». Es justamente lo que hay que demostrar, y la herramienta para hacerlo es Lagrange.

</details>

---

[← Volver al índice](../README.md)
