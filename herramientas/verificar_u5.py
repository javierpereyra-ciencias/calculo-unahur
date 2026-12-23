"""Verifica con SymPy los resultados de la unidad 5. Uso: python verificar_u5.py"""
import sympy as sp

x, e, M = sp.symbols("x"), sp.Symbol("e", positive=True), sp.Symbol("M", positive=True)
R, oo, lim, sq = sp.Rational, sp.oo, sp.limit, sp.sqrt
fallas = 0


def ok(nombre, condicion):
    global fallas
    fallas += not bool(condicion)
    print(("ok    " if condicion else "FALLA ") + nombre)


# 5.1, con funciones que cumplen los datos: f -> 5, g -> -7, h -> 0
f, g, h = x + 4, x - 8, (x - 1)**2
ok("5.1 a", lim((h + g*h)/f + 8*f**2, x, 1) == 200)
ok("5.1 b", lim(f**g + f**h, x, 1) == R(78126, 78125) and 5**7 == 78125)
ok("5.1 c depende de h", lim(f/h, x, 1) == oo and lim(-f/h, x, 1) == -oo
   and lim(f/(x-1), x, 1, "+") == oo and lim(f/(x-1), x, 1, "-") == -oo)
# 5.2 y 5.3
ok("5.2", lim(1/(x-2), x, 2, "+") == oo and lim(1/(x-2), x, 2, "-") == -oo)
ok("5.3", lim(sp.Abs(x-5)/(x-5), x, 5, "+") == 1 and lim(sp.Abs(x-5)/(x-5), x, 5, "-") == -1)
# 5.4
F = (x-5)*(x-3)
ok("5.4 dominio", sp.solve_univariate_inequality(F >= 0, x, relational=False) == sp.Union(sp.Interval(-oo, 3), sp.Interval(5, oo)))
ok("5.4 a derecha", lim(sq(F), x, 5, "+") == 0 and F.subs(x, R(49, 10)) == R(-19, 100))
ok("5.4 b", sp.simplify(lim(F.subs(x, sq(x)), x, 5) - (20 - 8*sq(5))) == 0)
print("      5.4 b ~", sp.N(20 - 8*sq(5), 5))
ok("5.4 c", F.subs(x, 4) == -1)
# 5.5
ok("5.5", lim(x**5, x, oo) == oo and lim(1/x, x, oo) == lim(2/x, x, oo) == 0 and lim(2*(x-5)**2, x, 5) == 0)
# 5.6
for n, expr, p, r in (("a", (x**2+3)/(x-2), -1, R(-4, 3)), ("b", (x**2-1)/(x-1), 1, 2),
                      ("c", (x**2-4*x+3)/((x-2)*(x-3)), 3, 2), ("d", (x**3-8)/(x**2-4), 2, 3),
                      ("e", (sq(x)-2)/(x-4), 4, R(1, 4)), ("f", (2-sq(x-3))/(x**2-49), 7, R(-1, 56)),
                      ("g", (3*x**2-5*x+2)/(7*x**2+4*x-1), oo, R(3, 7)), ("h", (x**2+2*x)/(x**3-5), -oo, 0),
                      ("i", sq(4*x**2+1)/(x+3), -oo, -2), ("j", sq(x**2+3*x)-x, oo, R(3, 2))):
    ok("5.6 " + n, lim(expr, x, p) == r)
    if p not in (oo, -oo):
        ok(f"5.6 {n} numérico", all(abs(sp.N(expr.subs(x, p+k*R(1, 10**5))) - r) < 1e-3 for k in (1, -1)))
    else:
        ok(f"5.6 {n} numérico", abs(sp.N(expr.subs(x, 10**6 if p == oo else -10**6), 30) - r) < 1e-4)
# 5.8: en el borde de la condición se obtiene exactamente la cota pedida
ok("5.8 b", sq(M)**2 == M)
ok("5.8 c", sp.simplify(1/(1/e)) == e)
ok("5.8 d y e", 1/(1/M) == M and 1/(-1/M) == -M)
print("Todo verificado." if not fallas else f"{fallas} fallas")
