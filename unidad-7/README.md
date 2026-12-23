# Unidad 7 · Derivadas

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-7.pdf)

Los números de ejercicio son los de la guía de problemas de Cálculo 2026. Las consignas están reformuladas. Intentá resolver cada ejercicio antes de abrir la solución.

## Lo que hay que saber

La **derivada** de $`f`$ en $`a`$ es la pendiente de la recta tangente al gráfico en ese punto:

<div align="center">

$`\displaystyle f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}`$

</div>

- **Es derivable en** $`a`$ si ese límite existe y es un número. Si los límites laterales son distintos, no hay derivada: el gráfico tiene una punta.
- **Derivable implica continua**, pero no al revés.
- **Recta tangente en** $`a`$: $`y = f'(a)(x - a) + f(a)`$.
- **Recta normal en** $`a`$: es perpendicular a la tangente. Si $`f'(a) \neq 0`$, su pendiente es $`-\frac{1}{f'(a)}`$.

| Función | Derivada |
|:-:|:-:|
| $`x^n`$ | $`n x^{n-1}`$ |
| $`\sqrt{x}`$ | $`\frac{1}{2\sqrt{x}}`$ |
| $`e^x`$ | $`e^x`$ |
| $`\ln x`$ | $`\frac{1}{x}`$ |
| $`\sin x`$ | $`\cos x`$ |
| $`\cos x`$ | $`-\sin x`$ |

| Regla | Fórmula |
|---|:-:|
| Producto | $`(uv)' = u'v + uv'`$ |
| Cociente | $`\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}`$ |
| Cadena | $`(f(g(x)))' = f'(g(x)) \cdot g'(x)`$ |

---

## Problemas básicos

### Ejercicio 7.1

Se dan tres funciones de $`ℝ`$ en $`ℝ`$:

- $`f(x) = |x|`$
- $`g(x) = \begin{cases} 0 & \text{si } x < 0 \\ x & \text{si } x \geq 0 \end{cases}`$
- $`h(x) = \begin{cases} x^2 & \text{si } x \leq 0 \\ x & \text{si } x > 0 \end{cases}`$

Se pide:

- **a)** Probar que las tres son continuas en $`x_0 = 0`$.
- **b)** Estudiar si son derivables en $`x_0 = 0`$.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** En las tres, la fórmula cambia en $`0`$. Hay que mirar los dos lados: primero los límites de la función y después los del cociente incremental.

**a)** Las tres valen $`0`$ en $`x = 0`$. Falta ver que los dos límites laterales también dan $`0`$:

| Función | Por izquierda | Por derecha |
|:-:|:-:|:-:|
| f | −x → 0 | x → 0 |
| g | 0 → 0 | x → 0 |
| h | x² → 0 | x → 0 |

En los tres casos el límite existe y es igual al valor de la función, así que **las tres son continuas en 0**.

**b)** Como las tres valen $`0`$ en $`0`$, el cociente incremental es la función evaluada en $`t`$, dividida por $`t`$. Usamos $`t`$ para el incremento, porque $`h`$ ya es el nombre de una función.

**Para** $`f`$:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{t \to 0^-} \frac{-t}{t} = -1 \\[6pt] \lim_{t \to 0^+} \frac{t}{t} = 1 \end{gathered}`$

</div>

**Para** $`g`$:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{t \to 0^-} \frac{0}{t} = 0 \\[6pt] \lim_{t \to 0^+} \frac{t}{t} = 1 \end{gathered}`$

</div>

**Para** $`h`$:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{t \to 0^-} \frac{t^2}{t} = 0 \\[6pt] \lim_{t \to 0^+} \frac{t}{t} = 1 \end{gathered}`$

</div>

En las tres, los laterales son distintos: **ninguna es derivable en 0**.

![Las tres funciones, con una punta en el origen](img/7-1-puntas.png)

> **Error típico.** Pensar que, por ser continua, una función tiene que ser derivable. Estas tres son ejemplos de que no.

</details>

### Ejercicio 7.2

- **a)** Si $`f(x) = |x| + x`$, calcular $`f'(1)`$ y $`f'(2)`$.
- **b)** ¿Existe $`f'(0)`$?
- **c)** Si $`g(x) = x|x|`$, calcular $`g'(1)`$ y $`g'(-2)`$.
- **d)** ¿Existe $`g'(0)`$?

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Sacar el módulo escribiendo cada función en dos partes:

<div align="center">

$`\displaystyle f(x) = \begin{cases} 0 & \text{si } x < 0 \\ 2x & \text{si } x \geq 0 \end{cases}`$

</div>

<div align="center">

$`\displaystyle g(x) = \begin{cases} -x^2 & \text{si } x < 0 \\ x^2 & \text{si } x \geq 0 \end{cases}`$

</div>

**a)** Cerca de $`1`$ y de $`2`$ vale $`f(x) = 2x`$. Entonces $`f'(1) = 2`$ y $`f'(2) = 2`$.

**b) No existe.** Los laterales del cociente incremental son distintos:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{h \to 0^-} \frac{0 - 0}{h} = 0 \\[6pt] \lim_{h \to 0^+} \frac{2h - 0}{h} = 2 \end{gathered}`$

</div>

**c)** Cada punto se deriva con la fórmula que corresponde a su lado.

- Cerca de $`1`$: $`g(x) = x^2`$ y $`g'(x) = 2x`$, así que $`g'(1) = 2`$.
- Cerca de $`-2`$: $`g(x) = -x^2`$ y $`g'(x) = -2x`$, así que $`g'(-2) = 4`$.

**d) Sí existe, y vale 0.** Por definición:

<div align="center">

$`\displaystyle g'(0) = \lim_{h \to 0} \frac{h|h| - 0}{h} = \lim_{h \to 0} |h| = 0`$

</div>

> **Error típico.** Creer que toda función con un módulo tiene una punta. En $`g`$, las dos partes llegan a $`0`$ con la misma pendiente y se unen suavemente.

</details>

### Ejercicio 7.3

Para $`f(x) = x^2 + x`$:

- **a)** Hallar las rectas tangente y normal en $`x_0 = 2`$.
- **b)** Graficar la función y las dos rectas.
- **c)** Estimar $`f(2\text{,}3)`$ con la recta tangente.
- **d)** Hallar la recta tangente en $`x_0 = 2\text{,}2`$.
- **e)** Estimar $`f(2\text{,}3)`$ con esta nueva recta.
- **f)** Comparar las dos estimaciones.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Cerca del punto de tangencia, la recta tangente casi se confunde con la curva. Por eso sirve para estimar valores con una cuenta más simple.

**a)** Necesitamos un punto y una pendiente:

<div align="center">

$`\displaystyle \begin{gathered} f(2) = 6 \\[6pt] f'(x) = 2x + 1 \\[6pt] f'(2) = 5 \end{gathered}`$

</div>

*Tangente*, con pendiente $`5`$:

<div align="center">

$`\displaystyle y = 5(x - 2) + 6 = 5x - 4`$

</div>

*Normal*, con pendiente $`-\frac{1}{5}`$:

<div align="center">

$`\displaystyle y = -\frac{1}{5}(x - 2) + 6 = -\frac{1}{5}x + \frac{32}{5}`$

</div>

**b)** Las dos rectas pasan por el punto $`(2, 6)`$. Con la misma escala en los dos ejes se ve que son perpendiculares.

![La parábola con sus rectas tangente y normal en x = 2](img/7-3-tangente.png)

**c)** Reemplazamos $`x = 2\text{,}3`$ en la recta tangente:

<div align="center">

$`\displaystyle f(2\text{,}3) \approx 5 \cdot 2\text{,}3 - 4 = 7\text{,}5`$

</div>

**d)** Repetimos los pasos en $`2\text{,}2`$. El valor es $`f(2\text{,}2) = 4\text{,}84 + 2\text{,}2 = 7\text{,}04`$ y la pendiente, $`f'(2\text{,}2) = 5\text{,}4`$:

<div align="center">

$`\displaystyle y = 5\text{,}4\,(x - 2\text{,}2) + 7\text{,}04 = 5\text{,}4x - 4\text{,}84`$

</div>

**e)** Con la nueva recta:

<div align="center">

$`\displaystyle f(2\text{,}3) \approx 5\text{,}4 \cdot 2\text{,}3 - 4\text{,}84 = 7\text{,}58`$

</div>

**f)** El valor exacto es $`f(2\text{,}3) = 5\text{,}29 + 2\text{,}3 = 7\text{,}59`$.

| Tangente en | Estimación | Error | Distancia a 2,3 |
|:-:|:-:|:-:|:-:|
| 2 | 7,50 | 0,09 | 0,3 |
| 2,2 | 7,58 | 0,01 | 0,1 |

La segunda es mejor, porque $`2\text{,}2`$ está más cerca de $`2\text{,}3`$. En esta función, además, el error es exactamente el cuadrado de la distancia: al acercarse 3 veces, el error se achica 9 veces.

Las dos estimaciones quedan por debajo del valor exacto porque la parábola está siempre por encima de sus tangentes.

> **Error típico.** Usar $`f'(x_0)`$ como si fuera la ecuación de la recta. La derivada es solo la pendiente: falta hacerla pasar por el punto.

</details>

### Ejercicio 7.4

Calcular la derivada de cada función en su dominio.

- **a)** $`f(x) = 3x^5 - 4x^3 + 2x - 8`$
- **b)** $`f(x) = 2\sqrt{x} - \frac{3}{x^2}`$
- **c)** $`f(x) = (x^2 + 3)(5x - 1)`$
- **d)** $`f(x) = \frac{3x - 2}{2x + 1}`$
- **e)** $`f(x) = \frac{x^2 + 3x - 1}{x - 1}`$
- **f)** $`f(x) = e^x + \ln(x) - \sin(x)`$
- **g)** $`f(x) = x^3 \cdot \ln(x)`$
- **h)** $`f(x) = \sin(x) \cdot \cos(x)`$
- **i)** $`f(x) = (4x^2 - 7x)^5`$
- **j)** $`f(x) = e^{3x^2 + x}`$
- **k)** $`f(x) = \ln(x^4 + 1)`$
- **l)** $`f(x) = x^7 + 6x^3 - \cos^3(x)`$
- **m)** $`f(x) = \frac{e^{2x}}{x^2}`$
- **n)** $`f(x) = (e^x)^{x^2}`$
- **ñ)** $`f(x) = \begin{cases} x^2 & \text{si } x \leq 0 \\ x^3 & \text{si } x > 0 \end{cases}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Antes de derivar, mirar cuál es la **última operación** de la fórmula: si es una suma, se deriva cada término; si es un producto o un cociente, va su regla; si es una función aplicada a otra, va la cadena.

**a) Suma de potencias.** La derivada de una constante es cero:

<div align="center">

$`\displaystyle f'(x) = 15x^4 - 12x^2 + 2`$

</div>

**b) Potencias escondidas.** Escribimos $`f(x) = 2x^{1/2} - 3x^{-2}`$:

<div align="center">

$`\displaystyle \begin{aligned} f'(x) &= 2 \cdot \frac{1}{2} x^{-1/2} - 3 \cdot (-2) x^{-3} \\[6pt] &= \frac{1}{\sqrt{x}} + \frac{6}{x^3} \end{aligned}`$

</div>

**c) Producto.**

<div align="center">

$`\displaystyle \begin{aligned} f'(x) &= 2x(5x - 1) + (x^2 + 3) \cdot 5 \\[6pt] &= 10x^2 - 2x + 5x^2 + 15 \\[6pt] &= 15x^2 - 2x + 15 \end{aligned}`$

</div>

**d) Cociente.**

<div align="center">

$`\displaystyle \begin{aligned} f'(x) &= \frac{3(2x + 1) - (3x - 2) \cdot 2}{(2x + 1)^2} \\[6pt] &= \frac{6x + 3 - 6x + 4}{(2x + 1)^2} \\[6pt] &= \frac{7}{(2x + 1)^2} \end{aligned}`$

</div>

**e) Cociente.** El numerador de la derivada es:

<div align="center">

$`\displaystyle \begin{gathered} (2x + 3)(x - 1) - (x^2 + 3x - 1) \\[6pt] = 2x^2 + x - 3 - x^2 - 3x + 1 \\[6pt] = x^2 - 2x - 2 \end{gathered}`$

</div>

<div align="center">

$`\displaystyle f'(x) = \frac{x^2 - 2x - 2}{(x - 1)^2}`$

</div>

**f) Suma.** Se deriva cada término con la tabla:

<div align="center">

$`\displaystyle f'(x) = e^x + \frac{1}{x} - \cos(x)`$

</div>

**g) Producto.**

<div align="center">

$`\displaystyle \begin{aligned} f'(x) &= 3x^2 \ln(x) + x^3 \cdot \frac{1}{x} \\[6pt] &= x^2 \left(3\ln(x) + 1\right) \end{aligned}`$

</div>

**h) Producto.**

<div align="center">

$`\displaystyle \begin{aligned} f'(x) &= \cos(x)\cos(x) + \sin(x)(-\sin(x)) \\[6pt] &= \cos^2(x) - \sin^2(x) \end{aligned}`$

</div>

También se puede escribir como $`\cos(2x)`$.

**i) Cadena.** Por fuera, una potencia quinta; por dentro, $`4x^2 - 7x`$:

<div align="center">

$`\displaystyle f'(x) = 5(4x^2 - 7x)^4 \cdot (8x - 7)`$

</div>

**j) Cadena.** La exponencial queda igual y se multiplica por la derivada del exponente:

<div align="center">

$`\displaystyle f'(x) = e^{3x^2 + x} \cdot (6x + 1)`$

</div>

**k) Cadena.** Uno sobre lo de adentro, por la derivada de lo de adentro:

<div align="center">

$`\displaystyle f'(x) = \frac{1}{x^4 + 1} \cdot 4x^3 = \frac{4x^3}{x^4 + 1}`$

</div>

**l) Suma, con una cadena.** Como $`\cos^3(x) = (\cos x)^3`$, su derivada es:

<div align="center">

$`\displaystyle 3\cos^2(x) \cdot (-\sin(x)) = -3\cos^2(x)\sin(x)`$

</div>

En $`f`$ ese término está restando, y los dos signos menos se cancelan:

<div align="center">

$`\displaystyle f'(x) = 7x^6 + 18x^2 + 3\cos^2(x)\sin(x)`$

</div>

**m) Cociente, con una cadena.** La derivada de $`e^{2x}`$ es $`2e^{2x}`$:

<div align="center">

$`\displaystyle \begin{aligned} f'(x) &= \frac{2e^{2x} \cdot x^2 - e^{2x} \cdot 2x}{x^4} \\[6pt] &= \frac{2x\,e^{2x}(x - 1)}{x^4} \\[6pt] &= \frac{2e^{2x}(x - 1)}{x^3} \end{aligned}`$

</div>

**n) Primero, simplificar.** Potencia de una potencia: se multiplican los exponentes.

<div align="center">

$`\displaystyle f(x) = (e^x)^{x^2} = e^{x \cdot x^2} = e^{x^3}`$

</div>

<div align="center">

$`\displaystyle f'(x) = 3x^2 e^{x^3}`$

</div>

**ñ) Por partes.** Si $`x < 0`$, la derivada es $`2x`$. Si $`x > 0`$, es $`3x^2`$. En $`x = 0`$ hay que usar la definición, con $`f(0) = 0`$:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{h \to 0^-} \frac{h^2}{h} = 0 \\[6pt] \lim_{h \to 0^+} \frac{h^3}{h} = 0 \end{gathered}`$

</div>

Los laterales coinciden, así que $`f'(0) = 0`$ y la función es derivable en todo $`ℝ`$:

<div align="center">

$`\displaystyle f'(x) = \begin{cases} 2x & \text{si } x \leq 0 \\ 3x^2 & \text{si } x > 0 \end{cases}`$

</div>

> **Errores típicos.** Derivar un producto multiplicando las derivadas. Olvidar la derivada de adentro en la cadena, por ejemplo en **i)**, y escribir solo $`5(4x^2 - 7x)^4`$. En **n)**, leer $`(e^x)^{x^2}`$ como $`e^{x + x^2}`$.

</details>

---

## Problemas avanzados

### Ejercicio 7.5

Hallar $`a`$ y $`b`$ para que $`f : ℝ \to ℝ`$ sea derivable en todo $`ℝ`$.

- **a)** $`f(x) = \begin{cases} ax + b & \text{si } x < 1 \\ 3x^2 + x - 1 & \text{si } x \geq 1 \end{cases}`$
- **b)** $`f(x) = \begin{cases} ax + b & \text{si } x \geq 2 \\ \frac{x}{x - 3} & \text{si } x < 2 \end{cases}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Fuera del punto de unión no hay problemas. En la unión hacen falta dos condiciones: que las dos partes **lleguen a la misma altura**, para que sea continua, y que lleguen **con la misma pendiente**. Son dos ecuaciones para dos incógnitas.

**a)** La unión está en $`x = 1`$.

*Misma altura:* a la derecha, $`3 \cdot 1^2 + 1 - 1 = 3`$. A la izquierda, $`a + b`$. Entonces $`a + b = 3`$.

*Misma pendiente:* a la derecha la derivada es $`6x + 1`$, que en $`1`$ vale $`7`$. A la izquierda es $`a`$. Entonces $`a = 7`$.

Reemplazando, $`b = 3 - 7 = -4`$. **Respuesta:** $`a = 7`$ y $`b = -4`$.

**b)** La unión está en $`x = 2`$. La fracción no trae problemas: su denominador se anula en $`3`$, y ahí se usa la otra fórmula.

*Misma altura:* a la izquierda, $`\frac{2}{2 - 3} = -2`$. A la derecha, $`2a + b`$. Entonces $`2a + b = -2`$.

*Misma pendiente:* derivamos la fracción.

<div align="center">

$`\displaystyle \left(\frac{x}{x - 3}\right)' = \frac{1 \cdot (x - 3) - x \cdot 1}{(x - 3)^2} = \frac{-3}{(x - 3)^2}`$

</div>

En $`x = 2`$ vale $`-3`$. Entonces $`a = -3`$.

Reemplazando, $`b = -2 - 2 \cdot (-3) = 4`$. **Respuesta:** $`a = -3`$ y $`b = 4`$.

![Las dos funciones, con las partes unidas suavemente](img/7-5-union.png)

*Verificación:* en **a)**, la recta $`7x - 4`$ vale $`3`$ en $`x = 1`$. En **b)**, la recta $`-3x + 4`$ vale $`-2`$ en $`x = 2`$.

> **Error típico.** Igualar solo las derivadas. Si las alturas no coinciden hay un salto, y la función ni siquiera es continua.

</details>

### Ejercicio 7.6

Decidir si cada afirmación es verdadera o falsa, y justificar.

- **a)** Si $`y = -2x + 3`$ es la recta tangente al gráfico de $`f`$ en $`x = 1`$, entonces $`f(1) = 2`$ y $`f'(1) = -2`$.
- **b)** Si $`f`$ es derivable en $`x = 2`$ y $`\lim_{x \to 2} \frac{f(x) - 8}{x - 2} = f'(2)`$, entonces $`\lim_{x \to 2} f(x) - 7 = 1`$.
- **c)** Si $`f`$ es derivable en un intervalo $`A`$ y no tiene raíces, entonces $`f(x) > 0`$ para todo $`x \in A`$.
- **d)** Si $`f'(2) = g'(2)`$, entonces $`f`$ y $`g`$ tienen la misma recta tangente en $`x = 2`$.
- **e)** La función $`f : ℝ \to ℝ`$, $`f(x) = |x^2|`$, es derivable en $`ℝ - \{0\}`$.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Una recta tangente guarda dos datos: la pendiente, que es la derivada, y el punto de contacto, que es el valor de la función.

**a) Falsa.** La pendiente está bien: $`f'(1) = -2`$. Pero la recta y la función coinciden en el punto de tangencia, así que:

<div align="center">

$`\displaystyle f(1) = -2 \cdot 1 + 3 = 1`$

</div>

Es $`1`$, no $`2`$.

**b) Verdadera.** El cociente tiene límite finito y su denominador tiende a $`0`$. Entonces el numerador también tiende a $`0`$:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{x \to 2} (f(x) - 8) = \lim_{x \to 2} \frac{f(x) - 8}{x - 2} \cdot (x - 2) \\[6pt] = f'(2) \cdot 0 = 0 \end{gathered}`$

</div>

Por lo tanto $`\lim_{x \to 2} f(x) = 8`$, y al restarle $`7`$ da $`1`$.

**c) Falsa.** $`f(x) = -1`$ es derivable en cualquier intervalo, no tiene raíces y es siempre negativa.

Lo que sí se puede asegurar es que $`f`$ **no cambia de signo** en $`A`$. Es derivable y por lo tanto continua, y si cambiara de signo tendría una raíz por Bolzano.

**d) Falsa.** Las rectas tienen la misma pendiente, pero pueden pasar por puntos distintos. Con $`f(x) = x`$ y $`g(x) = x + 1`$ se cumple $`f'(2) = g'(2) = 1`$, y las tangentes son $`y = x`$ e $`y = x + 1`$: paralelas y distintas.

**e) Verdadera.** Como $`x^2`$ nunca es negativo, $`|x^2| = x^2`$. Es derivable en todo $`ℝ`$, y en particular en $`ℝ - \{0\}`$.

La afirmación es cierta, pero se queda corta: **también es derivable en 0**, con $`f'(0) = 0`$. Si se la lee como «es derivable *solamente* en $`ℝ - \{0\}`$», sería falsa. Conviene aclararlo al responder.

**Respuestas:**

| a | b | c | d | e |
|:-:|:-:|:-:|:-:|:-:|
| F | V | F | F | V |

> **Error típico.** En **e)**, ver un módulo y suponer que hay una punta en $`0`$. Eso pasa con $`|x|`$, pero no con $`|x^2|`$.

</details>

---

[← Volver al índice](../README.md)
