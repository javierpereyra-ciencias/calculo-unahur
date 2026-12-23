"""Verifica con SymPy los resultados de la unidad 2. Uso: python verificar_u2.py"""
import sympy as sp
from sympy.calculus.util import continuous_domain, function_range

x = sp.symbols("x", real=True)
R, oo, RR = sp.Rational, sp.oo, sp.S.Reals
fallas = 0


def ok(nombre, condicion):
    global fallas
    fallas += not bool(condicion)
    print(("ok    " if condicion else "FALLA ") + nombre)


# 2.1: cada correspondencia, por los elementos de A que asigna
for n, origen, esperado in (("a", [1, 2, 3, 4, 5], True), ("b", [2, 5, 1, 4], False),
                            ("c", [1, 2, 3, 4, 5], True), ("d", [1, 1, 2, 3, 4, 5], False)):
    ok("2.1 " + n, (sorted(origen) == [1, 2, 3, 4, 5]) == esperado)
# 2.4
for n, (u, v), esperado in (("a", (2, 5), True), ("b", (0, 1), False), ("c", (-2, -7), True),
                            ("d", (-5, -14), False), ("e", (R(1, 3), 0), True)):
    ok("2.4 " + n, (3*u - 1 == v) == esperado)
# 2.6
for v, s in ((1, {-sp.sqrt(2), sp.sqrt(2)}), (0, {-1, 1}), (3, {-2, 2}), (-4, set())):
    ok(f"2.6 {v}", set(sp.solve(x**2 - 1 - v, x)) == s)
# 2.7
ok("2.7 a", function_range(x**2, x, RR) == sp.Interval(0, oo))
ok("2.7 b", function_range(x + 3, x, RR) == RR)
f, k = x**4 + x + 3, 4**R(-1, 3)
m = 3 - 3*k/4
ok("2.7 e", sp.simplify(sp.diff(f, x).subs(x, -k)) == 0 and sp.simplify(f.subs(x, -k) - m) == 0
   and sp.simplify(sp.expand((x + k)**2*((x - k)**2 + 2*k**2) - (f - m))) == 0)
print("      x ~", sp.N(-k, 5), " mínimo ~", sp.N(m, 6))
# 2.8
I = sp.Interval
for n, g, dom in (("a", 1/x, RR - {0}), ("b", 2/(x + 3), RR - {-3}), ("c", sp.sqrt(x), I(0, oo)),
                  ("d", sp.sqrt(x + 5), I(-5, oo)), ("e", 5/(x**2 + 4), RR)):
    ok("2.8 " + n, continuous_domain(g, x, RR) == dom)
# 2.9
for n, g, esperado in (("a", x**2, False), ("b", 2*x + 5, False), ("c", x + 1, True), ("d", -x - 1, False), ("e", x/2, False)):
    ok("2.9 " + n, all(g.subs(x, p) == q for p, q in ((0, 1), (-1, 0), (4, 5))) == esperado)
print("Todo verificado." if not fallas else f"{fallas} fallas")
