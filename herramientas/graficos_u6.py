"""Genera los gráficos de la unidad 6. Uso: python graficos_u6.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SALIDA = Path(__file__).resolve().parent.parent / "unidad-6" / "img"
SALIDA.mkdir(parents=True, exist_ok=True)
AZUL, ROJO, GRIS, NEGRO = "#1d4ed8", "#c2410c", "#6b7280", "#111827"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#e5e7eb",
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / nombre, dpi=160)
    plt.close(fig)


def punto(ax, x, y, lleno=True):
    ax.plot(x, y, "o", color=AZUL, mfc=AZUL if lleno else "white", ms=7, zorder=5)


# 6.2
fig, (a, b, c) = plt.subplots(1, 3, figsize=(11, 3.8))
a.plot([-1, 3], [1, 1], color=AZUL, lw=2)
punto(a, 1, 1, False)
punto(a, 1, -1)
a.set(title="d) Evitable", ylim=(-2, 2))
b.plot([-1, 1], [1, 1], color=AZUL, lw=2)
b.plot([1, 3], [-1, -1], color=AZUL, lw=2)
punto(b, 1, 1, False)
punto(b, 1, -1)
b.set(title="c) Salto", ylim=(-2, 2))
for x in (np.linspace(-1, 1 - 1e-3, 3000), np.linspace(1 + 1e-3, 3, 3000)):
    c.plot(x, (2*x - 4)*(3*x - 4)/(x - 1), color=AZUL)
c.axvline(1, color=ROJO, ls="--", lw=1.3)
c.set(title="b) Asíntota", ylim=(-50, 30))
for ax in (a, b, c):
    ax.set(xlim=(-1, 3), xlabel="x")
guardar(fig, "6-2-tipos.png")

# 6.3 d
fig, ax = plt.subplots(figsize=(8, 4.6))
x = np.linspace(-3.7, 6.2, 1500)
ax.plot(x, np.polyval([1, -6.5, -10.27, 84.593, 2.1402, -121.026], x), color=AZUL)
ax.axhline(0, color=NEGRO, lw=.9)
for r in (-3.3, -1.2, 1.4, 3.7, 5.9):
    ax.plot(r, 0, "o", color=ROJO, ms=6, zorder=5)
    baja = r in (-1.2, 3.7)
    ax.annotate(f"{r}".replace(".", ",").replace("-", "−"), (r, 0), (9, 8 if baja else -17),
                textcoords="offset points", color=ROJO)
ax.set(xlim=(-3.8, 6.7), ylim=(-260, 260), xlabel="x", ylabel="p(x)")
guardar(fig, "6-3-raices.png")

# 6.4
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4))
for ax in (a, b):
    ax.plot([0, 1], [0, 1], color=AZUL, lw=2)
    punto(ax, 0, 0, False)
    punto(ax, 1, 1, False)
    ax.set(xlim=(-.15, 1.15), ylim=(-.15, 1.15), xlabel="x", xticks=[0, .5, 1], yticks=[0, .5, 1])
punto(a, 0, .5)
punto(a, 1, .5)
a.set_title("a) En [0, 1], sin continuidad")
b.set_title("b) Continua, pero en (0, 1)")
guardar(fig, "6-4-weierstrass.png")

# 6.6
fig, (a, b, c) = plt.subplots(1, 3, figsize=(11, 3.8))
a.plot([-5, -3], [1, 1], color=AZUL, lw=2)
a.plot([-3, -1], [-1, -1], color=AZUL, lw=2)
punto(a, -3, 1, False)
punto(a, -3, -1)
a.set(title="e) Cambia de signo sin anularse", ylim=(-2, 2), xlim=(-5, -1))
b.plot([-1, 0], [-1, -1], color=AZUL, lw=2)
b.plot([0, 1], [1, 1], color=AZUL, lw=2)
punto(b, 0, -1, False)
punto(b, 0, 1, False)
punto(b, 0, 0)
b.set(title="g) Se anula y no es continua", ylim=(-2, 2), xlim=(-1, 1))
x = np.linspace(0, .95, 500)
c.plot(x, 1/(1 - x), color=AZUL, lw=2)
punto(c, 0, 1, False)
c.axhline(1, color=GRIS, ls="--", lw=1)
c.axvline(1, color=ROJO, ls="--", lw=1.3)
c.set(title="j) Nunca baja de 1", ylim=(0, 10), xlim=(-.05, 1.05))
for ax in (a, b, c):
    ax.axhline(0, color=NEGRO, lw=.8)
    ax.set_xlabel("x")
guardar(fig, "6-6-contraejemplos.png")
