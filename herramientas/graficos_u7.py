"""Genera los gráficos de la unidad 7. Uso: python graficos_u7.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SALIDA = Path(__file__).resolve().parent.parent / "unidad-7" / "img"
SALIDA.mkdir(parents=True, exist_ok=True)
AZUL, ROJO, GRIS, NEGRO = "#1d4ed8", "#c2410c", "#6b7280", "#111827"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#e5e7eb",
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / nombre, dpi=160)
    plt.close(fig)


# 7.1
fig, ejes = plt.subplots(1, 3, figsize=(11, 3.8))
n, p = np.linspace(-2, 0, 200), np.linspace(0, 2, 200)
for ax, izq, titulo in zip(ejes, (-n, 0*n, n**2), ("f(x) = |x|", "g(x)", "h(x)")):
    ax.plot(n, izq, color=AZUL, lw=2)
    ax.plot(p, p, color=ROJO, lw=2)
    ax.plot(0, 0, "o", color=NEGRO, ms=6, zorder=5)
    ax.set(xlim=(-2, 2), ylim=(-.5, 2.5), title=titulo, xlabel="x")
guardar(fig, "7-1-puntas.png")

# 7.3
fig, ax = plt.subplots(figsize=(7, 5.6))
x = np.linspace(-3, 8, 600)
ax.plot(x, x**2 + x, color=AZUL, lw=2, label="f(x) = x² + x")
ax.plot(x, 5*x - 4, color=ROJO, lw=1.6, label="tangente: y = 5x − 4")
ax.plot(x, -x/5 + 32/5, color=GRIS, lw=1.6, ls="--", label="normal: y = −x/5 + 32/5")
ax.plot(2, 6, "o", color=NEGRO, zorder=5)
ax.annotate("(2, 6)", (2, 6), (14, 8), textcoords="offset points")
ax.axhline(0, color=NEGRO, lw=.8)
ax.set(xlim=(-3, 8), ylim=(-1, 9), xlabel="x", aspect="equal")
ax.legend(loc="lower right", fontsize=9)
guardar(fig, "7-3-tangente.png")

# 7.5
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4))
x = np.linspace(-1, 1, 200)
a.plot(x, 7*x - 4, color=ROJO, lw=2, label="7x − 4")
x = np.linspace(1, 2.5, 200)
a.plot(x, 3*x**2 + x - 1, color=AZUL, lw=2, label="3x² + x − 1")
a.plot(1, 3, "o", color=NEGRO, zorder=5)
a.set(title="a) Unión en x = 1", xlabel="x")
x = np.linspace(-2, 2, 200)
b.plot(x, x/(x - 3), color=AZUL, lw=2, label="x/(x − 3)")
x = np.linspace(2, 4, 200)
b.plot(x, -3*x + 4, color=ROJO, lw=2, label="−3x + 4")
b.plot(2, -2, "o", color=NEGRO, zorder=5)
b.set(title="b) Unión en x = 2", xlabel="x")
for ax in (a, b):
    ax.legend()
guardar(fig, "7-5-union.png")
