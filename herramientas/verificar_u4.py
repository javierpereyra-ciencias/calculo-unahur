"""Verifica con SymPy los resultados de la unidad 4. Uso: python verificar_u4.py"""
import math
import sympy as sp

x, y, t = sp.symbols("x y t", real=True)
a, b, c, d = sp.symbols("a b c d", nonzero=True)
R = sp.Rational
fallas = 0


def ok(nombre, condicion):
    global fallas
    bien = bool(condicion)
    fallas += not bien
    print(("ok    " if bien else "FALLA ") + nombre)


def igual(p, q):
    return sp.simplify(p - q) == 0


def raices(p):
    return set(sp.real_roots(sp.Poly(sp.expand(p), x)))


# 4.1
ok("4.1 a", raices(7*(x-5)*(x+4)*(x**2+1)) == {5, -4})
ok("4.1 b", raices((3*x+1)*(2*x**2+x)) == {R(-1, 3), 0, R(-1, 2)})
ok("4.1 c", raices(2*x**2+2*x+2) == set() and sp.discriminant(2*x**2+2*x+2, x) == -12)
ok("4.1 d", raices((x-1)*(x+1)-3) == {2, -2})
# 4.2
for n, p, g, k in (("a", x*(x-1)*(x+1)*(x-2)*(x+2), 5, 5), ("b", x*(x-1)*(x+1)*(x**2+1), 5, 3),
                   ("c", x**4+1, 4, 0), ("d", x**16+1, 16, 0)):
    ok("4.2 " + n, sp.degree(sp.expand(p), x) == g and len(raices(p)) == k)
# 4.4
f = (a*x+b)/(c*x+d)
ok("4.4 forma separada", igual(f, a/c + (b*c-a*d)/(c*(c*x+d))))
ok("4.4 c", igual(sp.limit(f, x, sp.oo), a/c))
# 4.5
f1, f2, f3 = x**2-1, 2*x+2, (x-4)*(x+2)*(x-1)
ok("4.5 f1/f2", igual(f1/f2, (x-1)/2) and sp.limit(f1/f2, x, -1) == -1)
ok("4.5 f2/f1", igual(f2/f1, 2/(x-1)) and sp.limit(f2/f1, x, -1) == -1)
ok("4.5 f1/f3", igual(f1/f3, (x+1)/((x-4)*(x+2))) and sp.limit(f1/f3, x, 1) == R(-2, 9))
ok("4.5 f3/f2 lados", sp.limit(f3/f2, x, -1, "+") == sp.oo and sp.limit(f3/f2, x, -1, "-") == -sp.oo)
ok("4.5 f1/f3 en 4", sp.limit(f1/f3, x, 4, "+") == sp.oo and sp.limit(f1/f3, x, 4, "-") == -sp.oo)
ok("4.5 f1/f3 en -2", sp.limit(f1/f3, x, -2, "+") == sp.oo and sp.limit(f1/f3, x, -2, "-") == -sp.oo)
ok("4.5 f1/f3 en 2", (f1/f3).subs(x, 2) == R(-3, 8))


def tabla(nombre, g, puntos):
    print("      " + nombre, [(p, round(float(g.subs(x, sp.Rational(p))), 4)) for p in puntos])


tabla("f1/f2", f1/f2, ["-1.1", "-1.01", "-1.001", "-0.999", "-0.99", "-0.9"])
tabla("f3/f2", f3/f2, ["-1.1", "-1.01", "-1.001", "-0.999", "-0.99", "-0.9"])
tabla("f1/f3 en 4", f1/f3, ["3.9", "3.99", "3.999", "4.001", "4.01", "4.1"])
tabla("f1/f3 en 2", f1/f3, ["1.9", "1.99", "1.999", "2.001", "2.01", "2.1"])
tabla("f1/f3 en 1", f1/f3, ["0.9", "0.99", "0.999", "1.001", "1.01", "1.1"])
# 4.6 y 4.7
ok("4.6", 2**18 < 300_000 < 2**19 and (2**18, 2**19) == (262144, 524288))
ok("4.7 a y b", 2**10 * 10 == 10240 and 2**20 * 10 == 10485760)
ok("4.7 d", 2**23 * 10 < 10**8 < 2**24 * 10 and (2**23 * 10, 2**24 * 10) == (83886080, 167772160))
print("      4.7 c:", f"{0.1 * 2**90:.3e}", " log2(10^7) =", round(math.log2(1e7), 3))
# 4.8
inv = (10*x+1)/(2*(1-x))
g = (2*x-1)/(2*x+10)
ok("4.8 a", igual(6*((x-5)/6)+5, x))
ok("4.8 b", igual(g.subs(x, inv), x) and igual(inv.subs(x, g), x))
ok("4.8 b no alcanza 1", sp.solve(sp.Eq(2*x-1, 2*x+10), x) == [])
# 4.9
q8 = (x**2-1)*(x**2-4)*(x**2-9)*(x**2-16)
ok("4.9 e", raices(q8) == {-4, -3, -2, -1, 1, 2, 3, 4} and raices(x**2+1) == set())
ok("4.9 f", igual((x**3-x**2)/x**2, x-1))
# 4.10
r = sp.sqrt(2)/2
esperado = [(r, r, 1), (0, 1, None), (-r, r, -1), (-1, 0, 0), (-r, -r, 1), (0, -1, None), (r, -r, -1), (1, 0, 0)]
for k, (co, se, ta) in enumerate(esperado, 1):
    v = k*sp.pi/4
    ok(f"4.10 {v}", sp.cos(v) == co and sp.sin(v) == se and (sp.tan(v) == sp.zoo if ta is None else sp.tan(v) == ta))
# 4.12 a 4.14
ok("4.12 c", 500*R(4, 5)**3 == 256)
ok("4.13 b", R(105, 100)*R(11, 10) == R(1155, 1000))
print("      4.13 d: largo, ancho, área, factor =", *(round(v, 3) for v in (2*1.05**20, 1.1**20, 2*1.155**20, 1.155**20)))
ok("4.14 R(0)", R(200, 50) == 4)
print("      4.14: base, E(15), I(15), R(15) =", *(round(v, 4) for v in (1.12/.95, 200*1.12**15, 50*.95**15, 4*(1.12/.95)**15)))
# 4.15 y 4.16
ok("4.15", 2**10 == 1024 and 2**(30//3) == 1024 and 2**(20//2) == 1024)
ok("4.16 b", [sum(2**(k-1) for k in range(1, n+1)) for n in (4, 9)] == [15, 511])
ok("4.16 b general", all(sum(2**(k-1) for k in range(1, n+1)) == 2**n-1 for n in range(1, 65)))
ok("4.16 c", 2**19 < 10**6 < 2**20 and 2**20 == 1048576)
print("      4.16 d:", 2**64-1, "granos =", (2**64-1)//40000, "kg")
# 4.17
T = lambda palabras: 2**(2*palabras-1)  # en millonésimas de segundo
ok("4.17 c", 2*512 == 1024)
e = 5999*math.log10(2)-6
print("      4.17 d:", round(10**(e % 1), 2), "x 10 ^", int(e), "s")
ok("4.17 e", sp.Rational(T(2000), 2*T(1000)) == 2**1999)
ok("4.17 e umbral", all(T(n) > T(k)+T(n-k) for n in range(2, 60) for k in range(1, n)))
print("Todo verificado." if not fallas else f"{fallas} fallas")
