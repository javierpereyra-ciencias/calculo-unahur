"""Verifica con SymPy los resultados de la unidad 6. Uso: python verificar_u6.py"""
import sympy as sp

x, a, h = sp.symbols("x a h", real=True)
R, oo, lim, sq = sp.Rational, sp.oo, sp.limit, sp.sqrt
fallas = 0


def ok(nombre, condicion):
    global fallas
    fallas += not bool(condicion)
    print(("ok    " if condicion else "FALLA ") + nombre)


def lados(f, p):
    return lim(f, x, p, "-"), lim(f, x, p, "+")


# 6.1
f = x**2 + 3*x + 1
ok("6.1 a", sp.expand(f.subs(x, a+h) - f.subs(x, a) - h*(2*a+3+h)) == 0)
ok("6.1 b", lim(2**h, h, 0) == 1)
ok("6.1 c", lim(x+4, x, 1) == 5)
# 6.2
ok("6.2 a", sp.cancel((2*x-1)*(5*x-5)/(x-1) - (10*x-5)) == 0 and (10*x-5).subs(x, 1) == 5)
ok("6.2 b", lados((2*x-4)*(3*x-4)/(x-1), 1) == (-oo, oo))
f = (x-1)/(x*(x**2-4))
ok("6.2 e", lados(f, -2) == (oo, -oo) and lados(f, 0) == (-oo, oo) and lados(f, 2) == (-oo, oo))
f = (x-1)**2/(x**2-1)
ok("6.2 f", sp.cancel(f - (x-1)/(x+1)) == 0 and lados(f, 1) == (0, 0) and lados(f, -1) == (oo, -oo))
# 6.3
A = x**3 - 15*x**2 - 3*x + 45
B = x**3 - 5*x**2 - 6*x + 30
C = x**3 - R("1.2")*x**2 - R("1.3")*x + R("1.56")
D = x**5 - R("6.5")*x**4 - R("10.27")*x**3 + R("84.593")*x**2 + R("2.1402")*x - R("121.026")
ok("6.3 a", sp.expand((x-15)*(x**2-3) - A) == 0)
ok("6.3 b", sp.expand((x-5)*(x**2-6) - B) == 0)
ok("6.3 c", sp.expand((x-R("1.2"))*(x**2-R("1.3")) - C) == 0)
for n, p, puntos in (("a", A, "-2 -1 1 2 14 15 16 1.5 1.75 1.7 1.73 1.74"), ("b", B, "-3 -2 2 3 4 5 6"),
                     ("c", C, "-2 -1 0 1 1.1 1.15 1.2 1.3 2"), ("d", D, "-4 -3 -2 -1 0 1 2 3 4 5 6")):
    print(f"      6.3 {n}:", ", ".join(f"p({q}) = {float(p.subs(x, R(q))):.6g}" for q in puntos.split()))
for r in "-3.3 -1.2 1.4 3.7 5.9".split():
    u, v = (D.subs(x, R(r) + d) for d in (-R("0.01"), R("0.01")))
    print(f"      6.3 d {r}: {float(u):.3f} {float(v):.3f}  en {r}: {float(D.subs(x, R(r))):.6f}")
    ok(f"6.3 d cambio de signo alrededor de {r}", u*v < 0)
# 6.5 y 6.6
ok("6.5", lim((x**2-4*x+4)/(x-2), x, 2) == 0)
ok("6.6 j", lim(1/(1-x), x, 1, "-") == oo and lim(1/(1-x), x, 0, "+") == 1)
print("Todo verificado." if not fallas else f"{fallas} fallas")
