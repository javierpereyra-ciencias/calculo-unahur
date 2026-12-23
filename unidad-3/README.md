# Unidad 3 · Inyectividad, sobreyectividad, inversa y composición

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-3.pdf)

Los números de ejercicio son los de la guía de problemas de Cálculo 2026. Las consignas están reformuladas. Intentá resolver cada ejercicio antes de abrir la solución.

## Lo que hay que saber

Para una función $`f : A \to B`$:

| Concepto | Qué significa | Cómo se demuestra |
|---|---|---|
| **Inyectiva** | Entradas distintas dan salidas distintas | Suponer $`f(a) = f(b)`$ y llegar a $`a = b`$ |
| **Sobreyectiva** | Todo elemento de $`B`$ es alcanzado | Tomar $`y \in B`$ y encontrar $`x \in A`$ con $`f(x) = y`$ |
| **Biyectiva** | Es inyectiva y sobreyectiva | Probar las dos cosas |

- Para probar que **no** se cumple alcanza con un contraejemplo.
- Solo las funciones biyectivas tienen inversa $`f^{-1} : B \to A`$, que cumple $`f^{-1}(f(x)) = x`$ y $`f(f^{-1}(y)) = y`$.
- El dominio y el codominio son parte de la función: si cambian, puede cambiar la respuesta.

En esta unidad $`ℕ = \{1, 2, 3, \dots\}`$ y $`ℕ_0 = \{0, 1, 2, \dots\}`$. Además, $`ℝ_{\neq a}`$ son todos los reales menos $`a`$, y $`ℝ_{\geq 0}`$ son los reales mayores o iguales que cero.

---

## Problemas básicos

### Ejercicio 3.1

Decidir con el gráfico cuáles de estas funciones son inyectivas.

- **a)** $`f : ℝ \to ℝ, \; f(x) = x^5 + 4x + 3 - 2`$
- **b)** $`f : ℝ \to ℝ, \; f(x) = \frac{1}{4}x^5 - 10x^3 + 4x + 3 - 2`$
- **c)** $`f : ℝ_{\neq 7} \to ℝ, \; f(x) = \dfrac{3x^4 + 2x^3 + 6}{x - 7}`$
- **d)** $`f : ℝ \to ℝ`$, definida por tramos:

<div align="center">

$`\displaystyle f(x) = \begin{cases} 5 & \text{si } x \leq 2 \\ x^2 - 6x + 10 & \text{si } 2 < x < 5 \\ 4x - 15 & \text{si } x \geq 5 \end{cases}`$

</div>

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Prueba de la recta horizontal: la función es inyectiva si ninguna recta horizontal corta al gráfico más de una vez.

![Gráficos de las cuatro funciones con rectas horizontales](img/3-1-inyectividad-grafica.png)

**a) Es inyectiva.** El gráfico siempre sube, así que cada recta horizontal lo corta una sola vez. Se confirma con cuentas: si $`a < b`$, entonces $`a^5 < b^5`$ y $`4a < 4b`$. Sumando, $`f(a) < f(b)`$. Dos entradas distintas nunca dan el mismo valor.

**b) No es inyectiva.** La recta $`y = 1`$ corta al gráfico cinco veces. Al plantear $`f(x) = 1`$ queda:

<div align="center">

$`\displaystyle \begin{gathered} \tfrac{1}{4}x^5 - 10x^3 + 4x = 0 \\[6pt] \iff x\left(\tfrac{1}{4}x^4 - 10x^2 + 4\right) = 0 \end{gathered}`$

</div>

Una solución es $`x = 0`$. Las otras salen de $`x^2 = 20 \pm \sqrt{384}`$, es decir, $`x \approx \pm 0\text{,}64`$ y $`x \approx \pm 6\text{,}29`$.

**c) No es inyectiva.** Buscamos otro punto que valga lo mismo que $`f(0) = -\frac{6}{7}`$:

<div align="center">

$`\displaystyle \begin{gathered} \frac{3x^4 + 2x^3 + 6}{x - 7} = -\frac{6}{7} \\[6pt] \iff 21x^4 + 14x^3 + 6x = 0 \\[6pt] \iff x\,(21x^3 + 14x^2 + 6) = 0 \end{gathered}`$

</div>

Además de $`x = 0`$, el polinomio $`q(x) = 21x^3 + 14x^2 + 6`$ tiene una raíz entre $`-1`$ y $`-0\text{,}9`$, porque $`q(-1) = -1 < 0`$ y $`q(-0\text{,}9) \approx 2\text{,}03 > 0`$. Esa raíz es $`x \approx -0\text{,}97`$. Entonces $`f(-0\text{,}97) \approx f(0)`$, con dos entradas distintas.

**d) No es inyectiva.** Para $`x \leq 2`$ la función es constante: $`f(0) = f(1) = 5`$.

**Respuesta:** solo la función del inciso **a)** es inyectiva.

> **Error típico.** Mirar una sola zona del gráfico. En **c)**, con una escala grande, no se nota que la curva sube y baja cerca de $`x = 0`$. Conviene hacer zoom.

</details>

### Ejercicio 3.2

Encontrar las parejas de funciones inversas usando la composición.

- $`f_1 : ℝ_{\geq 0} \to ℝ_{\geq 0}, \; f_1(x) = x^2`$
- $`f_2 : ℝ \to ℝ, \; f_2(x) = 2x + 2`$
- $`f_3 : ℝ_{\neq 4} \to ℝ_{\neq 0}, \; f_3(x) = \dfrac{1}{x - 4}`$
- $`f_4 : ℝ \to ℝ, \; f_4(x) = \dfrac{x - 2}{2}`$
- $`f_5 : ℝ_{\neq 0} \to ℝ_{\neq 4}, \; f_5(x) = \dfrac{1}{x} + 4`$
- $`f_6 : ℝ_{\geq 0} \to ℝ_{\geq 0}, \; f_6(x) = \sqrt{x}`$
- $`f_7 : ℝ \to ℝ, \; f_7(x) = (x + 5)(x - 4) + 2`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Dos funciones son inversas si al componerlas, **en los dos órdenes**, se vuelve a $`x`$. También tienen que coincidir los conjuntos: el dominio de una es el codominio de la otra.

**Pareja $`f_1`$ y $`f_6`$**

<div align="center">

$`\displaystyle \begin{gathered} f_1(f_6(x)) = \left(\sqrt{x}\right)^2 = x \\[6pt] f_6(f_1(x)) = \sqrt{x^2} = |x| = x \end{gathered}`$

</div>

El último paso vale porque $`x \geq 0`$.

![Gráficos de x al cuadrado y raíz de x, simétricos respecto de la recta y = x](img/3-2-simetria-inversa.png)

**Pareja $`f_2`$ y $`f_4`$**

<div align="center">

$`\displaystyle \begin{gathered} f_2(f_4(x)) = 2 \cdot \frac{x - 2}{2} + 2 = x \\[6pt] f_4(f_2(x)) = \frac{(2x + 2) - 2}{2} = x \end{gathered}`$

</div>

**Pareja $`f_3`$ y $`f_5`$**

<div align="center">

$`\displaystyle \begin{gathered} f_3(f_5(x)) = \frac{1}{\left(\frac{1}{x} + 4\right) - 4} = \frac{1}{\frac{1}{x}} = x \\[6pt] f_5(f_3(x)) = \frac{1}{\frac{1}{x - 4}} + 4 = (x - 4) + 4 = x \end{gathered}`$

</div>

**La función $`f_7`$ no tiene pareja.** No es inyectiva, porque $`f_7(-5) = 2`$ y $`f_7(4) = 2`$. Sin inyectividad no hay inversa.

**Respuesta:** las parejas son $`f_1`$ con $`f_6`$, $`f_2`$ con $`f_4`$ y $`f_3`$ con $`f_5`$. La función $`f_7`$ queda sola.

> **Error típico.** Componer en un solo orden. Si el dominio de $`x^2`$ fuera todo $`ℝ`$, seguiría valiendo $`(\sqrt{x})^2 = x`$, pero $`\sqrt{x^2} = |x|`$ no siempre es $`x`$.

</details>

---

## Problemas avanzados

### Ejercicio 3.3

Decidir cuáles son inyectivas y demostrarlo por definición.

- **a)** $`f : ℝ \to ℝ, \; f(x) = 3x + 5`$
- **b)** $`f : ℝ \to ℝ, \; f(x) = (x - 1)(x - 2)(x + 2)`$
- **c)** $`f : ℝ_{\neq 0} \to ℝ, \; f(x) = \dfrac{1}{x}`$
- **d)** $`f : ℝ \to ℝ, \; f(x) = 5`$
- **e)** $`f : ℕ \to ℕ, \; f(x) = x^2`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Suponer $`f(a) = f(b)`$ y ver si eso obliga a que $`a = b`$. Si no, mostrar dos entradas distintas con la misma salida.

**a) Es inyectiva.** Sean $`a, b \in ℝ`$ con $`f(a) = f(b)`$:

<div align="center">

$`\displaystyle 3a + 5 = 3b + 5 \implies 3a = 3b \implies a = b`$

</div>

**b) No es inyectiva.** El producto se anula en $`1`$, en $`2`$ y en $`-2`$. Entonces $`f(1) = f(2) = 0`$, con $`1 \neq 2`$.

**c) Es inyectiva.** Sean $`a, b \neq 0`$ con $`f(a) = f(b)`$. Multiplicamos los dos lados por $`ab`$, que no es cero:

<div align="center">

$`\displaystyle \frac{1}{a} = \frac{1}{b} \implies b = a`$

</div>

**d) No es inyectiva.** Es constante: $`f(0) = f(1) = 5`$, con $`0 \neq 1`$.

**e) Es inyectiva.** Sean $`a, b \in ℕ`$ con $`f(a) = f(b)`$:

<div align="center">

$`\displaystyle a^2 = b^2 \implies (a - b)(a + b) = 0`$

</div>

Como $`a`$ y $`b`$ son positivos, $`a + b > 0`$. Entonces el factor que se anula es $`a - b`$, y queda $`a = b`$.

**Respuesta:** son inyectivas **a)**, **c)** y **e)**.

> **Error típico.** Decir que $`x^2`$ nunca es inyectiva. En $`ℝ`$ no lo es, porque $`f(-1) = f(1)`$, pero en $`ℕ`$ sí, porque no hay negativos.

</details>

### Ejercicio 3.4

Decidir cuáles son sobreyectivas y demostrarlo por definición.

- **a)** $`f : ℝ_{\neq 0} \to ℝ, \; f(x) = \dfrac{1}{x}`$
- **b)** $`f : ℝ_{\neq 0} \to ℝ, \; f(x) = x`$
- **c)** $`f : ℝ \to ℝ, \; f(x) = x^2`$
- **d)** $`f : ℕ \to ℤ, \; f(x) = -x^2`$
- **e)** $`f : ℝ \to ℝ, \; f(x) = 3x + 5`$
- **f)** (opcional) $`f : ℕ \to ℕ_0`$, que devuelve $`x`$ si $`x`$ es par y $`0`$ si $`x`$ es impar

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Tomar un $`y`$ cualquiera del codominio y tratar de despejar un $`x`$ del dominio. Si algún $`y`$ no se alcanza, no es sobreyectiva.

**a) No es sobreyectiva.** El $`0`$ está en el codominio, pero $`\frac{1}{x} = 0`$ no tiene solución: multiplicando por $`x`$ quedaría $`1 = 0`$.

**b) No es sobreyectiva.** Para obtener $`0`$ haría falta $`x = 0`$, que no está en el dominio.

**c) No es sobreyectiva.** El $`-1`$ está en el codominio, pero $`x^2 = -1`$ no tiene solución real.

**d) No es sobreyectiva.** El $`1`$ está en $`ℤ`$, pero $`-x^2`$ siempre es negativo para $`x \in ℕ`$.

**e) Es sobreyectiva.** Sea $`y \in ℝ`$. Despejamos de $`3x + 5 = y`$ y obtenemos $`x = \frac{y - 5}{3}`$, que es un número real. Comprobamos:

<div align="center">

$`\displaystyle f\left(\frac{y - 5}{3}\right) = 3 \cdot \frac{y - 5}{3} + 5 = y`$

</div>

**f) No es sobreyectiva.** Todas las salidas son pares o cero. El $`1`$ está en $`ℕ_0`$ y nunca se alcanza.

**Respuesta:** solo es sobreyectiva la del inciso **e)**.

> **Error típico.** Despejar $`x`$ y no controlar que pertenezca al dominio. En **b)** el despeje da $`x = 0`$, y ahí está la trampa.

</details>

### Ejercicio 3.5

Ajustar dominio y codominio para que resulten biyectivas.

- **a)** $`f : ℝ_{\neq 0} \to ℝ, \; f(x) = \dfrac{1}{x}`$
- **b)** $`f : ℝ \to ℝ, \; f(x) = x^2`$
- **c)** $`f : ℝ \to ℝ, \; f(x) = x^3`$
- **d)** $`f : ℕ \to ℕ_0`$, que devuelve $`x`$ si $`x`$ es par y $`0`$ si $`x`$ es impar

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Se achica el **dominio** para sacar repeticiones y se achica el **codominio** hasta dejar solo la imagen. Puede haber más de una respuesta correcta.

**a)** Ya es inyectiva (ejercicio 3.3 c). Solo sobra el $`0`$ del codominio:

<div align="center">

$`\displaystyle f : ℝ_{\neq 0} \to ℝ_{\neq 0}, \quad f(x) = \frac{1}{x}`$

</div>

Es sobreyectiva: dado $`y \neq 0`$, tomamos $`x = \frac{1}{y} \neq 0`$ y resulta $`f(x) = y`$.

**b)** Falla la inyectividad, porque $`f(-1) = f(1)`$, y también la sobreyectividad, porque no hay salidas negativas. Nos quedamos con una mitad:

<div align="center">

$`\displaystyle f : ℝ_{\geq 0} \to ℝ_{\geq 0}, \quad f(x) = x^2`$

</div>

- *Inyectiva:* si $`a^2 = b^2`$ con $`a, b \geq 0`$, entonces $`\sqrt{a^2} = \sqrt{b^2}`$, o sea $`a = b`$.
- *Sobreyectiva:* dado $`y \geq 0`$, tomamos $`x = \sqrt{y} \geq 0`$ y resulta $`f(x) = y`$.

También sirve $`f : ℝ_{\leq 0} \to ℝ_{\geq 0}`$.

**c)** Ya es biyectiva, no hay nada que ajustar.

- *Inyectiva:* si $`a^3 = b^3`$, entonces $`(a - b)(a^2 + ab + b^2) = 0`$. El segundo factor se puede escribir así:

<div align="center">

$`\displaystyle a^2 + ab + b^2 = \left(a + \frac{b}{2}\right)^2 + \frac{3b^2}{4}`$

</div>

Es una suma de cuadrados, que solo se anula si $`a = b = 0`$. En cualquier caso, $`a = b`$.

- *Sobreyectiva:* dado $`y \in ℝ`$, tomamos $`x = \sqrt[3]{y}`$ y resulta $`f(x) = y`$.

**d)** Todos los impares van a parar al $`0`$, así que conservamos uno solo, por ejemplo el $`1`$. En el codominio dejamos únicamente lo que se alcanza:

<div align="center">

$`\displaystyle f : \{1, 2, 4, 6, 8, \dots\} \to \{0, 2, 4, 6, 8, \dots\}`$

</div>

- *Inyectiva:* el $`1`$ es el único que va al $`0`$ y cada par va a sí mismo.
- *Sobreyectiva:* al $`0`$ se llega desde el $`1`$, y a cada par positivo, desde él mismo.

> **Error típico.** Ajustar solo el codominio. En **b)**, con $`f : ℝ \to ℝ_{\geq 0}`$, la función es sobreyectiva pero sigue sin ser inyectiva.

</details>

### Ejercicio 3.6

¿Existe alguna función que no se pueda volver biyectiva ajustando su dominio y su codominio?

<details>
<summary><b>Ver solución</b></summary>

**No existe.** Siempre se puede, sin importar cuál sea la función $`f : A \to B`$, con $`A`$ no vacío.

**Justificación.** Elegimos un elemento cualquiera $`x_0 \in A`$ y nos quedamos solo con él y con su imagen:

<div align="center">

$`\displaystyle f : \{x_0\} \to \{f(x_0)\}`$

</div>

- *Inyectiva:* hay una sola entrada, no puede haber dos distintas con la misma salida.
- *Sobreyectiva:* el único elemento del codominio es $`f(x_0)`$, y se alcanza desde $`x_0`$.

**Una versión que conserva más.** El ajuste anterior deja un solo punto. Para perder lo menos posible:

1. Se reemplaza el codominio por la imagen de $`f`$. Así es sobreyectiva.
2. Por cada valor de la imagen se elige **una** entrada que lo produzca y se descartan las demás. Así es inyectiva.

Es lo que hicimos en el ejercicio 3.5.

</details>

### Ejercicio 3.7

Hallar la inversa de cada función. Si no es biyectiva, ajustar antes dominio y codominio.

- **a)** $`f : ℝ \to ℝ, \; f(x) = 5x + 5`$
- **b)** $`f : ℝ_{\neq 2} \to ℝ, \; f(x) = \dfrac{x + 1}{x - 2}`$
- **c)** $`f : ℝ \to ℝ, \; f(x) = x^2`$
- **d)** $`f : ℝ \to ℝ, \; f(x) = 8`$
- **e)** $`f : ℝ \to ℝ, \; f(x) = \sqrt[3]{x}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Se plantea $`y = f(x)`$ y se despeja $`x`$. El despeje muestra también qué valores hay que sacar.

**a)** Es biyectiva: de $`5a + 5 = 5b + 5`$ sale $`a = b`$, y el despeje funciona para todo $`y`$ real.

<div align="center">

$`\displaystyle \begin{gathered} y = 5x + 5 \\[6pt] \implies x = \frac{y - 5}{5} \\[6pt] f^{-1} : ℝ \to ℝ, \quad f^{-1}(x) = \frac{x - 5}{5} \end{gathered}`$

</div>

*Verificación:* $`f(f^{-1}(x)) = 5 \cdot \frac{x - 5}{5} + 5 = x`$ y $`f^{-1}(f(x)) = \frac{(5x + 5) - 5}{5} = x`$.

**b)** Despejamos:

<div align="center">

$`\displaystyle \begin{gathered} y = \frac{x + 1}{x - 2} \\[6pt] \implies xy - 2y = x + 1 \\[6pt] \implies x(y - 1) = 2y + 1 \\[6pt] \implies x = \frac{2y + 1}{y - 1} \end{gathered}`$

</div>

El último paso necesita $`y \neq 1`$. Y si $`y = 1`$, la ecuación quedaría $`0 = 3`$: el $`1`$ no se alcanza nunca. Por eso lo sacamos del codominio.

- *Inyectiva:* cada $`y`$ alcanzado determina un único $`x`$.
- *Sobreyectiva sobre $`ℝ_{\neq 1}`$:* el $`x`$ obtenido está en el dominio, porque $`\frac{2y + 1}{y - 1} = 2`$ llevaría a $`1 = -2`$.

<div align="center">

$`\displaystyle \begin{gathered} f : ℝ_{\neq 2} \to ℝ_{\neq 1} \\[6pt] f^{-1} : ℝ_{\neq 1} \to ℝ_{\neq 2}, \quad f^{-1}(x) = \frac{2x + 1}{x - 1} \end{gathered}`$

</div>

*Verificación:*

<div align="center">

$`\displaystyle \begin{aligned} f(f^{-1}(x)) &= \frac{\frac{2x + 1}{x - 1} + 1}{\frac{2x + 1}{x - 1} - 2} \\[6pt] &= \frac{(2x + 1) + (x - 1)}{(2x + 1) - 2(x - 1)} \\[6pt] &= \frac{3x}{3} = x \end{aligned}`$

</div>

<div align="center">

$`\displaystyle \begin{aligned} f^{-1}(f(x)) &= \frac{2 \cdot \frac{x + 1}{x - 2} + 1}{\frac{x + 1}{x - 2} - 1} \\[6pt] &= \frac{2(x + 1) + (x - 2)}{(x + 1) - (x - 2)} \\[6pt] &= \frac{3x}{3} = x \end{aligned}`$

</div>

**c)** No es biyectiva. Con el ajuste del ejercicio 3.5 b:

<div align="center">

$`\displaystyle \begin{gathered} f : ℝ_{\geq 0} \to ℝ_{\geq 0} \\[6pt] f^{-1} : ℝ_{\geq 0} \to ℝ_{\geq 0}, \quad f^{-1}(x) = \sqrt{x} \end{gathered}`$

</div>

Si en cambio se elige el dominio $`ℝ_{\leq 0}`$, la inversa es $`f^{-1}(x) = -\sqrt{x}`$.

**d)** Es constante, así que hay que dejar una sola entrada y una sola salida. Por ejemplo, con el $`0`$:

<div align="center">

$`\displaystyle \begin{gathered} f : \{0\} \to \{8\} \\[6pt] f^{-1} : \{8\} \to \{0\}, \quad f^{-1}(8) = 0 \end{gathered}`$

</div>

En lugar del $`0`$ sirve cualquier otro número real.

**e)** Es biyectiva: si $`\sqrt[3]{a} = \sqrt[3]{b}`$, elevando al cubo queda $`a = b`$, y dado $`y`$ real alcanza con tomar $`x = y^3`$.

<div align="center">

$`\displaystyle f^{-1} : ℝ \to ℝ, \quad f^{-1}(x) = x^3`$

</div>

*Verificación:* $`(\sqrt[3]{x})^3 = x`$ y $`\sqrt[3]{x^3} = x`$.

> **Error típico.** Confundir la inversa $`f^{-1}(x)`$ con $`\frac{1}{f(x)}`$. En **a)**, $`f^{-1}(x) = \frac{x - 5}{5}`$, que no tiene nada que ver con $`\frac{1}{5x + 5}`$.

</details>

### Ejercicio 3.8

Una pelota se lanza hacia arriba. Su altura en metros a los $`t`$ segundos es $`h(t) = -5t^2 + 20t + \frac{3}{2}`$.

- **a)** Graficar $`h`$ para $`t \in [0, 5]`$, con los ejes identificados.
- **b)** ¿Es inyectiva?
- **c)** Estimar cuándo toca el suelo e interpretar el corte con el eje horizontal.

<details>
<summary><b>Ver solución</b></summary>

**a)** Es una parábola con las ramas hacia abajo. El vértice está en:

<div align="center">

$`\displaystyle \begin{gathered} t_v = -\frac{b}{2a} = -\frac{20}{2 \cdot (-5)} = 2 \\[6pt] h(2) = -20 + 40 + \tfrac{3}{2} = 21\text{,}5 \end{gathered}`$

</div>

| $`t`$ (s) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $`h(t)`$ (m) | 1,5 | 16,5 | 21,5 | 16,5 | 1,5 | −23,5 |

![Altura de la pelota en función del tiempo](img/3-8-pelota.png)

**b) No es inyectiva.** De la tabla, $`h(0) = h(4) = 1\text{,}5`$. Tiene sentido físico: la pelota pasa por la misma altura una vez al subir y otra al bajar.

**c)** En el gráfico, la curva corta el eje horizontal **cerca de los 4,1 segundos**. Para comprobarlo resolvemos $`h(t) = 0`$. Como $`h(t) = -5(t - 2)^2 + 21\text{,}5`$:

<div align="center">

$`\displaystyle \begin{gathered} (t - 2)^2 = \frac{21\text{,}5}{5} = 4\text{,}3 \\[6pt] t = 2 \pm \sqrt{4\text{,}3} \\[6pt] t_1 \approx -0\text{,}07 \quad \text{y} \quad t_2 \approx 4\text{,}07 \end{gathered}`$

</div>

Descartamos $`t_1`$ porque es anterior al lanzamiento. La pelota toca el suelo a los **4,07 s**, aproximadamente.

*Interpretación:* el corte con el eje horizontal es el instante en que la altura es cero. Después de ese momento la fórmula da alturas negativas y deja de describir el movimiento.

> **Error típico.** Leer el gráfico como si fuera la trayectoria. El eje horizontal es el tiempo, no la distancia: la pelota puede estar subiendo y bajando en línea recta.

</details>

### Ejercicio 3.9

Una caja de 10 cm de largo, 8 cm de ancho y 6 cm de alto se sumerge en un líquido corrosivo. Por hora pierde 0,1 cm de largo, 0,05 cm de ancho y 0,02 cm de alto.

- **a)** Escribir cada medida en función del tiempo $`t`$, en horas.
- **b)** Escribir el volumen $`v(t)`$.
- **c)** Graficar $`v(t)`$.
- **d)** ¿Qué pasa en $`v(100)`$ y qué significa?

<details>
<summary><b>Ver solución</b></summary>

**a)** Cada medida empieza en su valor inicial y baja a ritmo constante:

<div align="center">

$`\displaystyle \begin{gathered} l(t) = 10 - 0\text{,}1t \\[6pt] a(t) = 8 - 0\text{,}05t \\[6pt] h(t) = 6 - 0\text{,}02t \end{gathered}`$

</div>

*Dominio.* El tiempo empieza en $`0`$ y ninguna medida puede ser negativa:

- el largo se anula en $`t = \frac{10}{0\text{,}1} = 100`$
- el ancho se anularía en $`t = \frac{8}{0\text{,}05} = 160`$
- el alto se anularía en $`t = \frac{6}{0\text{,}02} = 300`$

El largo se termina primero. Por eso el dominio de las tres es $`[0, 100]`$:

<div align="center">

$`\displaystyle \begin{gathered} l : [0, 100] \to [0, 10] \\[6pt] a : [0, 100] \to [3, 8] \\[6pt] h : [0, 100] \to [4, 6] \end{gathered}`$

</div>

**b)** Multiplicamos las tres medidas:

<div align="center">

$`\displaystyle \begin{gathered} v : [0, 100] \to [0, 480] \\[6pt] v(t) = (10 - 0\text{,}1t)(8 - 0\text{,}05t)(6 - 0\text{,}02t) \end{gathered}`$

</div>

Desarrollado:

<div align="center">

$`\displaystyle v(t) = 480 - 9\text{,}4t + 0\text{,}056t^2 - 0\text{,}0001t^3`$

</div>

*Codominio.* Los tres factores bajan sin llegar a ser negativos, así que el volumen siempre baja, desde $`v(0) = 480`$ hasta $`v(100) = 0`$, en cm³.

**c)** La curva baja de 480 cm³ a 0 y cada vez cae más despacio.

![Volumen de la caja en función del tiempo](img/3-9-volumen-caja.png)

**d)** A las 100 horas:

<div align="center">

$`\displaystyle \begin{aligned} v(100) &= (10 - 10)(8 - 5)(6 - 2) \\[6pt] &= 0 \cdot 3 \cdot 4 = 0 \end{aligned}`$

</div>

El volumen es cero porque el largo llegó a cero: **la caja se consumió por completo**. El ancho y el alto darían 3 cm y 4 cm, pero sin largo ya no hay caja. Para $`t > 100`$ el modelo no tiene sentido.

> **Error típico.** Tomar como dominio todo $`ℝ`$, o llegar hasta $`t = 300`$, que es cuando se anula el alto. Manda la medida que se termina **primero**.

</details>

### Ejercicio 3.10

El caudal de un río, en m³/s, se modela con una función lineal $`Q(t)`$, con $`t`$ en horas del día. A las 6:00 es de 80 m³/s y a las 12:00 es de 140 m³/s.

- **a)** Hallar $`Q(t)`$.
- **b)** Demostrar que es biyectiva con dominio $`[6, 18]`$, eligiendo el codominio.
- **c)** ¿Hay algún instante en que el caudal cambie a razón de 10 m³/s por hora?

<details>
<summary><b>Ver solución</b></summary>

**a)** La recta pasa por $`(6, 80)`$ y $`(12, 140)`$. La pendiente es:

<div align="center">

$`\displaystyle m = \frac{140 - 80}{12 - 6} = \frac{60}{6} = 10`$

</div>

Con $`Q(6) = 80`$ queda $`10 \cdot 6 + b = 80`$, de donde $`b = 20`$:

<div align="center">

$`\displaystyle Q(t) = 10t + 20`$

</div>

*Verificación:* $`Q(12) = 120 + 20 = 140`$.

**b)** Como la recta sube, los valores extremos están en los bordes: $`Q(6) = 80`$ y $`Q(18) = 200`$. Elegimos:

<div align="center">

$`\displaystyle Q : [6, 18] \to [80, 200]`$

</div>

- *Inyectiva:* si $`10a + 20 = 10b + 20`$, entonces $`a = b`$.
- *Sobreyectiva:* dado $`y \in [80, 200]`$, tomamos $`t = \frac{y - 20}{10}`$. Está en el dominio, porque

<div align="center">

$`\displaystyle \begin{gathered} 80 \leq y \leq 200 \\[6pt] \implies 60 \leq y - 20 \leq 180 \\[6pt] \implies 6 \leq \frac{y - 20}{10} \leq 18 \end{gathered}`$

</div>

y además $`Q(t) = 10 \cdot \frac{y - 20}{10} + 20 = y`$.

Es inyectiva y sobreyectiva, entonces es biyectiva.

**c) Sí, en todos los instantes.** La tasa de cambio de una función lineal es su pendiente. Para dos horas distintas cualesquiera $`t_1`$ y $`t_2`$:

<div align="center">

$`\displaystyle \frac{Q(t_2) - Q(t_1)}{t_2 - t_1} = \frac{10t_2 - 10t_1}{t_2 - t_1} = 10`$

</div>

El caudal aumenta siempre a 10 m³/s por hora, no en un momento particular.

> **Error típico.** Confundir el caudal con su tasa de cambio. $`Q(t)`$ dice **cuánta** agua pasa por segundo; la pendiente dice **qué tan rápido** cambia ese valor.

</details>

### Ejercicio 3.11

Una IA genera imágenes de moléculas. Por cada átomo, la imagen suma 100 px de ancho y 150 px de alto. Solo se fotografían moléculas de agua, de tres átomos cada una.

- **a)** Escribir la cantidad total de píxeles en función de la cantidad de moléculas $`n`$.
- **b)** ¿Es inyectiva? ¿Es sobreyectiva?
- **c)** Con un tope de un millón de píxeles, ¿cuántas moléculas entran?
- **d)** Los formatos posibles usan 8, 24 o 48 bits por píxel y permiten $`2^8`$, $`2^{24}`$ o $`2^{48}`$ colores. Para fotografiar 300 moléculas con 40 Gb de almacenamiento, ¿cuál es la máxima cantidad de colores por píxel?

<details>
<summary><b>Ver solución</b></summary>

**a)** Son $`3n`$ átomos. La imagen mide $`100 \cdot 3n = 300n`$ px por $`150 \cdot 3n = 450n`$ px:

<div align="center">

$`\displaystyle \begin{gathered} P : ℕ \to ℕ \\[6pt] P(n) = 300n \cdot 450n = 135\,000\,n^2 \end{gathered}`$

</div>

El dominio es $`ℕ`$ porque se cuentan moléculas enteras. *Verificación:* $`P(1) = 135\,000 = 300 \cdot 450`$.

**b) Es inyectiva.** Si $`135\,000\,a^2 = 135\,000\,b^2`$, entonces $`a^2 = b^2`$, y como $`a`$ y $`b`$ son positivos, $`a = b`$.

**No es sobreyectiva.** El valor mínimo es $`P(1) = 135\,000`$, así que, por ejemplo, nunca se obtiene el $`1`$.

**c)** Buscamos el mayor $`n`$ con $`P(n) \leq 1\,000\,000`$:

<div align="center">

$`\displaystyle \begin{gathered} 135\,000\,n^2 \leq 1\,000\,000 \\[6pt] \implies n^2 \leq 7\text{,}41 \\[6pt] \implies n \leq 2\text{,}72 \end{gathered}`$

</div>

Como $`n`$ es entero, entran **2 moléculas**. *Verificación:* $`P(2) = 540\,000`$ entra y $`P(3) = 1\,215\,000`$ se pasa.

**d)** Primero, los píxeles de la imagen:

<div align="center">

$`\displaystyle P(300) = 135\,000 \cdot 300^2 = 12\,150\,000\,000`$

</div>

Ahora repartimos el almacenamiento entre los píxeles. El resultado depende de cómo se lea «40 Gb»:

- **Como gigabytes (GB).** Cada byte tiene 8 bits, así que son $`40 \cdot 10^9 \cdot 8 = 320 \cdot 10^9`$ bits:

<div align="center">

$`\displaystyle \frac{320 \cdot 10^9}{12\text{,}15 \cdot 10^9} \approx 26\text{,}3 \text{ bits por píxel}`$

</div>

Alcanza para el formato de 24 bits, pero no para el de 48. El máximo es $`2^{24} = 16\,777\,216`$ **colores**.

- **Como gigabits (Gb).** Son $`40 \cdot 10^9`$ bits:

<div align="center">

$`\displaystyle \frac{40 \cdot 10^9}{12\text{,}15 \cdot 10^9} \approx 3\text{,}3 \text{ bits por píxel}`$

</div>

No alcanza ni para el formato de 8 bits, así que ninguna de las tres opciones serviría.

**Respuesta:** en sentido estricto, «Gb» significa gigabits. Pero como la consigna ofrece formatos de 8, 24 y 48 bits, lo razonable es interpretar gigabytes y responder $`2^{24}`$ colores. Conviene aclarar en la resolución qué unidad se usó.

> **Error típico.** Mezclar bits con bytes. Un byte son 8 bits, y ese factor cambia por completo el resultado.

</details>

---

[← Volver al índice](../README.md)
