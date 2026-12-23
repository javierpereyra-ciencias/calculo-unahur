"""Genera los gráficos de la unidad 8. Uso: python graficos_u8.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SALIDA = Path(__file__).resolve().parent.parent / "unidad-8" / "img"
SALIDA.mkdir(parents=True, exist_ok=True)
AZUL, ROJO, GRIS, NEGRO = "#1d4ed8", "#c2410c", "#6b7280", "#111827"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#e5e7eb",
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / nombre, dpi=160)
    plt.close(fig)


def horizontal(ax, c, y, ancho):
    """Marca el punto (c, y) y un tramo de su tangente horizontal."""
    ax.plot([c - ancho, c + ancho], [y, y], color=ROJO, lw=2)
    ax.plot(c, y, "o", color=ROJO, ms=6, zorder=5)


# 8.1 a y b
fig, (a, b) = plt.subplots(1, 2, figsize=(9.5, 4.2))
f = lambda x: x**3 - 9*x**2 + 20*x - 12
x = np.linspace(0, 4, 400)
c = 3 - 21**.5/3
a.plot(x, f(x), color=AZUL, lw=2)
a.plot([0, 4], [-12, -12], "o--", color=GRIS)
horizontal(a, c, f(c), .8)
a.annotate("c ≈ 1,47", (c, f(c)), (0, 9), textcoords="offset points", ha="center", color=ROJO)
a.set(title="a) Rolle: tangente horizontal", xlabel="x", ylim=(-14, 4))
x = np.linspace(.75, 3.1, 400)
c = np.e - 1
b.plot(x, np.log(x), color=AZUL, lw=2, label="ln(x)")
b.plot([1, np.e], [0, 1], "o--", color=GRIS, label="recta entre los extremos")
t = np.linspace(.85, 2.75, 10)
b.plot(t, np.log(c) + (t - c)/c, color=ROJO, lw=1.6, label="tangente en c = e − 1")
b.plot(c, np.log(c), "o", color=ROJO, zorder=5)
b.set(title="b) Lagrange: tangente paralela", xlabel="x", ylim=(-.4, 1.5))
b.legend(fontsize=8, loc="lower right")
guardar(fig, "8-1-rolle-lagrange.png")

# 8.1 c y d
fig, (a, b) = plt.subplots(1, 2, figsize=(9.5, 4.2))
x = np.linspace(-1, 1, 2001)
a.plot(x, np.cbrt(x**2) - 1, color=AZUL, lw=2)
a.plot([-1, 1], [0, 0], "o--", color=GRIS)
a.plot(0, -1, "o", color=ROJO, zorder=5)
a.annotate("no es derivable en 0", (0, -1), (0, -17), textcoords="offset points", ha="center", color=ROJO)
a.set(title="c) Continua, con una punta en 0", xlabel="x", ylim=(-1.25, .25))
for x in (np.linspace(-.5, 1 - 1e-3, 3000), np.linspace(1 + 1e-3, 2.5, 3000)):
    b.plot(x, x/(x - 1), color=AZUL, lw=2)
b.plot([0, 2], [0, 2], "o--", color=GRIS)
b.axvline(1, color=ROJO, ls="--", lw=1.3)
b.set(title="d) No es continua en 1", xlabel="x", ylim=(-6, 8))
guardar(fig, "8-1-fallas.png")

# 8.2
fig, ax = plt.subplots(figsize=(8, 4.2))
f = lambda x: x*(x + 1)*(x + 2)*(x + 3)
x = np.linspace(-3.3, .3, 600)
ax.plot(x, f(x), color=AZUL, lw=2)
ax.axhline(0, color=NEGRO, lw=.8)
ax.plot([-3, -2, -1, 0], [0]*4, "o", color=AZUL, ms=6)
for c in ((-3 - 5**.5)/2, -1.5, (-3 + 5**.5)/2):
    horizontal(ax, c, f(c), .25)
ax.set(xlim=(-3.4, .4), ylim=(-1.4, 2), xlabel="x", ylabel="f(x)")
guardar(fig, "8-2-tres-soluciones.png")

# 8.3
fig, (a, b, c) = plt.subplots(1, 3, figsize=(11, 3.8))
f = lambda x: x*(x - 2)*(x - 4)
x = np.linspace(0, 4, 400)
a.plot(x, f(x), color=AZUL, lw=2)
for r in (2 - 2/3**.5, 2 + 2/3**.5):
    horizontal(a, r, f(r), .5)
a.set(title="a) Dos puntos, no uno", ylim=(-4.5, 4.5))
x = np.linspace(-1, 1, 401)
b.plot(x, abs(x), color=AZUL, lw=2)
b.set(title="c) Ninguna tangente horizontal", ylim=(-.3, 1.3))
c.plot(x, x**3, color=AZUL, lw=2)
horizontal(c, 0, 0, .35)
c.set(title="d) Derivada cero sin extremo", ylim=(-1.1, 1.1))
for ax in (a, b, c):
    ax.set_xlabel("x")
guardar(fig, "8-3-contraejemplos.png")
