"""Verifica con SymPy los resultados de la unidad 7. Uso: python verificar_u7.py"""
import sympy as sp

x, h = sp.symbols("x h", real=True)
p = sp.Symbol("x", positive=True)
R, lim, sq, e, ln, sin, cos = sp.Rational, sp.limit, sp.sqrt, sp.exp, sp.log, sp.sin, sp.cos
fallas = 0


def ok(nombre, condicion):
    global fallas
    fallas += not bool(condicion)
    print(("ok    " if condicion else "FALLA ") + nombre)


def lados(izq, der, a):
    """Derivadas laterales en a, por definición. El valor en a es el de la rama derecha."""
    v = der.subs(x, a)
    return lim((izq.subs(x, a+h) - v)/h, h, 0, "-"), lim((der.subs(x, a+h) - v)/h, h, 0, "+")


# 7.1 y 7.2
ok("7.1", lados(-x, x, 0) == (-1, 1) and lados(0*x, x, 0) == (0, 1) and lados(x**2, x, 0) == (0, 1))
ok("7.2 a y b", lados(0*x, 2*x, 0) == (0, 2) and sp.diff(2*x, x) == 2)
ok("7.2 c y d", sp.diff(x**2, x).subs(x, 1) == 2 and sp.diff(-x**2, x).subs(x, -2) == 4 and lados(-x**2, x**2, 0) == (0, 0))
# 7.3
f = x**2 + x
t = lambda a: sp.expand(f.subs(x, a) + sp.diff(f, x).subs(x, a)*(x - a))
ok("7.3 a", t(2) == 5*x - 4 and sp.expand(6 - (x-2)/5) == -x/5 + R(32, 5))
ok("7.3 c", t(2).subs(x, R(23, 10)) == R(75, 10))
ok("7.3 d", t(R(22, 10)) == R(54, 10)*x - R(484, 100))
ok("7.3 e y f", t(R(22, 10)).subs(x, R(23, 10)) == R(758, 100) and f.subs(x, R(23, 10)) == R(759, 100))
# 7.4
for n, u, v in (("a", 3*p**5-4*p**3+2*p-8, 15*p**4-12*p**2+2), ("b", 2*sq(p)-3/p**2, 1/sq(p)+6/p**3),
                ("c", (p**2+3)*(5*p-1), 15*p**2-2*p+15), ("d", (3*p-2)/(2*p+1), 7/(2*p+1)**2),
                ("e", (p**2+3*p-1)/(p-1), (p**2-2*p-2)/(p-1)**2), ("f", e(p)+ln(p)-sin(p), e(p)+1/p-cos(p)),
                ("g", p**3*ln(p), p**2*(3*ln(p)+1)), ("h", sin(p)*cos(p), cos(2*p)),
                ("i", (4*p**2-7*p)**5, 5*(4*p**2-7*p)**4*(8*p-7)), ("j", e(3*p**2+p), (6*p+1)*e(3*p**2+p)),
                ("k", ln(p**4+1), 4*p**3/(p**4+1)), ("l", p**7+6*p**3-cos(p)**3, 7*p**6+18*p**2+3*cos(p)**2*sin(p)),
                ("m", e(2*p)/p**2, 2*e(2*p)*(p-1)/p**3), ("n", e(p)**(p**2), 3*p**2*e(p**3))):
    ok("7.4 " + n, sp.simplify(sp.diff(u, p) - v) == 0)
ok("7.4 ñ", lados(x**2, x**3, 0) == (0, 0))
# 7.5
ok("7.5 a", lados(7*x - 4, 3*x**2 + x - 1, 1) == (7, 7))
ok("7.5 b", lados(x/(x-3), -3*x + 4, 2) == (-3, -3))
# 7.6
ok("7.6 a", (-2*x + 3).subs(x, 1) == 1)
ok("7.6 e", sp.Abs(x**2) == x**2)
print("Todo verificado." if not fallas else f"{fallas} fallas")
