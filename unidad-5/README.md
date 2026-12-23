# Unidad 5 · Límites

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-5.pdf)

Los números de ejercicio son los de la guía de problemas de Cálculo 2026. Las consignas están reformuladas. Intentá resolver cada ejercicio antes de abrir la solución.

## Lo que hay que saber

Decir que $`\lim_{x \to a} f(x) = L`$ significa que $`f(x)`$ se acerca a $`L`$ tanto como queramos, si tomamos $`x`$ suficientemente cerca de $`a`$. **No importa cuánto vale $`f(a)`$**, ni si existe.

- **Límites laterales:** $`x \to a^+`$ es acercarse por la derecha y $`x \to a^-`$, por la izquierda. Si los dos existen y son distintos, el límite no existe.
- **Primer paso, siempre:** reemplazar $`x`$ por $`a`$ y mirar qué da.

| Al reemplazar queda | Qué hacer |
|---|---|
| Un número | Si la función es una de las habituales y está definida ahí, ese es el límite |
| $`\frac{0}{0}`$ | Indeterminado: factorizar y simplificar, o multiplicar por el conjugado |
| $`\frac{\infty}{\infty}`$ | Indeterminado: dividir todo por la mayor potencia del denominador |
| $`\infty - \infty`$ | Indeterminado: si hay raíces, multiplicar por el conjugado |
| $`\frac{k}{0}`$, con $`k \neq 0`$ | No hay límite finito: mirar el signo a cada lado |

**Conjugado:** $`(\sqrt{A} - B)(\sqrt{A} + B) = A - B^2`$. Sirve para sacar raíces.

---

## Problemas básicos

### Ejercicio 5.1

Se sabe que $`\lim_{x \to 1} f(x) = 5`$, $`\lim_{x \to 1} g(x) = -7`$ y $`\lim_{x \to 1} h(x) = 0`$. Calcular:

- **a)** $`\displaystyle \lim_{x \to 1} \left(\frac{h(x) + g(x)h(x)}{f(x)} + 8\,(f(x))^2\right)`$
- **b)** $`\displaystyle \lim_{x \to 1} \left((f(x))^{g(x)} + (f(x))^{h(x)}\right)`$
- **c)** $`\displaystyle \lim_{x \to 1} \frac{f(x)}{h(x)}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** El límite de una suma, un producto o un cociente es la suma, el producto o el cociente de los límites. En el cociente, el límite del denominador no puede ser cero.

**a)** El denominador tiende a $`5`$, que no es cero. Reemplazamos cada función por su límite:

<div align="center">

$`\displaystyle \frac{0 + (-7) \cdot 0}{5} + 8 \cdot 5^2 = 0 + 200 = 200`$

</div>

**b)** La base tiende a $`5`$, que es positivo, así que también se puede reemplazar en las potencias:

<div align="center">

$`\displaystyle \begin{aligned} 5^{-7} + 5^0 &= \frac{1}{78\,125} + 1 \\[6pt] &= \frac{78\,126}{78\,125} \approx 1\text{,}0000128 \end{aligned}`$

</div>

**c)** Acá no se puede usar la regla del cociente, porque el denominador tiende a cero. El numerador se acerca a $`5`$ y se divide por números cada vez más chicos, así que el cociente **crece sin límite en valor absoluto**. No hay límite finito. (Suponemos que $`h`$ no se anula cerca de $`1`$; si no, el cociente ni siquiera estaría definido.)

El signo no se puede saber con estos datos: depende de $`h`$. Tres ejemplos con $`f(x) = 5`$:

- si $`h(x) = (x - 1)^2`$, que es positiva cerca de 1, el límite es $`+\infty`$
- si $`h(x) = -(x - 1)^2`$, que es negativa cerca de 1, el límite es $`-\infty`$
- si $`h(x) = x - 1`$, da $`+\infty`$ por derecha y $`-\infty`$ por izquierda

> **Error típico.** En **c)**, responder $`+\infty`$ sin aclarar nada. Para eso haría falta saber que $`h`$ es positiva cerca de $`1`$.

</details>

### Ejercicio 5.2

Dar dos ejemplos de funciones que no tengan límite en $`x_0 = 2`$.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Hay dos maneras simples de que un límite no exista: que la función dé un salto o que se dispare.

**Ejemplo 1, con un salto:**

<div align="center">

$`\displaystyle f(x) = \begin{cases} 0 & \text{si } x < 2 \\ 1 & \text{si } x \geq 2 \end{cases}`$

</div>

Por izquierda tiende a $`0`$ y por derecha tiende a $`1`$. Como son distintos, el límite no existe.

**Ejemplo 2, con una asíntota vertical:**

<div align="center">

$`\displaystyle g : ℝ - \{2\} \to ℝ, \quad g(x) = \frac{1}{x - 2}`$

</div>

Por derecha, $`x - 2`$ es positivo y muy chico, y $`g(x)`$ tiende a $`+\infty`$. Por izquierda es negativo, y $`g(x)`$ tiende a $`-\infty`$.

![Una función con un salto y otra con una asíntota en x = 2](img/5-2-sin-limite.png)

> **Error típico.** Dar una función que no está definida en $`2`$ y creer que con eso alcanza. Por ejemplo, $`\frac{x^2 - 4}{x - 2}`$ no está definida en $`2`$, pero su límite existe y vale $`4`$.

</details>

### Ejercicio 5.3

Dar dos ejemplos de funciones con límites laterales finitos y distintos cuando $`x \to 5`$.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Elegir dos fórmulas que lleguen a alturas distintas en $`x = 5`$ y pegarlas ahí.

**Ejemplo 1:**

<div align="center">

$`\displaystyle f(x) = \begin{cases} x & \text{si } x < 5 \\ x + 2 & \text{si } x \geq 5 \end{cases}`$

</div>

<div align="center">

$`\displaystyle \lim_{x \to 5^-} f(x) = 5 \qquad\qquad \lim_{x \to 5^+} f(x) = 7`$

</div>

**Ejemplo 2:**

<div align="center">

$`\displaystyle g : ℝ - \{5\} \to ℝ, \quad g(x) = \frac{|x - 5|}{x - 5}`$

</div>

Si $`x > 5`$, entonces $`|x - 5| = x - 5`$ y el cociente vale $`1`$. Si $`x < 5`$, entonces $`|x - 5| = -(x - 5)`$ y vale $`-1`$:

<div align="center">

$`\displaystyle \lim_{x \to 5^-} g(x) = -1 \qquad\qquad \lim_{x \to 5^+} g(x) = 1`$

</div>

> **Error típico.** Usar $`\frac{1}{x - 5}`$. Sus límites laterales son infinitos, y el ejercicio pide que los dos sean números.

</details>

### Ejercicio 5.4

Sean $`f : ℝ \to ℝ, \; f(x) = (x - 5)(x - 3)`$ y $`g : ℝ_{\geq 0} \to ℝ, \; g(x) = \sqrt{x}`$. Calcular, si es posible:

- **a)** $`\displaystyle \lim_{x \to 5} g(f(x))`$
- **b)** $`\displaystyle \lim_{x \to 5} f(g(x))`$
- **c)** $`\displaystyle \lim_{x \to 4} g(f(x))`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Antes de calcular, ver dónde está definida la composición. Para que exista $`g(f(x)) = \sqrt{(x - 5)(x - 3)}`$ hace falta que $`f(x) \geq 0`$.

La parábola $`f`$ tiene raíces $`3`$ y $`5`$ y es negativa entre ellas. Entonces $`g(f(x))`$ está definida solo si $`x \leq 3`$ o $`x \geq 5`$.

![Gráfico de g(f(x)), que no existe entre 3 y 5](img/5-4-composicion.png)

**a)** Por derecha se puede calcular:

<div align="center">

$`\displaystyle \lim_{x \to 5^+} \sqrt{(x - 5)(x - 3)} = \sqrt{0 \cdot 2} = 0`$

</div>

Por izquierda no, porque la función no está definida. Por ejemplo, $`f(4\text{,}9) = -0\text{,}19`$ y no tiene raíz cuadrada real.

**Respuesta:** el límite por derecha es $`0`$ y no hay límite por izquierda. Lo que se concluye depende de la definición que se use:

- si se exige que existan los dos laterales, **el límite no existe**
- si solo se consideran los $`x`$ del dominio, **el límite es 0**

Las dos convenciones aparecen en los libros. Fijate cuál usan en tu curso y aclarala al responder.

**b)** Cerca de $`5`$ la raíz no tiene problemas, y $`f`$ es un polinomio. Alcanza con reemplazar:

<div align="center">

$`\displaystyle \lim_{x \to 5} f\left(\sqrt{x}\right) = (\sqrt{5} - 5)(\sqrt{5} - 3)`$

</div>

<div align="center">

$`\displaystyle = 5 - 3\sqrt{5} - 5\sqrt{5} + 15 = 20 - 8\sqrt{5} \approx 2\text{,}11`$

</div>

**c) No es posible.** $`f(4) = (-1) \cdot 1 = -1`$, y $`f`$ es negativa en todo el intervalo $`(3, 5)`$. Cerca de $`4`$, de ningún lado, hay valores donde calcular $`g(f(x))`$.

> **Error típico.** En **a)**, reemplazar, obtener $`\sqrt{0} = 0`$ y no mirar el dominio.

</details>

### Ejercicio 5.5

De una función $`f`$ se sabe que $`1 < f(x) < 2`$ para todo $`x`$ de su dominio. Calcular:

- **a)** $`\displaystyle \lim_{x \to +\infty} f(x) \cdot x^5`$
- **b)** $`\displaystyle \lim_{x \to +\infty} f(x) \cdot \frac{1}{x}`$
- **c)** $`\displaystyle \lim_{x \to 5} f(x) \cdot (x - 5)^2`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** No conocemos $`f`$ y puede no tener límite, pero está encerrada entre 1 y 2. Multiplicamos la desigualdad por el otro factor y comparamos. Suponemos que el dominio de $`f`$ permite tomar cada límite.

**a)** Si $`x > 0`$, entonces $`x^5 > 0`$ y la desigualdad no cambia de sentido:

<div align="center">

$`\displaystyle f(x) \cdot x^5 > 1 \cdot x^5 = x^5`$

</div>

Como $`x^5`$ tiende a $`+\infty`$ y nuestra función es todavía mayor, **el límite es** $`+\infty`$.

**b)** Si $`x > 0`$, multiplicamos por $`\frac{1}{x}`$, que es positivo:

<div align="center">

$`\displaystyle \frac{1}{x} < f(x) \cdot \frac{1}{x} < \frac{2}{x}`$

</div>

Los dos extremos tienden a $`0`$. Por el teorema del sándwich, **el límite es 0**.

**c)** Si $`x \neq 5`$, entonces $`(x - 5)^2 > 0`$:

<div align="center">

$`\displaystyle (x - 5)^2 < f(x) \cdot (x - 5)^2 < 2(x - 5)^2`$

</div>

Otra vez los dos extremos tienden a $`0`$, así que **el límite es 0**.

![Una función encerrada entre dos parábolas cerca de x = 5](img/5-5-sandwich.png)

En el gráfico se usa como ejemplo una $`f`$ que oscila cada vez más rápido y no tiene límite en $`5`$. El producto igual tiende a cero.

> **Error típico.** Escribir $`\lim f(x) \cdot \lim (x - 5)^2`$. Esa regla exige que el límite de $`f`$ exista, y no lo sabemos.

</details>

### Ejercicio 5.6

Calcular los límites, salvando las indeterminaciones.

- **a)** $`\displaystyle \lim_{x \to -1} \frac{x^2 + 3}{x - 2}`$
- **b)** $`\displaystyle \lim_{x \to 1} \frac{x^2 - 1}{x - 1}`$
- **c)** $`\displaystyle \lim_{x \to 3} \frac{x^2 - 4x + 3}{(x - 2)(x - 3)}`$
- **d)** $`\displaystyle \lim_{x \to 2} \frac{x^3 - 8}{x^2 - 4}`$
- **e)** $`\displaystyle \lim_{x \to 4} \frac{\sqrt{x} - 2}{x - 4}`$
- **f)** $`\displaystyle \lim_{x \to 7} \frac{2 - \sqrt{x - 3}}{x^2 - 49}`$
- **g)** $`\displaystyle \lim_{x \to +\infty} \frac{3x^2 - 5x + 2}{7x^2 + 4x - 1}`$
- **h)** $`\displaystyle \lim_{x \to -\infty} \frac{x^2 + 2x}{x^3 - 5}`$
- **i)** $`\displaystyle \lim_{x \to -\infty} \frac{\sqrt{4x^2 + 1}}{x + 3}`$
- **j)** $`\displaystyle \lim_{x \to +\infty} \left(\sqrt{x^2 + 3x} - x\right)`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Reemplazar primero, para saber si hay indeterminación y de qué tipo. El tipo indica el método.

**a) No hay indeterminación.** El denominador no se anula:

<div align="center">

$`\displaystyle \frac{(-1)^2 + 3}{-1 - 2} = \frac{4}{-3} = -\frac{4}{3}`$

</div>

**b) Es** $`\frac{0}{0}`$. Factorizamos con diferencia de cuadrados:

<div align="center">

$`\displaystyle \lim_{x \to 1} \frac{(x - 1)(x + 1)}{x - 1} = \lim_{x \to 1} (x + 1) = 2`$

</div>

Se puede simplificar porque en el límite $`x`$ se acerca a $`1`$, pero nunca es $`1`$.

**c) Es** $`\frac{0}{0}`$. Las raíces de $`x^2 - 4x + 3`$ son $`1`$ y $`3`$:

<div align="center">

$`\displaystyle \lim_{x \to 3} \frac{(x - 1)(x - 3)}{(x - 2)(x - 3)} = \lim_{x \to 3} \frac{x - 1}{x - 2} = \frac{2}{1} = 2`$

</div>

**d) Es** $`\frac{0}{0}`$. Usamos la diferencia de cubos, $`x^3 - 8 = (x - 2)(x^2 + 2x + 4)`$:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{x \to 2} \frac{(x - 2)(x^2 + 2x + 4)}{(x - 2)(x + 2)} \\[6pt] = \lim_{x \to 2} \frac{x^2 + 2x + 4}{x + 2} = \frac{12}{4} = 3 \end{gathered}`$

</div>

**e) Es** $`\frac{0}{0}`$ **con una raíz.** Multiplicamos arriba y abajo por el conjugado, $`\sqrt{x} + 2`$:

<div align="center">

$`\displaystyle \begin{aligned} \frac{(\sqrt{x} - 2)(\sqrt{x} + 2)}{(x - 4)(\sqrt{x} + 2)} &= \frac{x - 4}{(x - 4)(\sqrt{x} + 2)} \\[6pt] &= \frac{1}{\sqrt{x} + 2} \end{aligned}`$

</div>

<div align="center">

$`\displaystyle \lim_{x \to 4} \frac{1}{\sqrt{x} + 2} = \frac{1}{2 + 2} = \frac{1}{4}`$

</div>

**f) Es** $`\frac{0}{0}`$ **con una raíz.** El conjugado es $`2 + \sqrt{x - 3}`$. El numerador queda:

<div align="center">

$`\displaystyle \begin{aligned} \left(2 - \sqrt{x - 3}\right)\left(2 + \sqrt{x - 3}\right) &= 4 - (x - 3) \\[6pt] &= 7 - x \\[6pt] &= -(x - 7) \end{aligned}`$

</div>

Factorizamos también el denominador y simplificamos:

<div align="center">

$`\displaystyle \begin{gathered} \frac{-(x - 7)}{(x - 7)(x + 7)\left(2 + \sqrt{x - 3}\right)} \\[6pt] = \frac{-1}{(x + 7)\left(2 + \sqrt{x - 3}\right)} \end{gathered}`$

</div>

<div align="center">

$`\displaystyle \lim_{x \to 7} \frac{-1}{(x + 7)\left(2 + \sqrt{x - 3}\right)} = \frac{-1}{14 \cdot 4} = -\frac{1}{56}`$

</div>

**g) Es** $`\frac{\infty}{\infty}`$. Dividimos todo por $`x^2`$:

<div align="center">

$`\displaystyle \lim_{x \to +\infty} \frac{3 - \frac{5}{x} + \frac{2}{x^2}}{7 + \frac{4}{x} - \frac{1}{x^2}} = \frac{3 - 0 + 0}{7 + 0 - 0} = \frac{3}{7}`$

</div>

**h) Es** $`\frac{\infty}{\infty}`$. Dividimos todo por $`x^3`$, la mayor potencia del denominador:

<div align="center">

$`\displaystyle \lim_{x \to -\infty} \frac{\frac{1}{x} + \frac{2}{x^2}}{1 - \frac{5}{x^3}} = \frac{0 + 0}{1 - 0} = 0`$

</div>

**i) Es** $`\frac{\infty}{\infty}`$ **con una raíz.** Sacamos $`x^2`$ de la raíz, con cuidado: $`\sqrt{x^2} = |x|`$, y como $`x`$ tiende a $`-\infty`$ es negativo, así que $`|x| = -x`$.

<div align="center">

$`\displaystyle \sqrt{4x^2 + 1} = |x| \sqrt{4 + \frac{1}{x^2}} = -x \sqrt{4 + \frac{1}{x^2}}`$

</div>

<div align="center">

$`\displaystyle \begin{aligned} \lim_{x \to -\infty} \frac{-x \sqrt{4 + \frac{1}{x^2}}}{x \left(1 + \frac{3}{x}\right)} &= \lim_{x \to -\infty} \frac{-\sqrt{4 + \frac{1}{x^2}}}{1 + \frac{3}{x}} \\[6pt] &= \frac{-\sqrt{4}}{1} \\[6pt] &= -2 \end{aligned}`$

</div>

*Control de signo:* el numerador es positivo y el denominador es negativo, así que el resultado tenía que ser negativo.

**j) Es** $`\infty - \infty`$. Multiplicamos y dividimos por el conjugado:

<div align="center">

$`\displaystyle \begin{aligned} \sqrt{x^2 + 3x} - x &= \frac{(x^2 + 3x) - x^2}{\sqrt{x^2 + 3x} + x} \\[6pt] &= \frac{3x}{\sqrt{x^2 + 3x} + x} \end{aligned}`$

</div>

Ahora es $`\frac{\infty}{\infty}`$. Como $`x > 0`$, dividimos todo por $`x`$:

<div align="center">

$`\displaystyle \lim_{x \to +\infty} \frac{3}{\sqrt{1 + \frac{3}{x}} + 1} = \frac{3}{1 + 1} = \frac{3}{2}`$

</div>

**Respuestas:**

| a | b | c | d | e | f | g | h | i | j |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| −4/3 | 2 | 2 | 3 | 1/4 | −1/56 | 3/7 | 0 | −2 | 3/2 |

> **Errores típicos.** En **i)**, escribir $`\sqrt{x^2} = x`$ y responder $`2`$. En **j)**, decir que $`\infty - \infty = 0`$.

</details>

---

## Problemas avanzados

### Ejercicio 5.7 (opcional)

Dar dos ejemplos de funciones que no tengan límite en ningún valor de su dominio.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** En cualquier intervalo, por chico que sea, hay números racionales e irracionales. Si la función hace cosas distintas con unos y con otros, nunca se decide por un solo valor.

**Ejemplo 1, la función de Dirichlet:**

<div align="center">

$`\displaystyle f : ℝ \to ℝ, \quad f(x) = \begin{cases} 1 & \text{si } x \text{ es racional} \\ 0 & \text{si } x \text{ es irracional} \end{cases}`$

</div>

Tomemos cualquier $`a`$. Tan cerca de $`a`$ como queramos hay puntos donde $`f`$ vale $`1`$ y puntos donde vale $`0`$. Un límite $`L`$ tendría que estar tan cerca como queramos de los dos valores a la vez, y eso es imposible.

**Ejemplo 2:**

<div align="center">

$`\displaystyle \begin{gathered} g : ℝ \to ℝ \\[6pt] g(x) = \begin{cases} x & \text{si } x \text{ es racional} \\ x + 1 & \text{si } x \text{ es irracional} \end{cases} \end{gathered}`$

</div>

Cerca de cualquier $`a`$, por los racionales $`g(x)`$ se acerca a $`a`$, y por los irracionales, a $`a + 1`$. Como $`a \neq a + 1`$, el límite no existe.

> **Error típico.** Usar $`x`$ para los racionales y $`0`$ para los irracionales. Esa función **sí** tiene límite en $`a = 0`$, porque ahí las dos partes tienden a $`0`$.

</details>

### Ejercicio 5.8 (opcional)

Probar por definición, con $`\varepsilon`$ y $`\delta`$, o con $`M`$, cuánto valen estos límites.

- **a)** $`\displaystyle \lim_{x \to x_0} x`$
- **b)** $`\displaystyle \lim_{x \to +\infty} x^2`$
- **c)** $`\displaystyle \lim_{x \to +\infty} \frac{1}{x}`$
- **d)** $`\displaystyle \lim_{x \to 0^+} \frac{1}{x}`$
- **e)** $`\displaystyle \lim_{x \to 0^-} \frac{1}{x}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Es como un juego. Alguien elige qué tan cerca quiere llegar, con $`\varepsilon`$ o con $`M`$, y hay que responder qué valores de $`x`$ lo garantizan. La respuesta se encuentra despejando desde lo que se quiere lograr.

**a) El límite es** $`x_0`$. Hay que probar que, para todo $`\varepsilon > 0`$, existe $`\delta > 0`$ tal que:

<div align="center">

$`\displaystyle 0 < |x - x_0| < \delta \implies |x - x_0| < \varepsilon`$

</div>

Acá $`f(x) = x`$ y $`L = x_0`$, así que las dos distancias son la misma. Alcanza con elegir $`\delta = \varepsilon`$.

**b) El límite es** $`+\infty`$. Hay que probar que, para todo $`M > 0`$, existe $`N > 0`$ tal que:

<div align="center">

$`\displaystyle x > N \implies x^2 > M`$

</div>

Elegimos $`N = \sqrt{M}`$. Si $`x > \sqrt{M}`$, los dos lados son positivos y al elevar al cuadrado queda $`x^2 > M`$.

**c) El límite es** $`0`$. Hay que probar que, para todo $`\varepsilon > 0`$, existe $`N > 0`$ tal que:

<div align="center">

$`\displaystyle x > N \implies \left|\frac{1}{x} - 0\right| < \varepsilon`$

</div>

Elegimos $`N = \frac{1}{\varepsilon}`$. Si $`x > \frac{1}{\varepsilon}`$, entonces $`x`$ es positivo y, al invertir, $`0 < \frac{1}{x} < \varepsilon`$.

**d) El límite es** $`+\infty`$. Hay que probar que, para todo $`M > 0`$, existe $`\delta > 0`$ tal que:

<div align="center">

$`\displaystyle 0 < x < \delta \implies \frac{1}{x} > M`$

</div>

Elegimos $`\delta = \frac{1}{M}`$. Si $`0 < x < \frac{1}{M}`$, al invertir queda $`\frac{1}{x} > M`$.

**e) El límite es** $`-\infty`$. Hay que probar que, para todo $`M > 0`$, existe $`\delta > 0`$ tal que:

<div align="center">

$`\displaystyle -\delta < x < 0 \implies \frac{1}{x} < -M`$

</div>

Elegimos otra vez $`\delta = \frac{1}{M}`$. Si $`-\frac{1}{M} < x < 0`$, entonces $`0 < -x < \frac{1}{M}`$. Al invertir, $`-\frac{1}{x} > M`$, y al cambiar el signo, $`\frac{1}{x} < -M`$.

![Elección de delta para un M dado en la función 1/x](img/5-8-definicion.png)

*Un ejemplo con números:* si en **d)** nos piden superar $`M = 1000`$, la receta dice $`\delta = 0\text{,}001`$. Con $`x = 0\text{,}0005`$ se obtiene $`\frac{1}{x} = 2000`$, que cumple.

De **d)** y **e)** se deduce que $`\lim_{x \to 0} \frac{1}{x}`$ no existe: los laterales son distintos.

> **Error típico.** Elegir un $`\varepsilon`$ o un $`M`$ particular y dar por terminada la demostración. La elección de $`\delta`$ o de $`N`$ tiene que servir para **todos**, y por eso queda en función de $`\varepsilon`$ o de $`M`$.

</details>

---

[← Volver al índice](../README.md)
