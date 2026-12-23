# Unidad 6 · Continuidad

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-6.pdf)

Los números de ejercicio son los de la guía de problemas de Cálculo 2026. Las consignas están reformuladas. Intentá resolver cada ejercicio antes de abrir la solución.

## Lo que hay que saber

Una función $`f`$ es **continua en** $`a`$ si se cumplen tres cosas: existe $`f(a)`$, existe $`\lim_{x \to a} f(x)`$ como número, y los dos valores son iguales.

| Tipo de discontinuidad en $`a`$ | Qué pasa con el límite | ¿Se arregla? |
|---|---|---|
| Evitable | Existe y es un número, pero no coincide con $`f(a)`$, o $`f(a)`$ no existe | Sí, definiendo $`f(a)`$ como el límite |
| De salto | Los laterales son números distintos | No |
| Asintótica | Al menos un lateral es infinito | No |

- **Son continuas en su dominio** las polinómicas, racionales, exponenciales, logarítmicas, trigonométricas y raíces, y también sus sumas, productos, cocientes y composiciones.
- **Teorema de Bolzano:** si $`f`$ es continua en $`[a, b]`$ y $`f(a) \cdot f(b) < 0`$, entonces $`f`$ se anula en algún punto de $`(a, b)`$.
- **Teorema del valor intermedio:** si $`f`$ es continua en un intervalo y toma dos valores, también toma todos los que están entre ellos.

En algunos libros solo se habla de discontinuidad en puntos del dominio. Acá, como pide la guía, también se clasifican los puntos que quedaron afuera, como $`x = 1`$ en $`\frac{x^2 - 1}{x - 1}`$.

---

## Problemas básicos

### Ejercicio 6.1

Probar por definición que estas funciones, de $`ℝ`$ en $`ℝ`$, son continuas.

- **a)** $`f(x) = x^2 + 3x + 1`$
- **b)** $`f(x) = 2^x`$
- **c)** $`f(x) = \begin{cases} x + 4 & \text{si } x < 1 \\ 5 & \text{si } x \geq 1 \end{cases}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Tomamos un punto $`a`$ cualquiera y probamos que $`\lim_{x \to a} f(x) = f(a)`$. Conviene escribir $`x = a + h`$: que $`x`$ tienda a $`a`$ es lo mismo que $`h`$ tienda a $`0`$. Entonces hay que probar que $`f(a + h) - f(a)`$ tiende a $`0`$.

**a)** Calculamos la diferencia:

<div align="center">

$`\displaystyle \begin{aligned} f(a + h) - f(a) &= (a + h)^2 + 3(a + h) + 1 \\[6pt] &\quad - (a^2 + 3a + 1) \\[6pt] &= 2ah + h^2 + 3h \\[6pt] &= h\,(2a + 3 + h) \end{aligned}`$

</div>

Cuando $`h \to 0`$, el primer factor tiende a $`0`$ y el segundo a $`2a + 3`$. El producto tiende a $`0`$, así que $`f`$ es continua en $`a`$. Como $`a`$ era cualquiera, es continua en todo $`ℝ`$.

*Con* $`\varepsilon`$ *y* $`\delta`$: si $`|h| < 1`$, entonces $`|2a + 3 + h| < |2a + 3| + 1`$. Dado $`\varepsilon > 0`$, alcanza con elegir:

<div align="center">

$`\displaystyle \delta = \min\left\{1, \; \frac{\varepsilon}{|2a + 3| + 1}\right\}`$

</div>

**b)** Por propiedades de las potencias:

<div align="center">

$`\displaystyle f(a + h) - f(a) = 2^{a + h} - 2^a = 2^a \left(2^h - 1\right)`$

</div>

El factor $`2^a`$ es un número fijo. Falta ver que $`2^h \to 1`$ cuando $`h \to 0`$.

Dado $`\varepsilon`$ entre $`0`$ y $`1`$, como el logaritmo en base 2 es creciente:

<div align="center">

$`\displaystyle 1 - \varepsilon < 2^h < 1 + \varepsilon`$

</div>

<div align="center">

$`\displaystyle \iff \log_2(1 - \varepsilon) < h < \log_2(1 + \varepsilon)`$

</div>

El extremo izquierdo es negativo y el derecho es positivo. Alcanza con que $`|h|`$ sea menor que la distancia de $`0`$ al extremo más cercano. Entonces $`2^h \to 1`$, la diferencia tiende a $`0`$ y $`f`$ es continua en todo $`ℝ`$.

**c)** Separamos según dónde esté $`a`$.

- **Si** $`a < 1`$: cerca de $`a`$ la función es $`x + 4`$, y $`\lim_{x \to a} (x + 4) = a + 4 = f(a)`$.
- **Si** $`a > 1`$: cerca de $`a`$ la función vale siempre $`5`$, y $`\lim_{x \to a} 5 = 5 = f(a)`$.
- **Si** $`a = 1`$: la fórmula cambia, así que miramos los dos lados.

<div align="center">

$`\displaystyle \lim_{x \to 1^-} (x + 4) = 5 \qquad\qquad \lim_{x \to 1^+} 5 = 5`$

</div>

Los laterales coinciden, y además $`f(1) = 5`$. La función es continua también en $`1`$.

> **Error típico.** En **c)**, revisar solo $`x = 1`$. Es el punto dudoso, pero la consigna pide probarlo para todos.

</details>

### Ejercicio 6.2

Decidir cuáles tienen discontinuidades evitables y, en esos casos, redefinir la función para que sea continua.

- **a)** $`f : ℝ - \{1\} \to ℝ, \; f(x) = \frac{(2x - 1)(5x - 5)}{x - 1}`$
- **b)** $`f : ℝ - \{1\} \to ℝ, \; f(x) = \frac{(2x - 4)(3x - 4)}{x - 1}`$
- **c)** $`f : ℝ \to ℝ, \; f(x) = \begin{cases} 1 & \text{si } x < 1 \\ -1 & \text{si } x \geq 1 \end{cases}`$
- **d)** $`f : ℝ \to ℝ, \; f(x) = \begin{cases} 1 & \text{si } x \neq 1 \\ -1 & \text{si } x = 1 \end{cases}`$
- **e)** $`f : ℝ - \{-2, 0, 2\} \to ℝ, \; f(x) = \frac{x - 1}{x(x^2 - 4)}`$
- **f)** $`f : ℝ - \{-1, 1\} \to ℝ, \; f(x) = \frac{(x - 1)^2}{x^2 - 1}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Calcular el límite en cada punto dudoso. Si es un número, la discontinuidad es evitable y ese número es el valor que hay que poner.

**a) Evitable.** Como $`5x - 5 = 5(x - 1)`$, se puede simplificar:

<div align="center">

$`\displaystyle \lim_{x \to 1} \frac{5(2x - 1)(x - 1)}{x - 1} = \lim_{x \to 1} 5(2x - 1) = 5`$

</div>

La redefinimos en todo $`ℝ`$ agregando $`f(1) = 5`$. Queda $`f(x) = 10x - 5`$.

**b) No es evitable.** En $`x = 1`$ el numerador vale $`(-2) \cdot (-1) = 2`$, que no es cero, y el denominador sí se anula:

<div align="center">

$`\displaystyle \begin{gathered} \lim_{x \to 1^-} f(x) = -\infty \\[6pt] \lim_{x \to 1^+} f(x) = +\infty \end{gathered}`$

</div>

Hay una asíntota vertical en $`x = 1`$.

**c) No es evitable.** El límite por izquierda es $`1`$ y por derecha es $`-1`$. Es un salto, y ningún valor de $`f(1)`$ lo arregla.

**d) Evitable.** Cerca de $`1`$, sin contar el $`1`$, la función vale siempre $`1`$. Entonces $`\lim_{x \to 1} f(x) = 1`$, pero $`f(1) = -1`$.

Cambiamos ese valor por $`f(1) = 1`$. Queda la función constante $`f(x) = 1`$.

![Tres comportamientos en x = 1: evitable, salto y asíntota](img/6-2-tipos.png)

**e) Ninguna es evitable.** El denominador es $`x(x - 2)(x + 2)`$ y el numerador, $`x - 1`$, no se anula en ninguno de los tres puntos. Hay una asíntota vertical en cada uno:

| Punto | Numerador | Por izquierda | Por derecha |
|:-:|:-:|:-:|:-:|
| −2 | −3 | +∞ | −∞ |
| 0 | −1 | −∞ | +∞ |
| 2 | 1 | −∞ | +∞ |

**f) Evitable en 1 y no evitable en −1.** Factorizamos el denominador:

<div align="center">

$`\displaystyle \frac{(x - 1)^2}{(x - 1)(x + 1)} = \frac{x - 1}{x + 1} \quad \text{si } x \neq 1`$

</div>

- **En** $`x = 1`$: el límite es $`\frac{0}{2} = 0`$. Se arregla con $`f(1) = 0`$.
- **En** $`x = -1`$: el numerador tiende a $`-2`$ y el denominador a $`0`$. Hay una asíntota vertical.

La función redefinida es continua en todo su nuevo dominio:

<div align="center">

$`\displaystyle f : ℝ - \{-1\} \to ℝ, \quad f(x) = \frac{x - 1}{x + 1}`$

</div>

> **Error típico.** Creer que toda función con un punto que anula el denominador tiene una discontinuidad evitable. Solo lo es si el límite existe y es un número.

</details>

### Ejercicio 6.3

Usar el teorema de Bolzano para encontrar las raíces, exactas o aproximadas, de estos polinomios.

- **a)** $`x^3 - 15x^2 - 3x + 45`$
- **b)** $`x^3 - 5x^2 - 6x + 30`$
- **c)** $`x^3 - 1\text{,}2x^2 - 1\text{,}3x + 1\text{,}56`$
- **d)** $`x^5 - 6\text{,}5x^4 - 10\text{,}27x^3`$ $`{} + 84\text{,}593x^2 + 2\text{,}1402x - 121\text{,}026`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Los polinomios son continuos en todo $`ℝ`$, así que Bolzano siempre se puede usar. Armamos una tabla de valores y buscamos **cambios de signo**: entre un valor positivo y uno negativo hay una raíz. Un polinomio de grado $`n`$ tiene a lo sumo $`n`$ raíces reales, y eso avisa cuándo dejar de buscar.

**a)** Llamamos $`p`$ al polinomio:

| x | p(x) |
|:-:|:-:|
| −2 | −17 |
| −1 | 32 |
| 1 | 28 |
| 2 | −13 |
| 14 | −193 |
| 15 | 0 |
| 16 | 253 |

Hay una raíz en $`(-2, -1)`$, otra en $`(1, 2)`$, y $`15`$ es una raíz exacta. Son tres, y el grado es 3: no hay más.

*Cómo acercarse a la de* $`(1, 2)`$: se prueba un punto intermedio y se elige la mitad donde cambia el signo.

| Se prueba | p(x) | La raíz está en |
|:-:|:-:|:-:|
| 1,5 | 10,125 | (1,5; 2) |
| 1,75 | −0,828 | (1,5; 1,75) |
| 1,7 | 1,463 | (1,7; 1,75) |
| 1,73 | 0,094 | (1,73; 1,75) |
| 1,74 | −0,366 | (1,73; 1,74) |

*Valores exactos:* como $`15`$ es raíz, se puede factorizar.

<div align="center">

$`\displaystyle p(x) = (x - 15)(x^2 - 3)`$

</div>

Las raíces son $`15`$, $`\sqrt{3} \approx 1\text{,}732`$ y $`-\sqrt{3} \approx -1\text{,}732`$.

**b)** La tabla de signos:

| x | p(x) |
|:-:|:-:|
| −3 | −24 |
| −2 | 14 |
| 2 | 6 |
| 3 | −6 |
| 4 | −10 |
| 5 | 0 |
| 6 | 30 |

Hay raíces en $`(-3, -2)`$ y en $`(2, 3)`$, y $`5`$ es exacta. Factorizando:

<div align="center">

$`\displaystyle p(x) = (x - 5)(x^2 - 6)`$

</div>

Las raíces son $`5`$, $`\sqrt{6} \approx 2\text{,}449`$ y $`-\sqrt{6} \approx -2\text{,}449`$.

**c)** Con valores enteros aparece un solo cambio de signo:

| x | −2 | −1 | 0 | 1 | 2 |
|:-:|:-:|:-:|:-:|:-:|:-:|
| p(x) | −8,64 | 0,66 | 1,56 | 0,06 | 2,16 |

Hay una raíz en $`(-2, -1)`$. Pero $`p(1) = 0\text{,}06`$ está muy cerca de cero, y conviene mirar esa zona con más detalle:

| x | p(x) |
|:-:|:-:|
| 1 | 0,06 |
| 1,1 | 0,009 |
| 1,15 | −0,001125 |
| 1,2 | 0 |
| 1,3 | 0,039 |

Aparecen dos raíces más: una en $`(1\text{,}1; \; 1\text{,}15)`$ y la otra es $`1\text{,}2`$, exacta. Factorizando:

<div align="center">

$`\displaystyle p(x) = (x - 1\text{,}2)(x^2 - 1\text{,}3)`$

</div>

Las raíces son $`1\text{,}2`$, $`\sqrt{1\text{,}3} \approx 1\text{,}140`$ y $`-\sqrt{1\text{,}3} \approx -1\text{,}140`$.

**d)** La tabla de signos:

| x | p(x) |
|:-:|:-:|
| −4 | −806,82 |
| −3 | 141,68 |
| −2 | 159,23 |
| −1 | −35,80 |
| 1 | −50,06 |
| 2 | 67,47 |
| 3 | 85,94 |
| 4 | −56,26 |
| 5 | −216,75 |
| 6 | 70,84 |

Hay cinco cambios de signo: en $`(-4, -3)`$, $`(-2, -1)`$, $`(1, 2)`$, $`(3, 4)`$ y $`(5, 6)`$. El grado es 5, así que están todas. Achicando cada intervalo, a un centésimo de cada lado queda:

| Intervalo | Signos en los extremos | Raíz aproximada |
|:-:|:-:|:-:|
| (−3,31; −3,29) | −6,42 y 6,30 | −3,3 |
| (−1,21; −1,19) | 1,90 y −1,90 | −1,2 |
| (1,39; 1,41) | −1,27 y 1,26 | 1,4 |
| (3,69; 3,71) | 1,73 y −1,74 | 3,7 |
| (5,89; 5,91) | −6,41 y 6,53 | 5,9 |

![Gráfico del polinomio del inciso d, con sus cinco raíces](img/6-3-raices.png)

Estos cinco valores son casi exactos, pero no del todo: en cada uno, $`p(x) = -0\text{,}00048`$. El producto de los cinco factores tiene término independiente $`-121\text{,}02552`$, y en la consigna figura redondeado a $`-121\text{,}026`$.

> **Error típico.** Pensar que, si no hay cambio de signo entre dos puntos, no hay raíces en el medio. Bolzano no dice eso, y en **c)** había dos raíces entre $`1`$ y $`2`$, donde el polinomio es positivo en ambos extremos.

</details>

---

## Problemas avanzados

### Ejercicio 6.4 (opcional)

El teorema de Weierstrass dice que una función continua en $`[a, b]`$ tiene un máximo y un mínimo global en ese intervalo.

- **a)** Mostrar que puede fallar si la función no es continua.
- **b)** Mostrar que puede fallar si se cambia $`[a, b]`$ por $`(a, b)`$.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Para mostrar que una afirmación general es falsa alcanza con un contraejemplo. Buscamos funciones que se acerquen a un valor sin alcanzarlo.

**a)** En el intervalo cerrado $`[0, 1]`$, definimos:

<div align="center">

$`\displaystyle f(x) = \begin{cases} x & \text{si } 0 < x < 1 \\ \frac{1}{2} & \text{si } x = 0 \text{ o } x = 1 \end{cases}`$

</div>

Todos sus valores están entre $`0`$ y $`1`$, sin llegar a ninguno de los dos.

- **No tiene máximo:** si $`f(c)`$ fuera el máximo, sería un número menor que $`1`$. Pero entre $`f(c)`$ y $`1`$ hay otro número $`x`$, y $`f(x) = x > f(c)`$.
- **No tiene mínimo:** con la misma idea, entre $`0`$ y $`f(c)`$ hay otro número $`x`$, y $`f(x) = x < f(c)`$.

No contradice el teorema, porque $`f`$ no es continua en $`0`$ ni en $`1`$.

**b)** En el intervalo abierto $`(0, 1)`$, tomamos $`g(x) = x`$, que es continua. Se acerca a $`0`$ y a $`1`$ pero no los alcanza, porque los extremos no están en el dominio. Por el mismo argumento, no tiene máximo ni mínimo.

![Los dos contraejemplos del teorema de Weierstrass](img/6-4-weierstrass.png)

Otro ejemplo para **b)** es $`\frac{1}{x}`$ en $`(0, 1)`$: es continua, y cerca de $`0`$ ni siquiera está acotada.

> **Error típico.** Decir que el máximo de $`g(x) = x`$ en $`(0, 1)`$ es $`1`$. Para ser máximo, tiene que ser un valor que la función tome.

</details>

### Ejercicio 6.5

Decidir si existe un número $`a`$ que haga continua en todo $`ℝ`$ a la función:

<div align="center">

$`\displaystyle f(x) = \begin{cases} \frac{x^2 - 4x + 4}{x - 2} & \text{si } x \neq 2 \\ a & \text{si } x = 2 \end{cases}`$

</div>

<details>
<summary><b>Ver solución</b></summary>

**Idea.** El único punto dudoso es $`x = 2`$. Ahí $`a`$ tiene que ser igual al límite, si es que existe.

El numerador es un cuadrado perfecto, $`(x - 2)^2`$:

<div align="center">

$`\displaystyle \lim_{x \to 2} \frac{(x - 2)^2}{x - 2} = \lim_{x \to 2} (x - 2) = 0`$

</div>

**Sí existe, y es** $`a = 0`$. En los demás puntos $`f`$ es un cociente de polinomios con denominador distinto de cero, y por lo tanto es continua.

*Verificación:* con $`a = 0`$, la función coincide con $`f(x) = x - 2`$ en todo $`ℝ`$, que es una recta.

> **Error típico.** Responder $`a = 2`$, que es el punto donde se estudia la función y no el valor del límite.

</details>

### Ejercicio 6.6

Decidir si cada afirmación es verdadera o falsa. Justificar, con un contraejemplo si es falsa.

- **a)** Si $`f`$ es continua en $`[a, b]`$, entonces se anula en $`[a, b]`$.
- **b)** Si $`f`$ se anula en $`[a, b]`$, entonces es continua en $`[a, b]`$.
- **c)** Si $`f : [3, +\infty) \to ℝ`$ es continua y $`\lim_{x \to +\infty} f(x) = 7`$, entonces $`[f(3), 7) \subset \text{Im}(f)`$.
- **d)** Si $`f : ℝ \to ℝ`$ es continua, tiende a $`+\infty`$ cuando $`x \to -\infty`$ y a $`-\infty`$ cuando $`x \to +\infty`$, entonces $`\text{Im}(f) = ℝ`$.
- **e)** Si $`f(-5) \cdot f(-1) < 0`$, entonces $`f`$ tiene un cero en $`[-5, -1]`$.
- **f)** Si $`f`$ no se anula en $`[-2, 6]`$, entonces no es continua en $`[-2, 6]`$.
- **g)** Si $`f`$ se anula en $`[a, b]`$ y $`f(a) \cdot f(b) < 0`$, entonces es continua en $`[a, b]`$.
- **h)** Si $`f : (3, 8) \to ℝ`$ es continua, tiende a $`+\infty`$ cuando $`x \to 3^+`$ y a $`-\infty`$ cuando $`x \to 8^-`$, entonces $`\text{Im}(f) = ℝ`$.
- **i)** Si $`f : [-2, 3] \to ℝ`$ es continua y $`f(-2) \cdot f(3) > 0`$, entonces se anula en $`[-2, 3]`$.
- **j)** Si $`f : (0, 1) \to ℝ`$ es continua y tiende a $`+\infty`$ cuando $`x \to 1^-`$, entonces $`\text{Im}(f) = ℝ_{>0}`$.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Casi todas juegan con Bolzano. El teorema va en un solo sentido: *continua y con cambio de signo* implica *hay un cero*. Si falta una hipótesis, o si se lo lee al revés, deja de valer.

**a) Falsa.** $`f(x) = 1`$ es continua en cualquier intervalo y nunca se anula.

**b) Falsa.** En $`[-1, 1]`$, la función que vale $`0`$ si $`x < 0`$ y $`1`$ si $`x \geq 0`$ se anula en muchos puntos y no es continua en $`0`$.

**c) Verdadera.** Hay dos casos.

- **Si** $`f(3) < 7`$: tomemos $`y`$ con $`f(3) \leq y < 7`$. Como $`f`$ tiende a $`7`$, para algún $`M > 3`$ se cumple $`f(M) > y`$. En $`[3, M]`$ la función es continua y va de un valor menor o igual que $`y`$ a uno mayor. Por el teorema del valor intermedio, toma el valor $`y`$.
- **Si** $`f(3) \geq 7`$: no hay ningún número $`y`$ con $`f(3) \leq y < 7`$. El intervalo es vacío, y el conjunto vacío está incluido en cualquier otro.

**d) Verdadera.** Sea $`y`$ un número real cualquiera. Como $`f`$ tiende a $`+\infty`$ por la izquierda, hay un $`p`$ con $`f(p) > y`$. Como tiende a $`-\infty`$ por la derecha, hay un $`q > p`$ con $`f(q) < y`$. Por el teorema del valor intermedio en $`[p, q]`$, $`f`$ toma el valor $`y`$.

**e) Falsa.** Falta pedir que sea continua. Por ejemplo:

<div align="center">

$`\displaystyle f(x) = \begin{cases} 1 & \text{si } x < -3 \\ -1 & \text{si } x \geq -3 \end{cases}`$

</div>

Cumple $`f(-5) \cdot f(-1) = -1 < 0`$, y no se anula nunca.

**f) Falsa.** $`f(x) = 1`$ no se anula en $`[-2, 6]`$ y es continua.

**g) Falsa.** Es Bolzano leído al revés. En $`[-1, 1]`$, tomemos:

<div align="center">

$`\displaystyle f(x) = \begin{cases} -1 & \text{si } x < 0 \\ 0 & \text{si } x = 0 \\ 1 & \text{si } x > 0 \end{cases}`$

</div>

Se anula en $`0`$ y cumple $`f(-1) \cdot f(1) = -1 < 0`$, pero no es continua en $`0`$.

![Contraejemplos de los incisos e, g y j](img/6-6-contraejemplos.png)

**h) Verdadera.** Es el mismo argumento que en **d)**. Dado $`y`$, cerca de $`3`$ hay un $`p`$ con $`f(p) > y`$ y cerca de $`8`$ hay un $`q > p`$ con $`f(q) < y`$. Por el teorema del valor intermedio en $`[p, q]`$, $`f`$ toma el valor $`y`$.

**i) Falsa.** $`f(x) = 1`$ es continua, cumple $`f(-2) \cdot f(3) = 1 > 0`$ y no se anula.

**j) Falsa.** Sabemos qué pasa cerca de $`1`$, pero no en el resto. Por ejemplo:

<div align="center">

$`\displaystyle f(x) = \frac{1}{1 - x}`$

</div>

Es continua en $`(0, 1)`$ y tiende a $`+\infty`$ cuando $`x \to 1^-`$. Pero si $`0 < x < 1`$, entonces $`0 < 1 - x < 1`$ y $`f(x) > 1`$. Su imagen es $`(1, +\infty)`$: no contiene, por ejemplo, al $`\frac{1}{2}`$.

**Respuestas:**

| a | b | c | d | e | f | g | h | i | j |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| F | F | V | V | F | F | F | V | F | F |

> **Error típico.** Dar un ejemplo donde la afirmación se cumple y concluir que es verdadera. Para una falsa alcanza un contraejemplo; para una verdadera hace falta un argumento que sirva para todas las funciones.

</details>

---

[← Volver al índice](../README.md)
