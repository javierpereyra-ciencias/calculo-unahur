# Unidad 9 · Estudio completo de funciones

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-9.pdf)

Los números de ejercicio son los de la guía de problemas de Cálculo 2026. Las consignas están reformuladas. Intentá resolver cada ejercicio antes de abrir la solución.

## Lo que hay que saber

Cada función da una parte de la información:

| Se estudia | Si es positiva | Si es negativa |
|:-:|---|---|
| f | el gráfico está arriba del eje x | está abajo del eje x |
| f′ | f crece | f decrece |
| f″ | f es cóncava hacia arriba (∪) | f es cóncava hacia abajo (∩) |

**El método es siempre el mismo.** Se buscan los puntos donde la función estudiada se anula o no está definida. Esos puntos dividen la recta en intervalos, y en cada uno el signo no cambia. Alcanza con **probar un valor en cada intervalo**.

- **Extremo local:** punto del dominio donde $`f'`$ cambia de signo. Si pasa de $`+`$ a $`-`$ es un máximo, y si pasa de $`-`$ a $`+`$ es un mínimo.
- **Punto de inflexión:** punto del dominio donde $`f''`$ cambia de signo y $`f`$ es continua.
- **Asíntota vertical** $`x = a`$: algún límite lateral de $`f`$ en $`a`$ es infinito.
- **Asíntota horizontal** $`y = L`$: $`f`$ tiende a $`L`$ cuando $`x \to +\infty`$ o cuando $`x \to -\infty`$.

**Pasos de un estudio completo:** dominio, raíces y signo, asíntotas, $`f'`$, $`f''`$ y gráfico.

Los intervalos de crecimiento y de concavidad se escriben acá abiertos.

---

## Problemas básicos

### Ejercicio 9.1

Hallar las raíces y los conjuntos de positividad ($`C^+`$) y negatividad ($`C^-`$).

- **a)** $`f(x) = x^2 - 4`$
- **b)** $`f(x) = -2x + 6`$
- **c)** $`f(x) = x^3 - 9x`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Las tres son continuas, así que solo pueden cambiar de signo en una raíz. Buscamos las raíces y probamos un valor en cada intervalo.

**a)** $`x^2 - 4 = (x - 2)(x + 2)`$. Las raíces son $`-2`$ y $`2`$.

| Intervalo | Se prueba | Signo de f |
|:-:|:-:|:-:|
| (−∞, −2) | f(−3) = 5 | + |
| (−2, 2) | f(0) = −4 | − |
| (2, +∞) | f(3) = 5 | + |

- $`C^+ = (-\infty, -2) \cup (2, +\infty)`$
- $`C^- = (-2, 2)`$

**b)** $`-2x + 6 = 0`$ da $`x = 3`$. Es una recta decreciente: positiva antes de la raíz y negativa después.

- $`C^+ = (-\infty, 3)`$
- $`C^- = (3, +\infty)`$

**c)** $`x^3 - 9x = x(x - 3)(x + 3)`$. Las raíces son $`-3`$, $`0`$ y $`3`$.

| Intervalo | Se prueba | Signo de f |
|:-:|:-:|:-:|
| (−∞, −3) | f(−4) = −28 | − |
| (−3, 0) | f(−1) = 8 | + |
| (0, 3) | f(1) = −8 | − |
| (3, +∞) | f(4) = 28 | + |

- $`C^+ = (-3, 0) \cup (3, +\infty)`$
- $`C^- = (-\infty, -3) \cup (0, 3)`$

![Signo de las tres funciones](img/9-1-signos.png)

> **Error típico.** En **c)**, dividir la ecuación $`x^3 = 9x`$ por $`x`$ y perder la raíz $`x = 0`$.

</details>

### Ejercicio 9.2

Con el criterio de la primera derivada, hallar los intervalos de crecimiento y decrecimiento y clasificar los extremos locales.

- **a)** $`f(x) = x^2 - 6x + 8`$
- **b)** $`f(x) = -x^2 + 4x`$
- **c)** $`f(x) = x^3 - 3x^2`$
- **d)** $`f(x) = \frac{x^2}{2} - 2x + 1`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Derivar, buscar dónde se anula $`f'`$ y estudiar su signo a cada lado. El valor del extremo se calcula después con $`f`$, no con $`f'`$.

**a)** $`f'(x) = 2x - 6`$, que se anula en $`x = 3`$.

| Intervalo | Se prueba | f |
|:-:|:-:|:-:|
| (−∞, 3) | f′(0) = −6 | decrece |
| (3, +∞) | f′(4) = 2 | crece |

En $`x = 3`$ hay un **mínimo local**, de valor $`f(3) = 9 - 18 + 8 = -1`$.

**b)** $`f'(x) = -2x + 4`$, que se anula en $`x = 2`$.

| Intervalo | Se prueba | f |
|:-:|:-:|:-:|
| (−∞, 2) | f′(0) = 4 | crece |
| (2, +∞) | f′(3) = −2 | decrece |

En $`x = 2`$ hay un **máximo local**, de valor $`f(2) = -4 + 8 = 4`$.

**c)** $`f'(x) = 3x^2 - 6x = 3x(x - 2)`$, que se anula en $`0`$ y en $`2`$.

| Intervalo | Se prueba | f |
|:-:|:-:|:-:|
| (−∞, 0) | f′(−1) = 9 | crece |
| (0, 2) | f′(1) = −3 | decrece |
| (2, +∞) | f′(3) = 9 | crece |

En $`x = 0`$ hay un **máximo local**, de valor $`f(0) = 0`$. En $`x = 2`$ hay un **mínimo local**, de valor $`f(2) = 8 - 12 = -4`$.

**d)** $`f'(x) = x - 2`$, que se anula en $`x = 2`$.

| Intervalo | Se prueba | f |
|:-:|:-:|:-:|
| (−∞, 2) | f′(0) = −2 | decrece |
| (2, +∞) | f′(3) = 1 | crece |

En $`x = 2`$ hay un **mínimo local**, de valor $`f(2) = 2 - 4 + 1 = -1`$.

![Las cuatro funciones, con sus extremos marcados](img/9-2-extremos.png)

> **Error típico.** Escribir que $`f`$ crece en $`(-\infty, 0) \cup (2, +\infty)`$. En **c)** crece en cada intervalo por separado, pero no en la unión: $`f(0) = 0`$ es mayor que $`f(2\text{,}5) = -3\text{,}125`$. Conviene decir «crece en $`(-\infty, 0)`$ y en $`(2, +\infty)`$».

</details>

### Ejercicio 9.3

Con el criterio de la segunda derivada, analizar la concavidad y hallar los puntos de inflexión.

- **a)** $`f(x) = x^3 - 6x^2 + 9x`$
- **b)** $`f(x) = x^4 - 2x^3`$
- **c)** $`f(x) = -x^3 + 3x + 2`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Derivar dos veces y estudiar el signo de $`f''`$. Hay inflexión donde ese signo **cambia**.

**a)** $`f'(x) = 3x^2 - 12x + 9`$ y $`f''(x) = 6x - 12`$, que se anula en $`x = 2`$.

| Intervalo | Se prueba | Concavidad |
|:-:|:-:|:-:|
| (−∞, 2) | f″(0) = −12 | hacia abajo ∩ |
| (2, +∞) | f″(3) = 6 | hacia arriba ∪ |

Como $`f(2) = 8 - 24 + 18 = 2`$, el **punto de inflexión** es $`(2, 2)`$.

**b)** $`f'(x) = 4x^3 - 6x^2`$ y $`f''(x) = 12x^2 - 12x = 12x(x - 1)`$, que se anula en $`0`$ y en $`1`$.

| Intervalo | Se prueba | Concavidad |
|:-:|:-:|:-:|
| (−∞, 0) | f″(−1) = 24 | hacia arriba ∪ |
| (0, 1) | f″(0,5) = −3 | hacia abajo ∩ |
| (1, +∞) | f″(2) = 24 | hacia arriba ∪ |

Los **puntos de inflexión** son $`(0, 0)`$ y $`(1, -1)`$.

**c)** $`f'(x) = -3x^2 + 3`$ y $`f''(x) = -6x`$, que se anula en $`x = 0`$.

| Intervalo | Se prueba | Concavidad |
|:-:|:-:|:-:|
| (−∞, 0) | f″(−1) = 6 | hacia arriba ∪ |
| (0, +∞) | f″(1) = −6 | hacia abajo ∩ |

El **punto de inflexión** es $`(0, 2)`$.

![Las tres funciones, con la concavidad en dos colores](img/9-3-concavidad.png)

> **Error típico.** Creer que $`f''(a) = 0`$ ya alcanza para tener una inflexión. Con $`f(x) = x^4`$ se cumple $`f''(0) = 0`$, pero $`f''(x) = 12x^2`$ no cambia de signo y no hay inflexión.

</details>

### Ejercicio 9.4

Hacer el estudio completo: dominio, raíces, positividad y negatividad, crecimiento y decrecimiento, extremos, concavidad, inflexión y gráfico.

- **a)** $`f(x) = x^3 - 3x`$
- **b)** $`f(x) = -x^2 + 2x + 3`$
- **c)** $`f(x) = x^4 - 4x^2`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Juntar los tres ejercicios anteriores, en orden. Las tres funciones son polinomios: el dominio es $`ℝ`$ y no tienen asíntotas.

#### a) $`f(x) = x^3 - 3x`$

**Raíces y signo.** $`f(x) = x(x^2 - 3)`$. Las raíces son $`-\sqrt{3}`$, $`0`$ y $`\sqrt{3}`$, con $`\sqrt{3} \approx 1\text{,}73`$.

| Intervalo | Se prueba | Signo de f |
|:-:|:-:|:-:|
| (−∞, −√3) | f(−2) = −2 | − |
| (−√3, 0) | f(−1) = 2 | + |
| (0, √3) | f(1) = −2 | − |
| (√3, +∞) | f(2) = 2 | + |

**Crecimiento.** $`f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)`$, que se anula en $`-1`$ y en $`1`$.

| Intervalo | Se prueba | f |
|:-:|:-:|:-:|
| (−∞, −1) | f′(−2) = 9 | crece |
| (−1, 1) | f′(0) = −3 | decrece |
| (1, +∞) | f′(2) = 9 | crece |

Máximo local en $`(-1, 2)`$ y mínimo local en $`(1, -2)`$.

**Concavidad.** $`f''(x) = 6x`$. Es cóncava hacia abajo en $`(-\infty, 0)`$ y hacia arriba en $`(0, +\infty)`$. El punto de inflexión es $`(0, 0)`$.

![Gráfico de x³ − 3x](img/9-4a.png)

#### b) $`f(x) = -x^2 + 2x + 3`$

**Raíces y signo.** $`f(x) = -(x + 1)(x - 3)`$. Las raíces son $`-1`$ y $`3`$.

| Intervalo | Se prueba | Signo de f |
|:-:|:-:|:-:|
| (−∞, −1) | f(−2) = −5 | − |
| (−1, 3) | f(0) = 3 | + |
| (3, +∞) | f(4) = −5 | − |

**Crecimiento.** $`f'(x) = -2x + 2`$, que se anula en $`x = 1`$.

| Intervalo | Se prueba | f |
|:-:|:-:|:-:|
| (−∞, 1) | f′(0) = 2 | crece |
| (1, +∞) | f′(2) = −2 | decrece |

Máximo local en $`(1, 4)`$. No tiene mínimos.

**Concavidad.** $`f''(x) = -2`$, siempre negativa. Es cóncava hacia abajo en todo $`ℝ`$ y no tiene puntos de inflexión.

![Gráfico de −x² + 2x + 3](img/9-4b.png)

#### c) $`f(x) = x^4 - 4x^2`$

**Raíces y signo.** $`f(x) = x^2(x - 2)(x + 2)`$. Las raíces son $`-2`$, $`0`$ y $`2`$.

| Intervalo | Se prueba | Signo de f |
|:-:|:-:|:-:|
| (−∞, −2) | f(−3) = 45 | + |
| (−2, 0) | f(−1) = −3 | − |
| (0, 2) | f(1) = −3 | − |
| (2, +∞) | f(3) = 45 | + |

En $`x = 0`$ hay una raíz, pero **no cambia el signo**: el factor $`x^2`$ nunca es negativo. El gráfico toca el eje sin cruzarlo.

**Crecimiento.** $`f'(x) = 4x^3 - 8x = 4x(x^2 - 2)`$, que se anula en $`-\sqrt{2}`$, $`0`$ y $`\sqrt{2}`$, con $`\sqrt{2} \approx 1\text{,}41`$.

| Intervalo | Se prueba | f |
|:-:|:-:|:-:|
| (−∞, −√2) | f′(−2) = −16 | decrece |
| (−√2, 0) | f′(−1) = 4 | crece |
| (0, √2) | f′(1) = −4 | decrece |
| (√2, +∞) | f′(2) = 16 | crece |

Mínimos locales en $`(-\sqrt{2}, -4)`$ y $`(\sqrt{2}, -4)`$. Máximo local en $`(0, 0)`$.

**Concavidad.** $`f''(x) = 12x^2 - 8`$, que se anula cuando $`x^2 = \frac{2}{3}`$:

<div align="center">

$`\displaystyle x = \pm\sqrt{\frac{2}{3}} = \pm\frac{\sqrt{6}}{3} \approx \pm 0\text{,}82`$

</div>

| Intervalo | Se prueba | Concavidad |
|:-:|:-:|:-:|
| (−∞, −√6/3) | f″(−1) = 4 | hacia arriba ∪ |
| (−√6/3, √6/3) | f″(0) = −8 | hacia abajo ∩ |
| (√6/3, +∞) | f″(1) = 4 | hacia arriba ∪ |

La altura es la misma en los dos puntos, porque $`x^2 = \frac{2}{3}`$:

<div align="center">

$`\displaystyle f\left(\pm\frac{\sqrt{6}}{3}\right) = \frac{4}{9} - \frac{8}{3} = -\frac{20}{9} \approx -2\text{,}22`$

</div>

Los puntos de inflexión son $`\left(-\frac{\sqrt{6}}{3}, -\frac{20}{9}\right)`$ y $`\left(\frac{\sqrt{6}}{3}, -\frac{20}{9}\right)`$.

![Gráfico de x⁴ − 4x²](img/9-4c.png)

> **Error típico.** Suponer que en toda raíz la función cambia de signo. En **c)** no pasa en $`x = 0`$.

</details>

---

## Problemas avanzados

### Ejercicio 9.5

Hacer el estudio completo, incluyendo las asíntotas verticales y horizontales.

- **a)** $`f(x) = \frac{1}{x - 2}`$
- **b)** $`f(x) = \frac{x}{x + 1}`$
- **c)** $`f(x) = x \cdot e^x`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Si hay un punto fuera del dominio, también divide la recta en intervalos: ahí la función puede cambiar de signo, de crecimiento o de concavidad sin que nada se anule.

#### a) $`f(x) = \frac{1}{x - 2}`$

**Dominio.** $`ℝ - \{2\}`$.

**Raíces y signo.** No tiene raíces, porque el numerador es siempre $`1`$. Es negativa en $`(-\infty, 2)`$ y positiva en $`(2, +\infty)`$.

**Asíntotas.** Vertical en $`x = 2`$:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{x \to 2^-} \frac{1}{x - 2} = -\infty \\[6pt] \lim_{x \to 2^+} \frac{1}{x - 2} = +\infty \end{gathered}`$

</div>

Horizontal en $`y = 0`$, porque $`f`$ tiende a $`0`$ cuando $`x \to \pm\infty`$.

**Crecimiento.** Escribimos $`f(x) = (x - 2)^{-1}`$:

<div align="center">

$`\displaystyle f'(x) = -(x - 2)^{-2} = \frac{-1}{(x - 2)^2}`$

</div>

Es siempre negativa. $`f`$ decrece en $`(-\infty, 2)`$ y en $`(2, +\infty)`$, y no tiene extremos.

**Concavidad.**

<div align="center">

$`\displaystyle f''(x) = 2(x - 2)^{-3} = \frac{2}{(x - 2)^3}`$

</div>

Tiene el signo de $`x - 2`$: es cóncava hacia abajo en $`(-\infty, 2)`$ y hacia arriba en $`(2, +\infty)`$. No hay punto de inflexión, porque $`x = 2`$ no está en el dominio.

![Gráfico de 1/(x − 2)](img/9-5a.png)

#### b) $`f(x) = \frac{x}{x + 1}`$

**Dominio.** $`ℝ - \{-1\}`$.

**Raíces y signo.** La única raíz es $`x = 0`$. También hay que cortar en $`-1`$.

| Intervalo | Se prueba | Signo de f |
|:-:|:-:|:-:|
| (−∞, −1) | f(−2) = 2 | + |
| (−1, 0) | f(−0,5) = −1 | − |
| (0, +∞) | f(1) = 0,5 | + |

**Asíntotas.** Vertical en $`x = -1`$. El numerador tiende a $`-1`$ y el denominador a $`0`$:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{x \to -1^-} \frac{x}{x + 1} = +\infty \\[6pt] \lim_{x \to -1^+} \frac{x}{x + 1} = -\infty \end{gathered}`$

</div>

Horizontal en $`y = 1`$. Dividimos todo por $`x`$:

<div align="center">

$`\displaystyle \lim_{x \to \pm\infty} \frac{x}{x + 1} = \lim_{x \to \pm\infty} \frac{1}{1 + \frac{1}{x}} = 1`$

</div>

**Crecimiento.**

<div align="center">

$`\displaystyle f'(x) = \frac{1 \cdot (x + 1) - x \cdot 1}{(x + 1)^2} = \frac{1}{(x + 1)^2}`$

</div>

Es siempre positiva. $`f`$ crece en $`(-\infty, -1)`$ y en $`(-1, +\infty)`$, y no tiene extremos.

**Concavidad.**

<div align="center">

$`\displaystyle f''(x) = \frac{-2}{(x + 1)^3}`$

</div>

Tiene el signo contrario al de $`x + 1`$: es cóncava hacia arriba en $`(-\infty, -1)`$ y hacia abajo en $`(-1, +\infty)`$. No hay punto de inflexión, porque $`x = -1`$ no está en el dominio.

![Gráfico de x/(x + 1)](img/9-5b.png)

#### c) $`f(x) = x \cdot e^x`$

**Dominio.** $`ℝ`$.

**Raíces y signo.** Como $`e^x`$ es siempre positiva, $`f`$ tiene el signo de $`x`$. La raíz es $`0`$, es negativa en $`(-\infty, 0)`$ y positiva en $`(0, +\infty)`$.

**Asíntotas.** No hay verticales, porque es continua en todo $`ℝ`$. Hacia la derecha, los dos factores tienden a $`+\infty`$ y no hay asíntota:

<div align="center">

$`\displaystyle \lim_{x \to +\infty} x e^x = +\infty`$

</div>

Hacia la izquierda queda $`-\infty \cdot 0`$, que es indeterminado. Lo escribimos como cociente, que es $`\frac{-\infty}{+\infty}`$, y usamos la regla de L'Hôpital: se derivan por separado el numerador y el denominador.

<div align="center">

$`\displaystyle \lim_{x \to -\infty} x e^x = \lim_{x \to -\infty} \frac{x}{e^{-x}} = \lim_{x \to -\infty} \frac{1}{-e^{-x}} = 0`$

</div>

Hay una asíntota horizontal en $`y = 0`$, **solo hacia la izquierda**.

**Crecimiento.** Con la regla del producto:

<div align="center">

$`\displaystyle f'(x) = e^x + x e^x = (x + 1)e^x`$

</div>

Tiene el signo de $`x + 1`$. $`f`$ decrece en $`(-\infty, -1)`$ y crece en $`(-1, +\infty)`$. Hay un mínimo local en $`x = -1`$, de valor:

<div align="center">

$`\displaystyle f(-1) = -e^{-1} = -\frac{1}{e} \approx -0\text{,}37`$

</div>

**Concavidad.** Otra vez con la regla del producto:

<div align="center">

$`\displaystyle f''(x) = e^x + (x + 1)e^x = (x + 2)e^x`$

</div>

Tiene el signo de $`x + 2`$: es cóncava hacia abajo en $`(-\infty, -2)`$ y hacia arriba en $`(-2, +\infty)`$. El punto de inflexión está en $`x = -2`$, con altura:

<div align="center">

$`\displaystyle f(-2) = -2e^{-2} = -\frac{2}{e^2} \approx -0\text{,}27`$

</div>

![Gráfico de x por e a la x](img/9-5c.png)

> **Errores típicos.** En **a)** y **b)**, marcar un punto de inflexión sobre la asíntota: la concavidad cambia, pero ahí no hay ningún punto del gráfico. En **c)**, creer que una asíntota horizontal tiene que valer hacia los dos lados.

</details>

---

[← Volver al índice](../README.md)
