# Unidad 2 · Funciones y plano cartesiano

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-2.pdf)

Los números de ejercicio son los de la guía de problemas de Cálculo 2026. Las consignas están reformuladas y los gráficos son propios. Intentá resolver cada ejercicio antes de abrir la solución.

## Lo que hay que saber

**Una función** $`f : A \to B`$ le asigna a cada elemento de $`A`$ un elemento de $`B`$. Tiene que cumplir dos condiciones:

- **Existencia:** todos los elementos de $`A`$ tienen imagen.
- **Unicidad:** cada elemento de $`A`$ tiene una sola imagen.

**Tres conjuntos que conviene no confundir:**

- **Dominio** ($`A`$): los valores que se pueden usar como entrada.
- **Codominio** ($`B`$): el conjunto donde están las salidas.
- **Imagen:** los elementos de $`B`$ que la función realmente alcanza.

**En el plano**, un punto $`(x; y)`$ está en el gráfico de $`f`$ cuando $`f(x) = y`$. Un gráfico es el de una función si **ninguna recta vertical lo corta más de una vez**.

---

## Problemas básicos

### Ejercicio 2.1

Sean $`A = \{1, 2, 3, 4, 5\}`$ y $`B`$ el conjunto formado por rojo, azul, blanco, verde y amarillo. Decidir cuáles de estas correspondencias de $`A`$ en $`B`$ son funciones.

- **a)** $`f`$: 1&nbsp;→&nbsp;rojo, 2&nbsp;→&nbsp;azul, 3&nbsp;→&nbsp;blanco, 4&nbsp;→&nbsp;verde, 5&nbsp;→&nbsp;amarillo
- **b)** $`g`$: 1&nbsp;→&nbsp;blanco, 2&nbsp;→&nbsp;azul, 4&nbsp;→&nbsp;rojo, 5&nbsp;→&nbsp;verde
- **c)** $`h`$: 1&nbsp;→&nbsp;rojo, 2&nbsp;→&nbsp;rojo, 3&nbsp;→&nbsp;azul, 4&nbsp;→&nbsp;amarillo, 5&nbsp;→&nbsp;verde
- **d)** $`i`$: 1&nbsp;→&nbsp;azul, 1&nbsp;→&nbsp;verde, 2&nbsp;→&nbsp;blanco, 3&nbsp;→&nbsp;rojo, 4&nbsp;→&nbsp;amarillo, 5&nbsp;→&nbsp;azul

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Recorrer los elementos de $`A`$: cada uno tiene que aparecer, y con una sola imagen.

**a)** **Es función.** Los cinco elementos tienen exactamente una imagen.

**b)** **No es función.** Falta la imagen de $`3`$: no se cumple la existencia.

**c)** **Es función.** Los cinco elementos tienen una sola imagen. No importa que $`1`$ y $`2`$ compartan el rojo ni que el blanco quede sin usar.

**d)** **No es función.** Al $`1`$ le corresponden dos imágenes, azul y verde: no se cumple la unicidad.

> **Error típico.** Descartar **c)** porque se repite un color. Dos elementos del dominio pueden tener la misma imagen. Lo que no puede pasar es que uno tenga dos.

</details>

### Ejercicio 2.2

Ubicar los puntos en el plano cartesiano.

- **a)** $`(2; 5)`$
- **b)** $`(-3; 2\text{,}5)`$
- **c)** $`(4; -5)`$
- **d)** $`(-6; -3)`$
- **e)** $`(0; -3)`$
- **f)** $`\left(\frac{5}{2}; -2\right)`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** El primer número indica cuánto se avanza en horizontal y el segundo cuánto en vertical, siempre desde el origen.

![Los seis puntos en el plano](img/2-2-puntos.png)

- **a)** está en el primer cuadrante.
- **b)** está en el segundo.
- **c)** y **f)** están en el cuarto. En **f)**, $`\frac{5}{2} = 2\text{,}5`$.
- **d)** está en el tercero.
- **e)** está sobre el eje $`y`$, porque su primera coordenada es $`0`$. No pertenece a ningún cuadrante.

> **Error típico.** Invertir las coordenadas. El punto $`(0; -3)`$ está sobre el eje $`y`$, no sobre el eje $`x`$.

</details>

### Ejercicio 2.3

Graficar los siguientes subconjuntos del plano.

- **a)** los puntos $`(-1; 0)`$, $`(0; 0)`$, $`(0; 4)`$ y $`(5; -6)`$
- **b)** los $`(x; y)`$ con $`y = 5`$
- **c)** los $`(x; y)`$ con $`x = -2`$
- **d)** los $`(x; y)`$ con $`-1 \leq x \leq 1`$
- **e)** los $`(x; y)`$ con $`x \leq 0`$
- **f)** los $`(x; y)`$ con $`x > 0`$ y $`y > 0`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** La condición dice qué coordenada está limitada. La que no aparece puede tomar **cualquier valor**.

- **a)** Son solo cuatro puntos sueltos. No se unen.
- **b)** Una recta **horizontal**: $`y`$ vale siempre $`5`$ y $`x`$ es libre.
- **c)** Una recta **vertical**: $`x`$ vale siempre $`-2`$ e $`y`$ es libre.
- **d)** Una franja vertical entre $`x = -1`$ y $`x = 1`$, con los bordes incluidos.
- **e)** El semiplano a la izquierda del eje $`y`$, con el eje incluido.
- **f)** El primer cuadrante, sin los ejes, porque las desigualdades son estrictas.

![Los seis conjuntos](img/2-3-conjuntos.png)

Los bordes con línea llena están incluidos y los de línea punteada no.

> **Error típico.** En **b)**, dibujar un solo punto sobre el eje $`y`$. Son todos los puntos del plano que tienen altura $`5`$.

</details>

### Ejercicio 2.4

Sea $`f : ℝ \to ℝ`$ con $`f(x) = 3x - 1`$. Decidir cuáles de estos puntos están en su gráfico.

- **a)** $`(2; 5)`$
- **b)** $`(0; 1)`$
- **c)** $`(-2; -7)`$
- **d)** $`(-5; -14)`$
- **e)** $`\left(\frac{1}{3}; 0\right)`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Calcular $`f`$ en la primera coordenada y comparar con la segunda.

- **a)** $`f(2) = 6 - 1 = 5`$. **Está** en el gráfico.
- **b)** $`f(0) = 0 - 1 = -1`$, distinto de $`1`$. **No está.**
- **c)** $`f(-2) = -6 - 1 = -7`$. **Está.**
- **d)** $`f(-5) = -15 - 1 = -16`$, distinto de $`-14`$. **No está.**
- **e)** $`f\left(\frac{1}{3}\right) = 1 - 1 = 0`$. **Está.**

![La recta y los cinco puntos](img/2-4-recta.png)

> **Error típico.** En **d)**, calcular $`-15 + 1 = -14`$. Al restar $`1`$ a un número negativo, el resultado es más chico.

</details>

### Ejercicio 2.5

Decidir cuáles de estos gráficos corresponden a una función. La variable independiente está en el eje horizontal.

![Seis gráficos para clasificar](img/2-5-graficos.png)

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Imaginar una recta vertical que recorre el gráfico de izquierda a derecha. Si en algún momento lo corta en más de un punto, hay un valor con dos imágenes.

- **1: es función.** Sube y baja, pero cada vertical la corta una sola vez.
- **2: es función.** Es una función escalonada. En cada salto, el valor corresponde a uno solo de los dos escalones.
- **3: no es función.** Es una curva cerrada: las verticales que pasan por el medio la cortan dos veces.
- **4: es función**, con dominio $`ℝ - \{0\}`$. En $`x = 0`$ no hay punto, y en los demás hay uno solo.
- **5: no es función.** La curva va y vuelve en horizontal, y hay verticales que la cortan varias veces.
- **6: es función.** Es una recta no vertical.

![Una recta vertical corta más de una vez a los gráficos 3 y 5](img/2-5-verticales.png)

Los gráficos 1, 2, 4 y 6 son funciones si se toma como dominio el conjunto de los $`x`$ que tienen un punto en el gráfico.

> **Error típico.** Usar rectas horizontales. Que una horizontal corte varias veces al gráfico 1 no impide que sea función: eso se usa para estudiar la inyectividad, en la [unidad 3](../unidad-3/README.md).

</details>

### Ejercicio 2.6

Sea $`f : ℝ \to ℝ`$ con $`f(x) = x^2 - 1`$. Decidir cuáles de los números $`1`$, $`0`$, $`3`$ y $`-4`$ están en su imagen.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Un número $`k`$ está en la imagen si la ecuación $`f(x) = k`$ tiene **al menos una** solución real.

- **1:** $`x^2 - 1 = 1`$ da $`x^2 = 2`$, o sea $`x = \pm\sqrt{2}`$. **Está** en la imagen.
- **0:** $`x^2 - 1 = 0`$ da $`x^2 = 1`$, o sea $`x = \pm 1`$. **Está.**
- **3:** $`x^2 - 1 = 3`$ da $`x^2 = 4`$, o sea $`x = \pm 2`$. **Está.**
- **−4:** $`x^2 - 1 = -4`$ da $`x^2 = -3`$, que no tiene solución real. **No está.**

En general, como $`x^2 \geq 0`$, siempre es $`f(x) \geq -1`$. La imagen es $`[-1, +\infty)`$.

> **Error típico.** Calcular $`f(1)`$, $`f(0)`$, $`f(3)`$ y $`f(-4)`$. Los números dados son posibles **salidas**, no entradas.

</details>

---

## Problemas avanzados

### Ejercicio 2.7

Hallar la imagen de cada función. En la guía es opcional.

- **a)** $`f : ℝ \to ℝ`$ con $`f(x) = x^2`$
- **b)** $`f : ℝ \to ℝ`$ con $`f(x) = x + 3`$
- **c)** $`f : ℕ \to ℕ`$ con $`f(x) = x^2`$
- **d)** la función que a cada palabra en español le asigna su letra inicial, con las cadenas de caracteres como codominio
- **e)** $`f : ℝ \to ℝ`$ con $`f(x) = x^4 + x + 3`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Hay que mostrar dos cosas: que los valores no se salen del conjunto propuesto y que **todos** los de ese conjunto se alcanzan.

**a)** Un cuadrado nunca es negativo. Y todo $`k \geq 0`$ se alcanza, con $`x = \sqrt{k}`$. La imagen es $`[0, +\infty)`$.

**b)** Dado cualquier $`k`$ real, $`x + 3 = k`$ tiene solución: $`x = k - 3`$. La imagen es $`ℝ`$.

**c)** Ahora solo entran números naturales, así que la imagen son los **cuadrados perfectos**: $`\{1, 4, 9, 16, 25, \dots\}`$. Si en el curso $`0`$ se cuenta como natural, también está el $`0`$.

**d)** La imagen son las **letras con las que empieza alguna palabra**, no todas las cadenas de caracteres. Sin distinguir mayúsculas ni tildes, son las 27 letras del alfabeto: hasta las menos frecuentes tienen palabras, como ñandú, kilo, wafle o xilofón.

**e)** Cuando $`x \to \pm\infty`$, $`f(x) \to +\infty`$. Entonces la imagen va desde el valor mínimo hasta $`+\infty`$, y hay que encontrar ese mínimo. La forma más directa usa derivadas, que se ven en la [unidad 7](../unidad-7/README.md):

<div align="center">

$`\displaystyle f'(x) = 4x^3 + 1 = 0 \quad\Rightarrow\quad x^3 = -\frac{1}{4}`$

</div>

Llamemos $`c = \frac{1}{\sqrt[3]{4}} \approx 0\text{,}63`$. La derivada se anula solo en $`x = -c`$: antes es negativa y después es positiva, así que ahí está el mínimo. Para calcularlo usamos que $`(-c)^3 = -\frac{1}{4}`$:

<div align="center">

$`\displaystyle \begin{aligned}
f(-c) &= (-c)(-c)^3 + (-c) + 3 \\[6pt]
&= \frac{c}{4} - c + 3 \\[6pt]
&= 3 - \frac{3}{4}c \approx 2\text{,}53
\end{aligned}`$

</div>

Como $`f`$ es continua, toma todos los valores desde ahí. La imagen es:

<div align="center">

$`\displaystyle \left[3 - \frac{3}{4\sqrt[3]{4}}, +\infty\right)`$

</div>

*Verificación sin derivadas.* Restando el mínimo queda un producto que nunca es negativo, porque $`4c^3 = 1`$:

<div align="center">

$`\displaystyle f(x) - f(-c) = (x + c)^2\left[(x - c)^2 + 2c^2\right]`$

</div>

![Gráfico de x⁴ + x + 3 con su mínimo](img/2-7e.png)

> **Error típico.** En **e)**, decir que la imagen es $`[3, +\infty)`$ porque $`x^4 \geq 0`$. El término $`x`$ puede ser negativo: por ejemplo, $`f(-0\text{,}5) = 2\text{,}5625`$.

</details>

### Ejercicio 2.8

Estas relaciones se dan de $`ℝ`$ en $`ℝ`$. Modificar el dominio cuando haga falta para que sean funciones.

- **a)** $`f(x) = \frac{1}{x}`$
- **b)** $`g(x) = \frac{2}{x + 3}`$
- **c)** $`h(x) = \sqrt{x}`$
- **d)** $`i(x) = \sqrt{x + 5}`$
- **e)** $`j(x) = \frac{5}{x^2 + 4}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Falla la existencia donde la cuenta no se puede hacer. En ℝ no se puede dividir por cero ni sacar la raíz cuadrada de un número negativo. Damos en cada caso el dominio más grande posible.

**a)** El denominador se anula en $`x = 0`$. Dominio: $`ℝ - \{0\}`$.

**b)** El denominador se anula cuando $`x + 3 = 0`$, o sea en $`x = -3`$. Dominio: $`ℝ - \{-3\}`$.

**c)** Se necesita $`x \geq 0`$. Dominio: $`[0, +\infty)`$.

**d)** Se necesita $`x + 5 \geq 0`$, o sea $`x \geq -5`$. Dominio: $`[-5, +\infty)`$.

**e)** Como $`x^2 \geq 0`$, el denominador cumple $`x^2 + 4 \geq 4`$ y nunca se anula. **No hay que modificar nada**: con dominio $`ℝ`$ ya es una función.

> **Errores típicos.** En **d)**, excluir los números negativos: $`x = -1`$ sirve, porque $`\sqrt{-1 + 5} = 2`$. En **e)**, sacar $`x = 2`$ y $`x = -2`$: esos valores anulan $`x^2 - 4`$, no $`x^2 + 4`$.

</details>

### Ejercicio 2.9

Decidir cuál de las funciones corresponde al gráfico.

![Recta que pasa por (−1; 0) y (0; 1)](img/2-9-recta.png)

- **a)** $`f(x) = x^2`$
- **b)** $`f(x) = 2x + 5`$
- **c)** $`f(x) = x + 1`$
- **d)** $`f(x) = -x - 1`$
- **e)** $`f(x) = \frac{x}{2}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Leer dos puntos claros del gráfico y ver qué fórmula los cumple. Dos puntos alcanzan para determinar una recta.

El gráfico es una recta que pasa por $`(0; 1)`$ y por $`(-1; 0)`$. La respuesta es **c)**, $`f(x) = x + 1`$, porque $`f(0) = 1`$ y $`f(-1) = 0`$. También coincide la pendiente: al avanzar $`1`$ se sube $`1`$.

Las demás no pasan por $`(0; 1)`$:

- **a)** $`f(0) = 0`$. Además, su gráfico es una parábola.
- **b)** $`f(0) = 5`$.
- **d)** $`f(0) = -1`$. Además, es decreciente.
- **e)** $`f(0) = 0`$.

</details>

---

[← Volver al índice](../README.md)
