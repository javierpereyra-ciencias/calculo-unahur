"""Verifica con SymPy los resultados de la unidad 8. Uso: python verificar_u8.py"""
import sympy as sp

x, h = sp.symbols("x h", real=True)
R, sq, d = sp.Rational, sp.sqrt, sp.diff
fallas = 0


def ok(nombre, condicion):
    global fallas
    fallas += not bool(condicion)
    print(("ok    " if condicion else "FALLA ") + nombre)


def raices(f):
    return set(sp.solve(f, x))


# 8.1
f = x**3 - 9*x**2 + 20*x - 12
c = 3 - sq(21)/3
ok("8.1 a extremos", f.subs(x, 0) == f.subs(x, 4) == -12)
ok("8.1 a", raices(d(f, x)) == {c, 3 + sq(21)/3} and 0 < c < 4 < 3 + sq(21)/3)
print("      c ~", sp.N(c, 5), "y", sp.N(3 + sq(21)/3, 5))
ok("8.1 b", sp.solve(1/x - 1/(sp.E - 1), x) == [sp.E - 1] and 1 < sp.E - 1 < sp.E)
p = sp.Symbol("p", positive=True)
ok("8.1 c derivada", sp.simplify(d(p**R(2, 3) - 1, p) - 2/(3*sp.cbrt(p))) == 0)
ok("8.1 c en 0", sp.limit(p**R(2, 3)/p, p, 0) == sp.oo)
f = x/(x - 1)
ok("8.1 d", f.subs(x, 0) == 0 and f.subs(x, 2) == 2 and sp.simplify(d(f, x) + 1/(x-1)**2) == 0 and not raices(d(f, x) - 1))
ok("8.1 d errata", sp.cancel(x/(x/(x-1))) == x - 1 and (x - 1).subs(x, 2) == 1)
# 8.2
f = x*(x+1)*(x+2)*(x+3)
rs = sorted(raices(d(f, x)))
ok("8.2", raices(f) == {0, -1, -2, -3} and len(rs) == 3 and -3 < rs[0] < -2 < rs[1] < -1 < rs[2] < 0)
print("      raíces de f':", [str(sp.N(r, 4)) for r in rs])
# 8.3
f = x*(x-2)*(x-4)
rs = raices(d(f, x))
ok("8.3 a", f.subs(x, 0) == f.subs(x, 4) == 0 and rs == {2 - 2*sq(3)/3, 2 + 2*sq(3)/3} and all(0 < r < 4 for r in rs))
print("      8.3 a:", [str(sp.N(r, 4)) for r in rs])
ok("8.3 b", d(x, x) == d(x + 1, x))
ok("8.3 d", d(x**3, x).subs(x, 0) == 0)
print("Todo verificado." if not fallas else f"{fallas} fallas")
