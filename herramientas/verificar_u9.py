"""Verifica con SymPy los resultados de la unidad 9. Uso: python verificar_u9.py"""
import sympy as sp

x = sp.symbols("x", real=True)
R, sq, e, oo, d, lim = sp.Rational, sp.sqrt, sp.exp, sp.oo, sp.diff, sp.limit
fallas = 0


def ok(nombre, condicion):
    global fallas
    fallas += not bool(condicion)
    print(("ok    " if condicion else "FALLA ") + nombre)


def signos(g, cortes):
    """Signo de g en cada intervalo que dejan los cortes, probando puntos interiores."""
    c = sorted(cortes)
    pts = [c[0]-1] + [(u+v)/2 for u, v in zip(c, c[1:])] + [c[-1]+1] if c else [sp.Integer(0)]
    return "".join("+" if g.subs(x, p) > 0 else "-" for p in pts)


def ceros(g):
    return set(sp.solve(sp.together(g), x))


def estudio(n, f, raices, s0, crit, s1, infl, s2, fuera=()):
    """raices, crit e infl son diccionarios punto: valor; s0, s1 y s2, los signos de f, f' y f''."""
    f1, f2 = d(f, x), d(f, x, 2)
    ok(f"{n} f", ceros(f) == set(raices) and signos(f, {*raices, *fuera}) == s0)
    ok(f"{n} f'", ceros(f1) == set(crit) and signos(f1, {*crit, *fuera}) == s1
       and all(sp.simplify(f.subs(x, p) - v) == 0 for p, v in crit.items()))
    ok(f"{n} f''", ceros(f2) == set(infl) and signos(f2, {*infl, *fuera}) == s2
       and all(sp.simplify(f.subs(x, p) - v) == 0 for p, v in infl.items()))


# 9.1
for n, f, r, s in (("a", x**2-4, {-2, 2}, "+-+"), ("b", -2*x+6, {3}, "+-"), ("c", x**3-9*x, {-3, 0, 3}, "-+-+")):
    ok("9.1 " + n, ceros(f) == r and signos(f, {sp.Integer(i) for i in r}) == s)
# 9.2
for n, f, c, s in (("a", x**2-6*x+8, {3: -1}, "-+"), ("b", -x**2+4*x, {2: 4}, "+-"),
                   ("c", x**3-3*x**2, {0: 0, 2: -4}, "+-+"), ("d", x**2/2-2*x+1, {2: -1}, "-+")):
    ok("9.2 " + n, ceros(d(f, x)) == set(c) and all(f.subs(x, p) == v for p, v in c.items())
       and signos(d(f, x), {sp.Integer(i) for i in c}) == s)
# 9.3
for n, f, c, s in (("a", x**3-6*x**2+9*x, {2: 2}, "-+"), ("b", x**4-2*x**3, {0: 0, 1: -1}, "+-+"), ("c", -x**3+3*x+2, {0: 2}, "+-")):
    ok("9.3 " + n, ceros(d(f, x, 2)) == set(c) and all(f.subs(x, p) == v for p, v in c.items())
       and signos(d(f, x, 2), {sp.Integer(i) for i in c}) == s)
# 9.4
S = sp.Integer
estudio("9.4 a", x**3-3*x, {S(0): 0, sq(3): 0, -sq(3): 0}, "-+-+", {S(-1): 2, S(1): -2}, "+-+", {S(0): 0}, "-+")
estudio("9.4 b", -x**2+2*x+3, {S(-1): 0, S(3): 0}, "-+-", {S(1): 4}, "+-", {}, "-")
estudio("9.4 c", x**4-4*x**2, {S(-2): 0, S(0): 0, S(2): 0}, "+--+", {-sq(2): -4, S(0): 0, sq(2): -4}, "-+-+",
        {-sq(6)/3: R(-20, 9), sq(6)/3: R(-20, 9)}, "+-+")
# 9.5
f = 1/(x-2)
estudio("9.5 a", f, {}, "-+", {}, "--", {}, "-+", (S(2),))
ok("9.5 a asíntotas", lim(f, x, 2, "-") == -oo and lim(f, x, 2, "+") == oo and lim(f, x, oo) == lim(f, x, -oo) == 0)
f = x/(x+1)
estudio("9.5 b", f, {S(0): 0}, "+-+", {}, "++", {}, "+-", (S(-1),))
ok("9.5 b asíntotas", lim(f, x, -1, "-") == oo and lim(f, x, -1, "+") == -oo and lim(f, x, oo) == lim(f, x, -oo) == 1)
f = x*e(x)
estudio("9.5 c", f, {S(0): 0}, "-+", {S(-1): -e(-1)}, "-+", {S(-2): -2*e(-2)}, "-+")
ok("9.5 c asíntotas", lim(f, x, -oo) == 0 and lim(f, x, oo) == oo)
print("      -1/e ~", sp.N(-e(-1), 4), " -2/e² ~", sp.N(-2*e(-2), 4), " √6/3 ~", sp.N(sq(6)/3, 4))
print("Todo verificado." if not fallas else f"{fallas} fallas")
