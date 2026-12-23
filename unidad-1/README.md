# Unidad 1 · Propiedades básicas de los números reales

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-1.pdf)

Los números de ejercicio son los de la guía de problemas de Cálculo 2026. Las consignas están reformuladas. Intentá resolver cada ejercicio antes de abrir la solución.

## Lo que hay que saber

**Propiedades de la suma y la multiplicación**, para $`a`$, $`b`$ y $`c`$ reales:

- **Conmutativa:** $`a + b = b + a`$ y $`ab = ba`$.
- **Asociativa:** $`(a + b) + c = a + (b + c)`$ y $`(ab)c = a(bc)`$.
- **Distributiva:** $`a(b + c) = ab + ac`$.
- **Neutro:** $`a + 0 = a`$ y $`a \cdot 1 = a`$.
- **Opuesto:** $`a + (-a) = 0`$.
- **Inverso:** $`a \cdot a^{-1} = 1`$, si $`a \neq 0`$.

**Potencias y raíces:**

- $`a^m \cdot a^n = a^{m+n}`$ y $`\frac{a^m}{a^n} = a^{m-n}`$, con $`a \neq 0`$.
- $`a^{-n} = \frac{1}{a^n}`$, con $`a \neq 0`$.
- $`\sqrt{ab} = \sqrt{a} \cdot \sqrt{b}`$ y $`\sqrt{\frac{a}{b}} = \frac{\sqrt{a}}{\sqrt{b}}`$, con $`a \geq 0`$ y $`b > 0`$.

**Orden:**

- Sumar o restar lo mismo de los dos lados no cambia la desigualdad.
- Multiplicar o dividir por un número **positivo** tampoco la cambia.
- Multiplicar o dividir por un número **negativo** la invierte.

---

## Problemas básicos

### Ejercicio 1.1

Resolver, indicando la propiedad que se usa en cada paso.

- **a)** $`\left(\frac{2}{3} - \frac{1}{4}\right) \cdot \frac{12}{5} + \sqrt{\frac{9}{16}}`$
- **b)** $`\frac{\sqrt{50} - \sqrt{8}}{\sqrt{2}} + \left(\frac{1}{2}\right)^{-2}`$
- **c)** $`\frac{3^{-1} \cdot 3^4}{3^2} - \sqrt[3]{-27} \cdot \left(\frac{5}{2} - 2\right)`$
- **d)** $`(\sqrt{3} + \sqrt{2})(\sqrt{3} - \sqrt{2}) + \frac{1}{\frac{1}{2} + \frac{1}{3}}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Separar en términos, resolver cada uno y sumar al final.

**a)** Primer término, con la propiedad **distributiva**:

<div align="center">

$`\displaystyle \begin{aligned}
\left(\frac{2}{3} - \frac{1}{4}\right) \cdot \frac{12}{5} &= \frac{2}{3} \cdot \frac{12}{5} - \frac{1}{4} \cdot \frac{12}{5} \\[6pt]
&= \frac{8}{5} - \frac{3}{5} = 1
\end{aligned}`$

</div>

Segundo término, con la **raíz de un cociente**:

<div align="center">

$`\displaystyle \sqrt{\frac{9}{16}} = \frac{\sqrt{9}}{\sqrt{16}} = \frac{3}{4}`$

</div>

El resultado es $`1 + \frac{3}{4} = \frac{7}{4}`$.

**b)** Con la **raíz de un producto**:

- $`\sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2}`$
- $`\sqrt{8} = \sqrt{4 \cdot 2} = 2\sqrt{2}`$

Sacamos factor común $`\sqrt{2}`$ (**distributiva**) y simplificamos (**inverso**):

<div align="center">

$`\displaystyle \frac{5\sqrt{2} - 2\sqrt{2}}{\sqrt{2}} = \frac{(5 - 2)\sqrt{2}}{\sqrt{2}} = 3`$

</div>

Con la **potencia de exponente negativo**:

<div align="center">

$`\displaystyle \left(\frac{1}{2}\right)^{-2} = 2^2 = 4`$

</div>

El resultado es $`3 + 4 = 7`$.

**c)** Con el **producto y el cociente de potencias de igual base**:

<div align="center">

$`\displaystyle \frac{3^{-1} \cdot 3^4}{3^2} = \frac{3^{3}}{3^2} = 3^{1} = 3`$

</div>

La raíz es $`\sqrt[3]{-27} = -3`$, porque $`(-3)^3 = -27`$. El paréntesis es $`\frac{5}{2} - 2 = \frac{1}{2}`$. Entonces:

<div align="center">

$`\displaystyle 3 - (-3) \cdot \frac{1}{2} = 3 + \frac{3}{2} = \frac{9}{2}`$

</div>

**d)** Con la **distributiva**, los términos cruzados se cancelan (**conmutativa** y **opuesto**):

<div align="center">

$`\displaystyle \begin{aligned}
&(\sqrt{3} + \sqrt{2})(\sqrt{3} - \sqrt{2}) \\[6pt]
&= 3 - \sqrt{3}\sqrt{2} + \sqrt{2}\sqrt{3} - 2 \\[6pt]
&= 3 - 2 = 1
\end{aligned}`$

</div>

En el otro término, primero se suma el denominador y después se invierte (**inverso de una fracción**):

<div align="center">

$`\displaystyle \frac{1}{\frac{1}{2} + \frac{1}{3}} = \frac{1}{\frac{5}{6}} = \frac{6}{5}`$

</div>

El resultado es $`1 + \frac{6}{5} = \frac{11}{5}`$.

> **Errores típicos.** Restar los radicandos: $`\sqrt{50} - \sqrt{8}`$ no es $`\sqrt{42}`$. Invertir cada fracción por separado: $`\frac{1}{\frac{1}{2} + \frac{1}{3}}`$ no es $`2 + 3`$.

</details>

---

## Problemas avanzados

### Ejercicio 1.2

Resolver las ecuaciones, indicando la propiedad que se usa en cada paso.

- **a)** $`3x + 1 = 2`$
- **b)** $`\frac{2}{5}\left(x + \frac{1}{2}\right) = -1`$
- **c)** $`\frac{2}{x} - 3 = 0`$
- **d)** $`\frac{x - 1}{2} = 2x - 8`$
- **e)** $`\frac{x}{2} + 1 = x + 2`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** «Pasar de lado» es sumar el opuesto o multiplicar por el inverso **en los dos miembros**.

**a)** $`3x + 1 = 2`$

- $`3x = 1`$: se suma el opuesto de $`1`$ en los dos miembros.
- $`x = \frac{1}{3}`$: se multiplica por el inverso de $`3`$.

*Verificación:* $`3 \cdot \frac{1}{3} + 1 = 2`$.

**b)** $`\frac{2}{5}\left(x + \frac{1}{2}\right) = -1`$

- $`x + \frac{1}{2} = -\frac{5}{2}`$: se multiplica por $`\frac{5}{2}`$, el inverso de $`\frac{2}{5}`$.
- $`x = -\frac{5}{2} - \frac{1}{2} = -3`$: se suma el opuesto de $`\frac{1}{2}`$.

*Verificación:* $`\frac{2}{5} \cdot \left(-\frac{5}{2}\right) = -1`$.

**c)** $`\frac{2}{x} - 3 = 0`$. Tiene sentido solo si $`x \neq 0`$.

- $`\frac{2}{x} = 3`$: se suma el opuesto de $`-3`$.
- $`2 = 3x`$: se multiplica por $`x`$, que no es cero.
- $`x = \frac{2}{3}`$: se multiplica por el inverso de $`3`$.

*Verificación:* $`2 : \frac{2}{3} - 3 = 3 - 3 = 0`$.

**d)** $`\frac{x - 1}{2} = 2x - 8`$

- $`x - 1 = 2(2x - 8)`$: se multiplica por $`2`$.
- $`x - 1 = 4x - 16`$: propiedad distributiva.
- $`15 = 3x`$: se suman $`16`$ y el opuesto de $`x`$ en los dos miembros.
- $`x = 5`$: se multiplica por el inverso de $`3`$.

*Verificación:* $`\frac{5 - 1}{2} = 2`$ y $`2 \cdot 5 - 8 = 2`$.

**e)** $`\frac{x}{2} + 1 = x + 2`$

- $`1 - 2 = x - \frac{x}{2}`$: se suman los opuestos de $`2`$ y de $`\frac{x}{2}`$.
- $`-1 = \frac{x}{2}`$: propiedad distributiva, porque $`x - \frac{x}{2} = \left(1 - \frac{1}{2}\right)x`$.
- $`x = -2`$: se multiplica por $`2`$.

*Verificación:* $`\frac{-2}{2} + 1 = 0`$ y $`-2 + 2 = 0`$.

> **Error típico.** En **d)**, multiplicar por $`2`$ solo el primer término del miembro derecho y escribir $`x - 1 = 4x - 8`$.

</details>

### Ejercicio 1.3

Resolver las inecuaciones, escribir la solución como intervalo y representarla en la recta.

- **a)** $`3x - 5 \leq 7 + x`$
- **b)** $`-2 < \frac{3x + 1}{2} \leq 5`$
- **c)** $`\frac{2}{x - 1} > 0`$
- **d)** $`x^2 - 4 \geq 0`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Se despeja como en una ecuación, cuidando el sentido de la desigualdad. Cuando hay cocientes o productos, se analizan los signos.

**a)** Restamos $`x`$, sumamos $`5`$ y dividimos por $`2`$, que es positivo:

<div align="center">

$`\displaystyle \begin{gathered}
3x - 5 \leq 7 + x \\[6pt]
2x \leq 12 \\[6pt]
x \leq 6
\end{gathered}`$

</div>

Solución: $`(-\infty, 6]`$.

**b)** Hacemos la misma operación en las tres partes: multiplicamos por $`2`$, restamos $`1`$ y dividimos por $`3`$.

<div align="center">

$`\displaystyle \begin{gathered}
-2 < \frac{3x + 1}{2} \leq 5 \\[6pt]
-4 < 3x + 1 \leq 10 \\[6pt]
-5 < 3x \leq 9 \\[6pt]
-\frac{5}{3} < x \leq 3
\end{gathered}`$

</div>

Solución: $`\left(-\frac{5}{3}, 3\right]`$.

**c)** Un cociente es positivo cuando numerador y denominador tienen el mismo signo. El numerador es $`2`$, positivo, así que el denominador también tiene que serlo: $`x - 1 > 0`$, es decir, $`x > 1`$.

Solución: $`(1, +\infty)`$.

**d)** Factorizamos: $`(x - 2)(x + 2) \geq 0`$. El producto se anula en $`-2`$ y en $`2`$, y es positivo cuando los dos factores tienen el mismo signo:

- **Los dos positivos:** $`x > 2`$ y $`x > -2`$, o sea $`x > 2`$.
- **Los dos negativos:** $`x < 2`$ y $`x < -2`$, o sea $`x < -2`$.

Solución: $`(-\infty, -2] \cup [2, +\infty)`$.

![Las cuatro soluciones en la recta real](img/1-3-rectas.png)

El punto lleno indica que el extremo está incluido, y el punto vacío, que no.

> **Errores típicos.** En **c)**, «pasar» $`x - 1`$ multiplicando sin mirar su signo. En **d)**, escribir $`x \geq \pm 2`$: de $`x^2 \geq 4`$ sale $`|x| \geq 2`$.

</details>

### Ejercicio 1.4

Demostrar las igualdades usando las propiedades de los números reales.

- **a)** $`(a + b)^2 = a^2 + 2ab + b^2`$
- **b)** $`a^2 - b^2 = (a + b)(a - b)`$
- **c)** $`\left(\frac{a}{b}\right)^{-1} = \frac{b}{a}`$, con $`a`$ y $`b`$ distintos de cero
- **d)** $`\frac{\frac{a}{b}}{\frac{c}{d}} = \frac{ad}{bc}`$, con $`b`$, $`c`$ y $`d`$ distintos de cero

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Partir de un lado y llegar al otro, justificando cada igualdad. En general conviene empezar por el lado más complicado.

**a)** Partimos de $`(a + b)^2`$:

- $`= (a + b)(a + b)`$, por definición de potencia.
- $`= a(a + b) + b(a + b)`$, por distributiva.
- $`= aa + ab + ba + bb`$, por distributiva.
- $`= aa + ab + ab + bb`$, por conmutativa de la multiplicación.
- $`= a^2 + 2ab + b^2`$, por definición de potencia y distributiva: $`ab + ab = (1 + 1)ab`$.

**b)** Partimos del lado derecho, $`(a + b)(a - b)`$:

- $`= a(a - b) + b(a - b)`$, por distributiva.
- $`= aa - ab + ba - bb`$, por distributiva.
- $`= aa - ab + ab - bb`$, por conmutativa de la multiplicación.
- $`= aa - bb`$, porque $`-ab + ab = 0`$ (opuesto) y $`0`$ es el neutro de la suma.
- $`= a^2 - b^2`$, por definición de potencia.

**c)** El inverso de un número es el único que, multiplicado por él, da $`1`$. Alcanza entonces con ver que $`\frac{a}{b} \cdot \frac{b}{a} = 1`$. Partimos de ese producto:

- $`= (a b^{-1})(b a^{-1})`$, por definición de división.
- $`= a (b^{-1} b) a^{-1}`$, por asociativa.
- $`= a \cdot 1 \cdot a^{-1}`$, por inverso.
- $`= a a^{-1}`$, por neutro de la multiplicación.
- $`= 1`$, por inverso.

Por lo tanto, $`\frac{b}{a}`$ es el inverso de $`\frac{a}{b}`$.

**d)** Partimos del lado izquierdo:

- $`= \frac{a}{b} \cdot \left(\frac{c}{d}\right)^{-1}`$, por definición de división.
- $`= \frac{a}{b} \cdot \frac{d}{c}`$, por el inciso **c)**.
- $`= (a b^{-1})(d c^{-1})`$, por definición de división.
- $`= (ad)(b^{-1} c^{-1})`$, por asociativa y conmutativa.
- $`= (ad)(bc)^{-1}`$, porque $`(bc)(b^{-1}c^{-1}) = 1`$.
- $`= \frac{ad}{bc}`$, por definición de división.

> **Error típico.** Probar con números, por ejemplo $`a = 2`$ y $`b = 3`$, y darlo por demostrado. Un ejemplo muestra que la igualdad vale en ese caso, no en todos.

</details>

---

[← Volver al índice](../README.md)
