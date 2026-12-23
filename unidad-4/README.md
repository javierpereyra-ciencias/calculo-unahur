# Unidad 4 · Funciones polinómicas, racionales, exponenciales, logarítmicas y trigonométricas

[← Volver al índice](../README.md) · [Descargar en PDF](unidad-4.pdf)

Los números de ejercicio son los de la guía de problemas de Cálculo 2026. Las consignas están reformuladas. Intentá resolver cada ejercicio antes de abrir la solución.

## Lo que hay que saber

| Familia | Forma | Lo primero que hay que mirar |
|---|---|---|
| **Polinómica** | $`a_n x^n + \dots + a_1 x + a_0`$ | Las raíces y el grado: tiene, como máximo, tantas raíces como su grado |
| **Racional** | $`\dfrac{P(x)}{Q(x)}`$ | El dominio: hay que sacar los valores que anulan $`Q`$ |
| **Exponencial** | $`k \cdot b^x`$, con $`b > 0`$ y $`b \neq 1`$ | Crece si $`b > 1`$ y decrece si $`0 < b < 1`$ (con $`k > 0`$) |
| **Logarítmica** | $`\log_b(x)`$, con $`b > 0`$ y $`b \neq 1`$ | Es la inversa de la exponencial. Solo acepta $`x > 0`$ |
| **Trigonométrica** | $`\sin(x)`$, $`\cos(x)`$, $`\tan(x)`$ | Se repite: no es inyectiva si no se recorta el dominio |

- **Raíz:** valor de $`x`$ donde la función vale cero. Un producto es cero si y solo si alguno de sus factores es cero.
- **Asíntota vertical:** recta $`x = p`$ cerca de la cual la función crece o decrece sin límite. Que el denominador se anule en $`p`$ **no alcanza**: si el factor se cancela con el numerador, puede quedar solo un hueco.
- **Porcentajes:** aumentar un 12 % es multiplicar por $`1\text{,}12`$. Bajar un 20 % es multiplicar por $`0\text{,}8`$. Si eso se repite en cada período, la función es exponencial.

En esta unidad $`ℕ = \{1, 2, 3, \dots\}`$ y $`ℝ_{>0}`$ son los reales mayores que cero.

---

## Problemas básicos

### Ejercicio 4.1

Encontrar las raíces de estas funciones de $`ℝ`$ en $`ℝ`$.

- **a)** $`f(x) = 7(x - 5)(x + 4)(x^2 + 1)`$
- **b)** $`f(x) = (3x + 1)(2x^2 + x)`$
- **c)** $`f(x) = 2x^2 + 2x + 2`$
- **d)** $`f(x) = (x - 1)(x + 1) - 3`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Si está factorizada, se iguala a cero cada factor. Si no lo está, primero hay que factorizar o usar la fórmula resolvente.

**a)** El $`7`$ nunca es cero. Miramos los demás factores:

- $`x - 5 = 0`$ da $`x = 5`$
- $`x + 4 = 0`$ da $`x = -4`$
- $`x^2 + 1 = 0`$ no tiene solución real, porque $`x^2 + 1 \geq 1`$

**Raíces:** $`5`$ y $`-4`$.

**b)** Sacamos factor común $`x`$ en el segundo paréntesis:

<div align="center">

$`\displaystyle f(x) = (3x + 1) \cdot x \cdot (2x + 1)`$

</div>

**Raíces:** $`-\frac{1}{3}`$, $`0`$ y $`-\frac{1}{2}`$.

**c)** Calculamos el discriminante, con $`a = b = c = 2`$:

<div align="center">

$`\displaystyle b^2 - 4ac = 4 - 16 = -12 < 0`$

</div>

**No tiene raíces reales.**

**d)** No está factorizada: el $`-3`$ queda afuera del producto. Desarrollamos:

<div align="center">

$`\displaystyle \begin{aligned} (x - 1)(x + 1) - 3 &= x^2 - 1 - 3 \\[6pt] &= x^2 - 4 \\[6pt] &= (x - 2)(x + 2) \end{aligned}`$

</div>

**Raíces:** $`2`$ y $`-2`$. *Verificación:* $`f(2) = 1 \cdot 3 - 3 = 0`$ y $`f(-2) = (-3)(-1) - 3 = 0`$.

> **Error típico.** En **d)**, responder $`1`$ y $`-1`$. Ahí se anula el producto, pero la función vale $`-3`$.

</details>

### Ejercicio 4.2

Dar una función polinómica que cumpla cada requisito.

- **a)** Grado 5 y cinco raíces reales distintas.
- **b)** Grado 5 y solo tres raíces reales.
- **c)** Grado 4 y ninguna raíz real.
- **d)** Grado 16 y ninguna raíz real.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Cada factor $`(x - r)`$ agrega la raíz $`r`$. El factor $`x^2 + 1`$ suma dos al grado sin agregar raíces reales. Hay infinitas respuestas correctas; estas son algunas.

**a)** Un factor por cada raíz, que son $`-2, -1, 0, 1`$ y $`2`$:

<div align="center">

$`\displaystyle f(x) = x(x - 1)(x + 1)(x - 2)(x + 2)`$

</div>

**b)** Tres factores con raíz y uno sin raíces reales. Las raíces son $`-1, 0`$ y $`1`$, y el grado es $`3 + 2 = 5`$:

<div align="center">

$`\displaystyle f(x) = x(x - 1)(x + 1)(x^2 + 1)`$

</div>

**c)** $`f(x) = x^4 + 1`$. Como $`x^4 \geq 0`$, resulta $`f(x) \geq 1`$ y nunca vale cero.

**d)** $`f(x) = x^{16} + 1`$, por la misma razón: 16 es par, así que $`x^{16} \geq 0`$.

> **Para pensar.** ¿Se puede pedir grado 5 y ninguna raíz real? No. Un polinomio de grado impar toma valores negativos y positivos, y su gráfico no tiene cortes, así que cruza el eje al menos una vez. Se justifica en la unidad 6, con continuidad.

</details>

### Ejercicio 4.3

Dos funciones son iguales si tienen el mismo dominio, el mismo codominio y la misma imagen en cada $`x`$. Decidir si estos pares son iguales.

- **a)** $`f, g : ℝ \to ℝ`$, con $`f(x) = 2x + 1`$ y $`g(x) = \frac{5x}{5x}(2x + 1)`$
- **b)** $`f, g : ℝ \to ℝ`$, con $`f(x) = 1`$ y $`g(x) = \frac{3x + 1}{3x + 1}`$
- **c)** $`f, g : ℝ_{\geq 0} \to ℝ`$, con $`f(x) = 1`$ y $`g(x) = \frac{3x + 1}{3x + 1}`$
- **d)** $`f, g : ℝ_{\geq 0} \to ℝ`$, con $`f(x) = 3x + 1`$ y $`g(x) = \frac{(3x + 1)(x + 2)}{x + 2}`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Simplificar solo vale donde el denominador no es cero. Hay que ver si ese valor problemático está en el dominio.

**a) No son iguales.** El denominador $`5x`$ se anula en $`x = 0`$. Ahí $`f(0) = 1`$, pero $`g(0)`$ no existe.

**b) No son iguales.** El denominador $`3x + 1`$ se anula en $`x = -\frac{1}{3}`$. Ahí $`f`$ vale $`1`$ y $`g`$ no existe.

**c) Son iguales.** La expresión es la misma que en **b)**, pero el dominio cambió. Si $`x \geq 0`$, entonces $`3x + 1 \geq 1`$ y nunca se anula. Se puede simplificar en todo el dominio y queda $`g(x) = 1`$.

**d) Son iguales.** Si $`x \geq 0`$, entonces $`x + 2 \geq 2`$ y nunca se anula. Al simplificar queda $`g(x) = 3x + 1`$.

En **a)** y **b)**, además, $`g`$ está mal definida: el dominio no puede ser todo $`ℝ`$. Habría que sacar $`0`$ y $`-\frac{1}{3}`$, respectivamente.

> **Error típico.** Simplificar primero y mirar el dominio después. El dominio se decide con la expresión **original**.

</details>

### Ejercicio 4.4

Sea la función homográfica $`f : A \to ℝ, \; f(x) = \dfrac{ax + b}{cx + d}`$, con $`a, c \neq 0`$. Hallar:

- **a)** su dominio
- **b)** su asíntota vertical
- **c)** su asíntota horizontal

<details>
<summary><b>Ver solución</b></summary>

**a)** El denominador no puede ser cero. Como $`c \neq 0`$, podemos despejar:

<div align="center">

$`\displaystyle \begin{gathered} cx + d = 0 \\[6pt] \iff x = -\frac{d}{c} \\[6pt] A = ℝ - \left\{-\frac{d}{c}\right\} \end{gathered}`$

</div>

Para los otros incisos conviene separar la fracción:

<div align="center">

$`\displaystyle \frac{ax + b}{cx + d} = \frac{a}{c} + \frac{bc - ad}{c\,(cx + d)}`$

</div>

*Verificación:* sumando el lado derecho, el numerador es $`a(cx + d) + bc - ad = c(ax + b)`$, y al simplificar $`c`$ se obtiene la función original.

**b) La asíntota vertical es** $`x = -\frac{d}{c}`$, siempre que $`ad \neq bc`$. Cerca de ese valor $`cx + d`$ se acerca a cero, el numerador $`bc - ad`$ es un número distinto de cero y la fracción crece sin límite en valor absoluto.

**c) La asíntota horizontal es** $`y = \frac{a}{c}`$. Cuando $`x`$ se hace muy grande, en positivo o en negativo, el segundo término se acerca a cero y queda $`\frac{a}{c}`$.

**Caso especial.** Si $`ad = bc`$, la función es constante: vale $`\frac{a}{c}`$ en todo su dominio. Tiene un hueco en $`x = -\frac{d}{c}`$, no una asíntota vertical. Por ejemplo:

<div align="center">

$`\displaystyle \frac{2x + 2}{x + 1} = 2 \quad \text{si } x \neq -1`$

</div>

> **Error típico.** Escribir la asíntota como un número. Es una recta: $`x = -\frac{d}{c}`$ o $`y = \frac{a}{c}`$.

</details>

### Ejercicio 4.5

Sean estas funciones de $`ℝ`$ en $`ℝ`$: $`f_1(x) = x^2 - 1`$, $`f_2(x) = 2x + 2`$ y $`f_3(x) = (x - 4)(x + 2)(x - 1)`$.

- **a)** Escribir $`f_1/f_2`$, $`f_2/f_1`$, $`f_1/f_3`$ y $`f_3/f_2`$ con sus dominios.
- **b)** ¿Cuántas asíntotas verticales tiene cada una?
- **c)** Evaluar $`f_3/f_2`$ y $`f_1/f_2`$ en valores cada vez más cercanos a $`-1`$.
- **d)** Evaluar $`f_1/f_3`$ en valores cada vez más cercanos a $`4`$, a $`2`$ y a $`1`$. ¿Qué diferencias hay y por qué?

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Factorizar todo. El dominio se mira **antes** de simplificar y las asíntotas, **después**.

<div align="center">

$`\displaystyle f_1(x) = (x - 1)(x + 1) \qquad f_2(x) = 2(x + 1)`$

</div>

**a)** Sacamos del dominio las raíces del denominador:

<div align="center">

$`\displaystyle \begin{gathered} \frac{f_1}{f_2} : ℝ - \{-1\} \to ℝ \\[6pt] \frac{(x - 1)(x + 1)}{2(x + 1)} = \frac{x - 1}{2} \end{gathered}`$

</div>

<div align="center">

$`\displaystyle \begin{gathered} \frac{f_2}{f_1} : ℝ - \{-1, 1\} \to ℝ \\[6pt] \frac{2(x + 1)}{(x - 1)(x + 1)} = \frac{2}{x - 1} \end{gathered}`$

</div>

<div align="center">

$`\displaystyle \begin{gathered} \frac{f_1}{f_3} : ℝ - \{-2, 1, 4\} \to ℝ \\[6pt] \frac{(x - 1)(x + 1)}{(x - 4)(x + 2)(x - 1)} = \frac{x + 1}{(x - 4)(x + 2)} \end{gathered}`$

</div>

<div align="center">

$`\displaystyle \begin{gathered} \frac{f_3}{f_2} : ℝ - \{-1\} \to ℝ \\[6pt] \frac{(x - 4)(x + 2)(x - 1)}{2(x + 1)} \end{gathered}`$

</div>

La última no se puede simplificar.

**b)** Contamos los valores que siguen anulando el denominador después de simplificar:

| Función | Asíntotas verticales | Huecos |
|---|---|---|
| $`f_1/f_2`$ | ninguna | en $`x = -1`$ |
| $`f_2/f_1`$ | una: $`x = 1`$ | en $`x = -1`$ |
| $`f_1/f_3`$ | dos: $`x = -2`$ y $`x = 4`$ | en $`x = 1`$ |
| $`f_3/f_2`$ | una: $`x = -1`$ | ninguno |

![Gráficos de los cuatro cocientes, con sus asíntotas y huecos](img/4-5-cocientes.png)

**c)** Nos acercamos a $`-1`$ por los dos lados:

| $`x`$ | −1,1 | −1,01 | −1,001 | −0,999 | −0,99 | −0,9 |
|---|---|---|---|---|---|---|
| $`f_3/f_2`$ | −48,2 | −498,5 | −4998,5 | 5001,5 | 501,5 | 51,2 |
| $`f_1/f_2`$ | −1,05 | −1,005 | −1,0005 | −0,9995 | −0,995 | −0,95 |

- $`f_3/f_2`$ **se dispara**: hacia valores muy negativos por la izquierda y muy positivos por la derecha. Hay una asíntota.
- $`f_1/f_2`$ **se acerca a** $`-1`$, aunque no está definida en ese punto. Hay un hueco.

**d)** Para $`f_1/f_3`$:

| Cerca de 4 | 3,9 | 3,99 | 3,999 | 4,001 | 4,01 | 4,1 |
|---|---|---|---|---|---|---|
| $`f_1/f_3`$ | −8,31 | −83,31 | −833,31 | 833,36 | 83,36 | 8,36 |

| Cerca de 2 | 1,9 | 1,99 | 1,999 | 2,001 | 2,01 | 2,1 |
|---|---|---|---|---|---|---|
| $`f_1/f_3`$ | −0,3541 | −0,3728 | −0,3748 | −0,3752 | −0,3772 | −0,3979 |

| Cerca de 1 | 0,9 | 0,99 | 0,999 | 1,001 | 1,01 | 1,1 |
|---|---|---|---|---|---|---|
| $`f_1/f_3`$ | −0,2113 | −0,2211 | −0,2221 | −0,2223 | −0,2233 | −0,2336 |

Sí, hay tres comportamientos distintos:

- **En 4 se dispara.** El denominador se anula y el numerador no: es una asíntota vertical.
- **En 2 no pasa nada raro.** El $`2`$ está en el dominio y los valores se acercan a la imagen, $`-\frac{3}{8} = -0\text{,}375`$.
- **En 1 se acerca a un número, pero hay un hueco.** Se anulan el numerador y el denominador, y el factor $`x - 1`$ se cancela. Los valores se acercan a $`-\frac{2}{9} \approx -0\text{,}2222`$, aunque la función no está definida ahí.

La función también se dispara cerca de $`-2`$, igual que en $`4`$, porque es la otra asíntota.

> **Error típico.** Contar una asíntota por cada valor excluido del dominio. Los factores que se cancelan por completo dejan huecos, no asíntotas.

</details>

### Ejercicio 4.6

Una hoja tiene 1 mm de grosor y se puede doblar todas las veces que se quiera. ¿Cuántos dobleces hacen falta para superar los 300 m de la torre Eiffel?

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Cada doblez duplica el grosor: es una exponencial de base 2.

Con $`n`$ dobleces, el grosor en milímetros es:

<div align="center">

$`\displaystyle G : ℕ_0 \to ℕ, \quad G(n) = 2^n`$

</div>

Pasamos la altura a la misma unidad: $`300 \text{ m} = 300\,000 \text{ mm}`$. Buscamos el menor $`n`$ con $`2^n > 300\,000`$:

<div align="center">

$`\displaystyle n > \log_2(300\,000) \approx 18\text{,}19`$

</div>

Como $`n`$ es entero, hacen falta **19 dobleces**.

*Verificación:* $`2^{18} = 262\,144`$ mm, unos 262 m, no alcanza. $`2^{19} = 524\,288`$ mm, unos 524 m, la supera.

> **Error típico.** Mezclar unidades. Comparar $`2^n`$ con 300 daría 9 dobleces, que son apenas 51 cm.

</details>

### Ejercicio 4.7

Hay que elegir entre un millón de dólares y una moneda mágica de diez centavos que duplica su valor cada día. ¿Qué conviene si la moneda se conserva...

- **a)** 10 días?
- **b)** 20 días?
- **c)** 90 días?
- **d)** ¿Desde cuántos días conviene la moneda?

<details>
<summary><b>Ver solución</b></summary>

**Idea.** El valor de la moneda después de $`n`$ días, en dólares, es una exponencial:

<div align="center">

$`\displaystyle V : ℕ_0 \to ℝ, \quad V(n) = 0\text{,}1 \cdot 2^n`$

</div>

Tomamos $`V(0) = 0\text{,}1`$: el día que la recibimos todavía no se duplicó.

**a)** $`V(10) = 0\text{,}1 \cdot 1024 = 102\text{,}40`$ dólares. **Conviene el millón.**

**b)** $`V(20) = 0\text{,}1 \cdot 1\,048\,576 = 104\,857\text{,}60`$ dólares. **Conviene el millón.**

**c)** $`V(90) = 0\text{,}1 \cdot 2^{90} \approx 1\text{,}24 \cdot 10^{26}`$ dólares. **Conviene la moneda**, por muchísimo.

**d)** Buscamos el menor $`n`$ con $`V(n) > 1\,000\,000`$:

<div align="center">

$`\displaystyle \begin{gathered} 0\text{,}1 \cdot 2^n > 10^6 \\[6pt] \iff 2^n > 10^7 \\[6pt] \iff n > \log_2(10^7) \approx 23\text{,}25 \end{gathered}`$

</div>

**Conviene la moneda desde los 24 días.** Con 23 días o menos, conviene el millón.

*Verificación:* $`V(23) = 838\,860\text{,}80`$ no llega y $`V(24) = 1\,677\,721\text{,}60`$ se pasa.

> **Error típico.** Pensar que a los 20 días falta mucho porque recién se llegó a la décima parte. En una exponencial de base 2, multiplicar por diez lleva menos de cuatro pasos.

</details>

### Ejercicio 4.8

Hallar la inversa de cada función. Si hace falta, ajustar antes dominio y codominio.

- **a)** $`f : ℝ \to ℝ, \; f(x) = 6x + 5`$
- **b)** $`f : ℝ - \{-5\} \to ℝ, \; f(x) = \dfrac{2x - 1}{2x + 10}`$
- **c)** $`f : ℝ \to ℝ, \; f(x) = 2^x`$
- **d)** $`f : ℝ \to ℝ, \; f(x) = \left(\frac{1}{2}\right)^x`$
- **e)** $`f : ℝ \to ℝ, \; f(x) = 0^x`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Plantear $`y = f(x)`$ y despejar $`x`$. Los valores de $`y`$ que impiden despejar quedan afuera del codominio.

**a)** Es biyectiva, porque el despeje da un único $`x`$ para cada $`y`$ real:

<div align="center">

$`\displaystyle \begin{gathered} y = 6x + 5 \\[6pt] \implies x = \frac{y - 5}{6} \\[6pt] f^{-1} : ℝ \to ℝ, \quad f^{-1}(x) = \frac{x - 5}{6} \end{gathered}`$

</div>

**b)** Despejamos:

<div align="center">

$`\displaystyle \begin{gathered} y = \frac{2x - 1}{2x + 10} \\[6pt] \implies 2xy + 10y = 2x - 1 \\[6pt] \implies 2x(1 - y) = 10y + 1 \\[6pt] \implies x = \frac{10y + 1}{2(1 - y)} \end{gathered}`$

</div>

El último paso necesita $`y \neq 1`$. Si $`y = 1`$, quedaría $`0 = 11`$: el $`1`$ no se alcanza nunca (es la asíntota horizontal del ejercicio 4.4). Lo sacamos del codominio:

<div align="center">

$`\displaystyle \begin{gathered} f : ℝ - \{-5\} \to ℝ - \{1\} \\[6pt] f^{-1} : ℝ - \{1\} \to ℝ - \{-5\} \\[6pt] f^{-1}(x) = \frac{10x + 1}{2(1 - x)} \end{gathered}`$

</div>

*Verificación con un valor:* $`f(0) = -\frac{1}{10}`$ y $`f^{-1}\left(-\frac{1}{10}\right) = \frac{-1 + 1}{2 \cdot 1\text{,}1} = 0`$.

**c)** Es inyectiva, porque siempre crece. No es sobreyectiva en $`ℝ`$, porque $`2^x > 0`$. Ajustamos el codominio:

<div align="center">

$`\displaystyle \begin{gathered} f : ℝ \to ℝ_{>0} \\[6pt] f^{-1} : ℝ_{>0} \to ℝ, \quad f^{-1}(x) = \log_2(x) \end{gathered}`$

</div>

*Verificación:* $`2^{\log_2(x)} = x`$ y $`\log_2(2^x) = x`$.

**d)** Es inyectiva, porque siempre decrece, y también es siempre positiva. Con el mismo ajuste:

<div align="center">

$`\displaystyle \begin{gathered} f : ℝ \to ℝ_{>0} \\[6pt] f^{-1} : ℝ_{>0} \to ℝ \\[6pt] f^{-1}(x) = \log_{1/2}(x) = -\log_2(x) \end{gathered}`$

</div>

La última igualdad sale de que $`\left(\frac{1}{2}\right)^x = 2^{-x}`$.

![Las exponenciales de base 2 y un medio, con sus inversas](img/4-8-exponenciales-inversas.png)

**e)** Primero hay un problema de dominio:

- si $`x > 0`$, entonces $`0^x = 0`$
- si $`x < 0`$, habría que dividir por cero. Por ejemplo, $`0^{-1} = \frac{1}{0}`$ no existe
- $`0^0`$ se considera indeterminado en este contexto

Así que solo tiene sentido para $`x > 0`$, y ahí es constante. Para que sea biyectiva hay que dejar una sola entrada y una sola salida, por ejemplo:

<div align="center">

$`\displaystyle \begin{gathered} f : \{1\} \to \{0\} \\[6pt] f^{-1} : \{0\} \to \{1\}, \quad f^{-1}(0) = 1 \end{gathered}`$

</div>

En lugar del $`1`$ sirve cualquier otro número positivo.

> **Error típico.** En **e)**, responder «logaritmo en base 0». No existe: la base de un logaritmo tiene que ser positiva y distinta de 1.

</details>

---

## Problemas avanzados

### Ejercicio 4.9 (opcional)

Sean $`P`$ y $`Q`$ polinomios de grado mayor que 1 y la función racional $`\frac{P}{Q} : A \to ℝ`$.

- **a)** Dar su dominio.
- **b)** ¿Tiene siempre asíntotas verticales?
- **c)** Dar un ejemplo con una asíntota vertical.
- **d)** Dar un ejemplo con dos.
- **e)** Dar un ejemplo con ocho.
- **f)** Dar un ejemplo sin asíntotas verticales.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Elegir como numerador $`P(x) = x^2 + 1`$, que nunca se anula. Así no se cancela nada y cada raíz real de $`Q`$ da una asíntota vertical.

**a)** Todos los reales, menos las raíces del denominador:

<div align="center">

$`\displaystyle A = \{x \in ℝ : Q(x) \neq 0\}`$

</div>

**b) No.** Puede no tener ninguna por dos motivos: que $`Q`$ no tenga raíces reales, o que todos los factores que lo anulan se cancelen con el numerador. En **f)** hay un ejemplo de cada uno.

**c)** Una asíntota, en $`x = 0`$:

<div align="center">

$`\displaystyle \frac{x^2 + 1}{x^2}`$

</div>

**d)** Dos asíntotas, en $`x = 1`$ y $`x = -1`$:

<div align="center">

$`\displaystyle \frac{x^2 + 1}{x^2 - 1}`$

</div>

**e)** Ocho asíntotas, en $`\pm 1, \pm 2, \pm 3`$ y $`\pm 4`$:

<div align="center">

$`\displaystyle \frac{x^2 + 1}{(x^2 - 1)(x^2 - 4)(x^2 - 9)(x^2 - 16)}`$

</div>

**f)** Sin raíces en el denominador, o con un factor que se cancela:

<div align="center">

$`\displaystyle \begin{gathered} \frac{x^2}{x^2 + 1} \\[6pt] \frac{x^3 - x^2}{x^2} = x - 1 \quad \text{si } x \neq 0 \end{gathered}`$

</div>

La primera tiene dominio $`ℝ`$. La segunda tiene un hueco en $`x = 0`$.

> **Error típico.** Usar polinomios de grado 1. El enunciado pide grado mayor que 1 en los dos, así que $`\frac{1}{x}`$ no sirve como ejemplo.

</details>

### Ejercicio 4.10 (opcional)

Completar la tabla de $`\cos(x)`$, $`\sin(x)`$ y $`\tan(x)`$ para los múltiplos de $`\frac{\pi}{4}`$, desde $`\frac{\pi}{4}`$ hasta $`2\pi`$.

<details>
<summary><b>Ver solución</b></summary>

**Idea.** En la circunferencia de radio 1, el punto que corresponde al ángulo $`x`$ tiene coordenadas $`(\cos(x), \sin(x))`$. La tangente es el cociente $`\frac{\sin(x)}{\cos(x)}`$.

El valor de partida es $`\frac{\pi}{4}`$, que son 45°. Ahí las dos coordenadas son iguales y cumplen $`\cos^2(x) + \sin^2(x) = 1`$, entonces $`2\cos^2(x) = 1`$ y $`\cos(x) = \frac{\sqrt{2}}{2}`$. En los demás cuadrantes solo cambian los signos.

| $`x`$ | $`\cos(x)`$ | $`\sin(x)`$ | $`\tan(x)`$ |
|:-:|:-:|:-:|:-:|
| $`\pi/4`$ | $`\sqrt{2}/2`$ | $`\sqrt{2}/2`$ | $`1`$ |
| $`\pi/2`$ | $`0`$ | $`1`$ | no existe |
| $`3\pi/4`$ | $`-\sqrt{2}/2`$ | $`\sqrt{2}/2`$ | $`-1`$ |
| $`\pi`$ | $`-1`$ | $`0`$ | $`0`$ |
| $`5\pi/4`$ | $`-\sqrt{2}/2`$ | $`-\sqrt{2}/2`$ | $`1`$ |
| $`3\pi/2`$ | $`0`$ | $`-1`$ | no existe |
| $`7\pi/4`$ | $`\sqrt{2}/2`$ | $`-\sqrt{2}/2`$ | $`-1`$ |
| $`2\pi`$ | $`1`$ | $`0`$ | $`0`$ |

La tangente no existe en $`\frac{\pi}{2}`$ ni en $`\frac{3\pi}{2}`$, porque el coseno vale cero y habría que dividir por cero.

> **Error típico.** Tener la calculadora en grados. Acá los ángulos están en radianes: $`\sin\left(\frac{\pi}{2}\right) = 1`$.

</details>

### Ejercicio 4.11 (opcional)

Ajustar dominio y codominio para que estas funciones sean inversibles, y dar la inversa.

- **a)** $`f(x) = \sin(x)`$
- **b)** $`f(x) = \cos(x)`$
- **c)** $`f(x) = \tan(x)`$

<details>
<summary><b>Ver solución</b></summary>

**Idea.** Las tres se repiten, así que no son inyectivas en $`ℝ`$. Hay que quedarse con un tramo donde la función solo suba o solo baje, y que recorra todos sus valores. El codominio se ajusta a la imagen.

**a) Seno.** En $`\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]`$ crece desde $`-1`$ hasta $`1`$:

<div align="center">

$`\displaystyle \begin{gathered} f : \left[-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right] \to [-1, 1] \\[6pt] f^{-1} : [-1, 1] \to \left[-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right] \\[6pt] f^{-1}(x) = \arcsin(x) \end{gathered}`$

</div>

**b) Coseno.** En $`[0, \pi]`$ decrece desde $`1`$ hasta $`-1`$:

<div align="center">

$`\displaystyle \begin{gathered} f : [0, \pi] \to [-1, 1] \\[6pt] f^{-1} : [-1, 1] \to [0, \pi] \\[6pt] f^{-1}(x) = \arccos(x) \end{gathered}`$

</div>

**c) Tangente.** No está definida donde el coseno se anula, así que su dominio no puede ser todo $`ℝ`$. En el intervalo abierto $`\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)`$ crece y toma todos los valores reales:

<div align="center">

$`\displaystyle \begin{gathered} f : \left(-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right) \to ℝ \\[6pt] f^{-1} : ℝ \to \left(-\tfrac{\pi}{2}, \tfrac{\pi}{2}\right) \\[6pt] f^{-1}(x) = \arctan(x) \end{gathered}`$

</div>

![Tramos elegidos del seno, el coseno y la tangente](img/4-11-trigonometricas.png)

Son los tramos que se usan por convención, pero no los únicos. Por ejemplo, el seno también es biyectivo de $`\left[\frac{\pi}{2}, \frac{3\pi}{2}\right]`$ en $`[-1, 1]`$, aunque su inversa ya no sería $`\arcsin(x)`$.

> **Error típico.** Usar el mismo tramo para el seno y el coseno. En $`\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]`$ el coseno sube y después baja, así que no es inyectivo.

</details>

### Ejercicio 4.12

Un paciente recibe 500 mg de un medicamento y su cuerpo elimina el 20 % de lo que queda cada hora.

- **a)** Plantear la función $`M(t)`$ que da la cantidad en el cuerpo a las $`t`$ horas.
- **b)** Hacer un gráfico aproximado.
- **c)** ¿Cuánto queda a las 3 horas?
- **d)** ¿La función es biyectiva?

<details>
<summary><b>Ver solución</b></summary>

**a)** Si se elimina el 20 %, queda el 80 %. Cada hora la cantidad se multiplica por $`0\text{,}8`$:

<div align="center">

$`\displaystyle \begin{gathered} M : [0, +\infty) \to (0, 500] \\[6pt] M(t) = 500 \cdot 0\text{,}8^t \end{gathered}`$

</div>

El dominio empieza en $`0`$ porque el tiempo se cuenta desde que se administra. El codominio es la imagen: arranca en 500 y baja sin llegar nunca a cero.

**b)** Es una curva que siempre baja, cada vez más despacio.

![Cantidad de medicamento en función del tiempo](img/4-12-medicamento.png)

**c)** A las 3 horas quedan **256 mg**:

<div align="center">

$`\displaystyle M(3) = 500 \cdot 0\text{,}8^3 = 500 \cdot 0\text{,}512 = 256`$

</div>

**d) Sí, con el codominio elegido.**

- *Inyectiva:* si $`500 \cdot 0\text{,}8^a = 500 \cdot 0\text{,}8^b`$, entonces $`0\text{,}8^a = 0\text{,}8^b`$ y $`a = b`$, porque la exponencial es inyectiva.
- *Sobreyectiva:* dado $`y \in (0, 500]`$, tomamos $`t = \log_{0\text{,}8}\left(\frac{y}{500}\right)`$. Como $`0 < \frac{y}{500} \leq 1`$ y la base es menor que 1, resulta $`t \geq 0`$, que está en el dominio. Además, $`M(t) = y`$.

Si el codominio fuera $`ℝ`$, no sería sobreyectiva: nunca hay, por ejemplo, 600 mg ni una cantidad negativa.

> **Error típico.** Restar 100 mg por hora. El 20 % se calcula sobre lo que **queda**, no sobre la dosis inicial. Con esa cuenta equivocada quedarían 200 mg a las 3 horas y nada a las 5.

</details>

### Ejercicio 4.13

Una tela de 2 m de largo y 1 m de ancho se estira. Por minuto, el largo crece un 5 % y el ancho, un 10 %.

- **a)** Expresar el largo y el ancho en función del tiempo $`t`$, en minutos.
- **b)** Construir la función $`A(t)`$ del área.
- **c)** Graficar $`A(t)`$.
- **d)** ¿Qué pasa en $`A(20)`$? Interpretar el resultado.

<details>
<summary><b>Ver solución</b></summary>

**a)** Crecer un 5 % es multiplicar por $`1\text{,}05`$, y crecer un 10 %, por $`1\text{,}1`$:

<div align="center">

$`\displaystyle \begin{gathered} l : [0, +\infty) \to [2, +\infty) \\[6pt] l(t) = 2 \cdot 1\text{,}05^t \end{gathered}`$

</div>

<div align="center">

$`\displaystyle \begin{gathered} w : [0, +\infty) \to [1, +\infty) \\[6pt] w(t) = 1\text{,}1^t \end{gathered}`$

</div>

**b)** El área es largo por ancho. Como los exponentes son iguales, se multiplican las bases:

<div align="center">

$`\displaystyle \begin{aligned} A(t) &= 2 \cdot 1\text{,}05^t \cdot 1\text{,}1^t \\[6pt] &= 2 \cdot (1\text{,}05 \cdot 1\text{,}1)^t \\[6pt] &= 2 \cdot 1\text{,}155^t \end{aligned}`$

</div>

El dominio es $`[0, +\infty)`$ y el codominio, $`[2, +\infty)`$, en m². El área crece un 15,5 % por minuto.

**c)** Es una curva que siempre sube, cada vez más rápido.

![Área de la tela en función del tiempo](img/4-13-tela.png)

**d)** A los 20 minutos:

<div align="center">

$`\displaystyle A(20) = 2 \cdot 1\text{,}155^{20} \approx 35\text{,}7 \text{ m}^2`$

</div>

El área se multiplicó por casi 18. Además, la tela cambió de forma: mide unos 5,31 m de largo por 6,73 m de ancho, así que **el ancho ya superó al largo**.

Es lo que predice el modelo. Una tela real se rompería mucho antes, así que en la práctica habría que limitar el dominio.

> **Error típico.** Sumar los porcentajes y decir que el área crece un 15 %. Se multiplican los factores: $`1\text{,}05 \cdot 1\text{,}1 = 1\text{,}155`$, que es un 15,5 %.

</details>

### Ejercicio 4.14

En un cultivo, la actividad de una enzima empieza en 200 unidades y crece un 12 % por minuto. La concentración de un inhibidor empieza en 50 mg/L y baja un 5 % por minuto. La actividad efectiva es $`R(t) = \dfrac{E(t)}{I(t)}`$.

- **a)** Escribir $`E(t)`$ e $`I(t)`$.
- **b)** Construir $`R(t)`$ y simplificarla.
- **c)** Calcular $`R(0)`$ y $`R(15)`$, e interpretar $`R(15)`$.
- **d)** Comentar qué pasaría si el inhibidor llegara a valores muy bajos.

<details>
<summary><b>Ver solución</b></summary>

**a)** Los factores por minuto son $`1\text{,}12`$ y $`0\text{,}95`$:

<div align="center">

$`\displaystyle \begin{gathered} E : [0, +\infty) \to [200, +\infty) \\[6pt] E(t) = 200 \cdot 1\text{,}12^t \end{gathered}`$

</div>

<div align="center">

$`\displaystyle \begin{gathered} I : [0, +\infty) \to (0, 50] \\[6pt] I(t) = 50 \cdot 0\text{,}95^t \end{gathered}`$

</div>

**b)** Dividimos los coeficientes y las bases:

<div align="center">

$`\displaystyle \begin{aligned} R(t) &= \frac{200 \cdot 1\text{,}12^t}{50 \cdot 0\text{,}95^t} \\[6pt] &= 4 \cdot \left(\frac{1\text{,}12}{0\text{,}95}\right)^t \approx 4 \cdot 1\text{,}179^t \end{aligned}`$

</div>

El dominio es $`[0, +\infty)`$, porque $`I(t)`$ nunca se anula. El codominio es $`[4, +\infty)`$, porque la base es mayor que 1 y la función crece.

**c)** Conviene usar la fracción exacta y redondear al final:

<div align="center">

$`\displaystyle \begin{gathered} R(0) = 4 \\[6pt] R(15) = 4 \cdot \left(\frac{1\text{,}12}{0\text{,}95}\right)^{15} \approx 47\text{,}26 \end{gathered}`$

</div>

*Interpretación:* a los 15 minutos hay unas 47 unidades de actividad por cada mg/L de inhibidor, casi 12 veces más que al principio. Pasa por dos motivos a la vez: la enzima subió a unas 1095 unidades y el inhibidor bajó a unos 23,2 mg/L.

**d)** Si $`I(t)`$ se acerca a cero, se divide por un número cada vez más chico y $`R(t)`$ **crece sin límite**. En el modelo, $`I(t)`$ nunca llega a cero; si llegara, $`R`$ no estaría definida.

En la realidad, la actividad de una enzima tiene un máximo. Con muy poco inhibidor, este cociente deja de ser una buena descripción del experimento.

> **Error típico.** Restar los porcentajes y usar $`1\text{,}07`$ o $`1\text{,}17`$ como base. Al dividir exponenciales se **dividen** las bases: $`\frac{1\text{,}12}{0\text{,}95} \approx 1\text{,}179`$.

</details>

### Ejercicio 4.15

Se puede recibir 1024 dólares ahora o un «dólar mágico» que se duplica cada cierto tiempo.

- **a)** Si se duplica cada 3 años, plantear $`V(t)`$ y hallar el tiempo mínimo para que $`V(t) > 1024`$.
- **b)** ¿Y si se duplica cada 2 años?
- **c)** ¿Cada cuánto tiene que duplicarse para que convenga elegirlo al cabo de 10 años?

<details>
<summary><b>Ver solución</b></summary>

**Idea.** En $`t`$ años entran $`\frac{t}{T}`$ duplicaciones, donde $`T`$ es el período. Y $`1024 = 2^{10}`$: hacen falta más de 10 duplicaciones.

**a)** Con $`T = 3`$:

<div align="center">

$`\displaystyle \begin{gathered} V : [0, +\infty) \to [1, +\infty) \\[6pt] V(t) = 2^{t/3} \end{gathered}`$

</div>

<div align="center">

$`\displaystyle 2^{t/3} > 2^{10} \iff \frac{t}{3} > 10 \iff t > 30`$

</div>

**Conviene después de los 30 años.** A los 30 años exactos las opciones empatan: $`V(30) = 2^{10} = 1024`$.

**b)** Con $`T = 2`$ la función es $`V(t) = 2^{t/2}`$:

<div align="center">

$`\displaystyle 2^{t/2} > 2^{10} \iff \frac{t}{2} > 10 \iff t > 20`$

</div>

**Conviene después de los 20 años.**

**c)** Ahora el tiempo es 10 y la incógnita es el período:

<div align="center">

$`\displaystyle 2^{10/T} > 2^{10} \iff \frac{10}{T} > 10 \iff T < 1`$

</div>

**Tiene que duplicarse en menos de un año.** Si se duplica exactamente cada año, a los 10 años empatan.

**Una aclaración.** La desigualdad es estricta, así que en **a)** y **b)** no hay un primer instante exacto: conviene para cualquier $`t`$ mayor que 30 o que 20. Si solo contamos años enteros, el mínimo es 31 en **a)** y 21 en **b)**.

> **Error típico.** Escribir $`V(t) = 2^{3t}`$. Esa función se duplica tres veces **por año**, no una vez cada tres años. Se controla con $`t = 3`$: tiene que dar $`2`$.

</details>

### Ejercicio 4.16

En un tablero de ajedrez se pone 1 grano de arroz en la primera casilla, 2 en la segunda, 4 en la tercera, y así, siempre el doble.

- **a)** Plantear la función que da los granos de la casilla $`n`$.
- **b)** ¿Cuántos granos hay en total hasta la casilla 4? ¿Y hasta la 9? ¿Y hasta la $`n`$?
- **c)** ¿Cuál es la primera casilla que, sola, supera el millón de granos?
- **d)** Si un kilo tiene 40 000 granos, ¿cuántos kilos hay que entregar por todo el tablero?

<details>
<summary><b>Ver solución</b></summary>

**a)** La primera casilla tiene $`1 = 2^0`$ granos, así que el exponente va una unidad atrás del número de casilla:

<div align="center">

$`\displaystyle \begin{gathered} \text{Arroz} : \{1, 2, \dots, 64\} \to ℕ \\[6pt] \text{Arroz}(n) = 2^{n-1} \end{gathered}`$

</div>

El dominio termina en 64 porque el tablero tiene $`8 \cdot 8 = 64`$ casillas. La función es inyectiva, pero no es sobreyectiva en $`ℕ`$: por ejemplo, ninguna casilla tiene 3 granos.

**b)** Hasta la cuarta: $`1 + 2 + 4 + 8 = 15`$. Hasta la novena, el total es $`511`$.

En los dos casos falta uno para la potencia siguiente: $`15 = 2^4 - 1`$ y $`511 = 2^9 - 1`$. Para probarlo en general, llamamos $`S`$ a la suma y la multiplicamos por 2:

<div align="center">

$`\displaystyle \begin{gathered} S = 1 + 2 + 4 + \dots + 2^{n-1} \\[6pt] 2S = 2 + 4 + \dots + 2^{n-1} + 2^n \end{gathered}`$

</div>

Al restar se cancela todo, menos los extremos:

<div align="center">

$`\displaystyle S = 2S - S = 2^n - 1`$

</div>

**Hasta la casilla $`n`$ hay $`2^n - 1`$ granos.**

**c)** Buscamos el menor $`n`$ con $`2^{n-1} > 1\,000\,000`$. Como $`2^{19} = 524\,288`$ y $`2^{20} = 1\,048\,576`$, tiene que ser $`n - 1 = 20`$.

**Es la casilla 21.**

**d)** El tablero completo tiene $`2^{64} - 1`$ granos:

<div align="center">

$`\displaystyle \frac{2^{64} - 1}{40\,000} \approx \frac{1\text{,}845 \cdot 10^{19}}{4 \cdot 10^4} \approx 4\text{,}61 \cdot 10^{14} \text{ kg}`$

</div>

Son unos 461 billones de kilos, es decir, **461 mil millones de toneladas**.

> **Error típico.** En **c)**, responder 20. El exponente es 20, pero la casilla es la 21, porque la primera corresponde al exponente 0.

</details>

### Ejercicio 4.17

Una IA procesa texto. Cada palabra genera dos unidades de *TokenData*. Computar una sola unidad lleva una millonésima de segundo, y cada unidad que se agrega duplica el tiempo total.

- **a)** Dar la función que devuelve la cantidad de TokenData de una consulta de $`n`$ palabras.
- **b)** ¿Es inyectiva? ¿Es sobreyectiva?
- **c)** Si cada unidad ocupa 1 kb, ¿cuántas palabras ocupan 1 mb, o sea 1024 kb?
- **d)** ¿Cuánto tarda en computar 3000 palabras?
- **e)** ¿Conviene una consulta de 2000 palabras o dos de 1000? ¿Desde cuántas palabras conviene partir la consulta en dos?

<details>
<summary><b>Ver solución</b></summary>

**a)** Dos unidades por palabra:

<div align="center">

$`\displaystyle D : ℕ \to ℕ, \quad D(n) = 2n`$

</div>

El dominio es $`ℕ`$ porque se cuentan palabras enteras.

**b) Es inyectiva:** si $`2a = 2b`$, entonces $`a = b`$. **No es sobreyectiva:** solo da números pares. Por ejemplo, nunca da $`1`$.

**c)** Buscamos $`2n = 1024`$, entonces $`n = 512`$. **Son 512 palabras.**

**d)** Primero armamos la función del tiempo. Una unidad tarda $`10^{-6}`$ segundos, dos tardan $`2 \cdot 10^{-6}`$, tres tardan $`4 \cdot 10^{-6}`$. Con $`u`$ unidades:

<div align="center">

$`\displaystyle T(u) = 10^{-6} \cdot 2^{u-1}`$

</div>

Con 3000 palabras hay $`u = 6000`$ unidades:

<div align="center">

$`\displaystyle \begin{gathered} T(6000) = 10^{-6} \cdot 2^{5999} \\[6pt] \approx 7\text{,}6 \cdot 10^{1799} \text{ segundos} \end{gathered}`$

</div>

**En la práctica, nunca termina.** El universo tiene unos $`4 \cdot 10^{17}`$ segundos de edad.

Casi ninguna calculadora puede con $`2^{5999}`$. Se resuelve con logaritmos:

<div align="center">

$`\displaystyle \log_{10}\left(2^{5999}\right) = 5999 \cdot \log_{10}(2) \approx 1805\text{,}88`$

</div>

Al restar los 6 del factor $`10^{-6}`$ queda $`10^{1799\text{,}88} \approx 7\text{,}6 \cdot 10^{1799}`$.

**e)** Comparamos los tiempos, en millonésimas de segundo:

- una consulta de 2000 palabras son 4000 unidades: $`2^{3999}`$
- dos consultas de 1000 palabras son 2000 unidades cada una: $`2 \cdot 2^{1999} = 2^{2000}`$

**Convienen las dos de 1000.** La consulta única tarda $`2^{1999}`$ veces más.

*¿Desde cuántas palabras conviene partir?* Una consulta de $`n`$ palabras tarda $`2^{2n-1}`$. Si la partimos, cada parte tiene, como mucho, $`n - 1`$ palabras y tarda, como mucho, $`2^{2(n-1)-1} = 2^{2n-3}`$. Entre las dos:

<div align="center">

$`\displaystyle 2 \cdot 2^{2n-3} = 2^{2n-2} < 2^{2n-1}`$

</div>

Partir siempre es más rápido. Como hacen falta al menos dos palabras para poder partir, **conviene desde 2 palabras**.

*Verificación con $`n = 2`$:* entera son 4 unidades y tarda $`2^3 = 8`$. Partida son dos consultas de 2 unidades y tarda $`2 + 2 = 4`$.

> **Error típico.** Usar $`2^u`$ en lugar de $`2^{u-1}`$. Con una sola unidad el tiempo tiene que dar una millonésima, y $`2^{1-1} = 1`$ lo cumple.

</details>

---

[← Volver al índice](../README.md)
