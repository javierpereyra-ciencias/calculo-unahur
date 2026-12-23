"""Controla con SymPy los resultados de la unidad 3. Uso: python verificar_u3.py"""
from sympy import (Rational as R, Symbol, cbrt, expand, nroots, real_roots, simplify, solve,
                   sqrt, symbols, Interval, S, diff, solveset, floor)

x = Symbol("x", real=True)
p = Symbol("p", positive=True)
t, n = symbols("t n")


def ok(nombre, condicion):
    assert bool(condicion), f"FALLA {nombre}"
    print("ok ", nombre)


# 3.1
fa = x**5 + 4*x + 3 - 2
ok("3.1a derivada siempre positiva", solveset(diff(fa, x) <= 0, x, S.Reals).is_empty)
fb = x**5/4 - 10*x**3 + 4*x + 3 - 2
raices = real_roots(fb - 1)
ok("3.1b la recta y=1 corta cinco veces", len(raices) == 5)
print("    cortes:", [round(float(r), 2) for r in raices])
fc = (3*x**4 + 2*x**3 + 6)/(x - 7)
q = 21*x**3 + 14*x**2 + 6
ok("3.1c f(x)=f(0) equivale a x*q(x)=0", expand(7*(3*x**4 + 2*x**3 + 6) + 6*(x - 7) - x*q) == 0)
ok("3.1c q cambia de signo en (-1, -0,9)", q.subs(x, -1) == -1 and q.subs(x, R(-9, 10)) > 0)
r = [z for z in nroots(q) if z.is_real][0]
print("    raiz de q:", round(float(r), 3), " f:", round(float(fc.subs(x, r)), 4), float(R(-6, 7)))
m = x**2 - 6*x + 10
ok("3.1d tramos", (m.subs(x, 2), m.subs(x, 3), m.subs(x, 5), 4*5 - 15) == (2, 1, 5, 5))

# 3.2
pares = {"f1-f6": (p**2, sqrt(p), p), "f2-f4": (2*x + 2, (x - 2)/2, x), "f3-f5": (1/(x - 4), 1/x + 4, x)}
for k, (f, g, v) in pares.items():
    ok(f"3.2 {k}", simplify(f.subs(v, g) - v) == 0 and simplify(g.subs(v, f) - v) == 0)
f7 = (x + 5)*(x - 4) + 2
ok("3.2 f7", f7.subs(x, -5) == f7.subs(x, 4) == 2 and f7.subs(x, R(-1, 2)) == R(-73, 4))

# 3.3 y 3.4
g = (x - 1)*(x - 2)*(x + 2)
ok("3.3b", g.subs(x, 1) == g.subs(x, 2) == 0)
ok("3.4e", simplify(3*((x - 5)/3) + 5 - x) == 0)

# 3.5 d: {1} union pares -> {0} union pares
h = lambda k: k if k % 2 == 0 else 0
dom = [1] + list(range(2, 2001, 2))
ok("3.5d biyectiva (hasta 2000)", sorted(map(h, dom)) == [0] + list(range(2, 2001, 2)))

# 3.7
f, inv = (x + 1)/(x - 2), (2*x + 1)/(x - 1)
ok("3.7a", simplify(5*((x - 5)/5) + 5 - x) == 0)
ok("3.7b composiciones", simplify(f.subs(x, inv) - x) == 0 and simplify(inv.subs(x, f) - x) == 0)
ok("3.7b f nunca vale 1 y la inversa nunca vale 2", solve(f - 1, x) == [] and solve(inv - 2, x) == [])
ok("3.7e", simplify(cbrt(p)**3 - p) == 0)

# 3.8
alt = -5*t**2 + 20*t + R(3, 2)
ok("3.8", alt.subs(t, 0) == alt.subs(t, 4) == R(3, 2) and alt.subs(t, 2) == R(43, 2))
ok("3.8 forma con el vertice", expand(-5*(t - 2)**2 + R(43, 2) - alt) == 0)
print("    ceros:", [round(float(z), 3) for z in solve(alt, t)], " h(5) =", float(alt.subs(t, 5)))

# 3.9
v = (10 - t/10)*(8 - t/20)*(6 - t/50)
ok("3.9 desarrollo", expand(v - (480 - R(94, 10)*t + R(56, 1000)*t**2 - t**3/10000)) == 0)
ok("3.9 valores", (v.subs(t, 0), v.subs(t, 50), v.subs(t, 100)) == (480, R(275, 2), 0))
ok("3.9 v decrece en [0,100]", all(diff(v, t).subs(t, k) < 0 for k in range(0, 101)))
ok("3.9 medidas en t=100", (8 - R(100, 20), 6 - R(100, 50)) == (3, 4))

# 3.10
Q = 10*t + 20
ok("3.10", (Q.subs(t, 6), Q.subs(t, 12), Q.subs(t, 18)) == (80, 140, 200))

# 3.11
P = lambda k: (100*3*k)*(150*3*k)
ok("3.11a", P(1) == 135000 == 300*450)
ok("3.11c", (P(2), P(3)) == (540000, 1215000) and P(2) <= 10**6 < P(3))
ok("3.11d pixeles", P(300) == 12_150_000_000)
print("    bits por pixel  40 Gb:", round(40e9/P(300), 2), " 40 GB:", round(320e9/P(300), 2))
print("\nTodo verificado.")
