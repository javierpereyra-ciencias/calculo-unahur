"""Verifica con SymPy los resultados de la unidad 1. Uso: python verificar_u1.py"""
import sympy as sp

x = sp.symbols("x", real=True)
a, b, c, d = sp.symbols("a b c d", real=True, nonzero=True)
R, sq, oo = sp.Rational, sp.sqrt, sp.oo
fallas = 0


def ok(nombre, condicion):
    global fallas
    fallas += not bool(condicion)
    print(("ok    " if condicion else "FALLA ") + nombre)


def igual(u, v):
    return sp.simplify(u - v) == 0


# 1.1
ok("1.1 a", igual((R(2, 3) - R(1, 4))*R(12, 5) + sq(R(9, 16)), R(7, 4)))
ok("1.1 b", igual((sq(50) - sq(8))/sq(2) + R(1, 2)**-2, 7))
ok("1.1 c", igual(R(3)**-1*3**4/R(3)**2 - sp.real_root(-27, 3)*(R(5, 2) - 2), R(9, 2)))
ok("1.1 d", igual((sq(3) + sq(2))*(sq(3) - sq(2)) + 1/(R(1, 2) + R(1, 3)), R(11, 5)))
# 1.2
for n, ec, s in (("a", 3*x + 1 - 2, R(1, 3)), ("b", R(2, 5)*(x + R(1, 2)) + 1, -3), ("c", 2/x - 3, R(2, 3)),
                 ("d", (x - 1)/2 - 2*x + 8, 5), ("e", x/2 + 1 - x - 2, -2)):
    ok("1.2 " + n, sp.solve(ec, x) == [s])
# 1.3
I = sp.Interval
conj = lambda r: sp.solveset(r, x, sp.S.Reals)
ok("1.3 a", conj(3*x - 5 <= 7 + x) == I(-oo, 6))
ok("1.3 b", conj((3*x + 1)/2 > -2).intersect(conj((3*x + 1)/2 <= 5)) == I.Lopen(R(-5, 3), 3))
ok("1.3 c", conj(2/(x - 1) > 0) == I.open(1, oo))
ok("1.3 d", conj(x**2 - 4 >= 0) == I(-oo, -2) + I(2, oo))
# 1.4
ok("1.4 a", sp.expand((a + b)**2 - a**2 - 2*a*b - b**2) == 0)
ok("1.4 b", sp.expand((a + b)*(a - b) - a**2 + b**2) == 0)
ok("1.4 c", igual((a/b)**-1, b/a))
ok("1.4 d", igual((a/b)/(c/d), a*d/(b*c)))
print("Todo verificado." if not fallas else f"{fallas} fallas")
