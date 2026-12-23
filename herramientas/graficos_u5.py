"""Genera los gráficos de la unidad 5. Uso: python graficos_u5.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SALIDA = Path(__file__).resolve().parent.parent / "unidad-5" / "img"
SALIDA.mkdir(parents=True, exist_ok=True)
AZUL, ROJO, GRIS, NEGRO = "#1d4ed8", "#c2410c", "#6b7280", "#111827"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#e5e7eb",
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / nombre, dpi=160)
    plt.close(fig)


# 5.2
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4))
a.plot([-1, 2], [0, 0], color=AZUL, lw=2)
a.plot([2, 5], [1, 1], color=AZUL, lw=2)
a.plot(2, 0, "o", mfc="white", mec=AZUL, ms=7)
a.plot(2, 1, "o", color=AZUL, ms=7)
a.set(xlim=(-1, 5), ylim=(-.6, 1.6), title="Un salto", xlabel="x")
for desde, hasta in ((-1, 2 - 1e-3), (2 + 1e-3, 5)):
    x = np.linspace(desde, hasta, 2000)
    b.plot(x, 1/(x - 2), color=AZUL)
b.axvline(2, color=ROJO, ls="--", lw=1.3, label="asíntota x = 2")
b.axhline(0, color=NEGRO, lw=.8)
b.set(xlim=(-1, 5), ylim=(-8, 8), title="Una asíntota vertical", xlabel="x")
b.legend(fontsize=9, loc="upper left")
guardar(fig, "5-2-sin-limite.png")

# 5.4
fig, ax = plt.subplots(figsize=(8, 4.4))
ax.axvspan(3, 5, color=ROJO, alpha=.1, lw=0)
for x in (np.linspace(0, 3, 600), np.linspace(5, 8, 600)):
    ax.plot(x, np.sqrt(np.maximum((x - 5)*(x - 3), 0)), color=AZUL, lw=2)
ax.plot([3, 5], [0, 0], "o", color=AZUL, ms=6)
ax.text(4, 1.9, "no está definida\n(f(x) < 0)", ha="center", color=ROJO)
ax.annotate("por derecha\ntiende a 0", (5.05, .32), (6.1, .45), arrowprops={"arrowstyle": "->", "color": GRIS}, va="center")
ax.set(xlim=(0, 8), ylim=(-.2, 4), xlabel="x", ylabel="g(f(x))")
guardar(fig, "5-4-composicion.png")

# 5.5
fig, ax = plt.subplots(figsize=(8, 4.4))
x = np.concatenate([np.linspace(4, 5 - 1e-3, 6000), np.linspace(5 + 1e-3, 6, 6000)])
u = (x - 5)**2
ax.plot(x, 2*u, color=ROJO, ls="--", label="2(x − 5)²")
ax.plot(x, u, color=GRIS, ls="--", label="(x − 5)²")
ax.plot(x, (1.5 + .45*np.sin(6/(x - 5)))*u, color=AZUL, lw=1.6, label="f(x) · (x − 5)²")
ax.plot(5, 0, "o", mfc="white", mec=NEGRO, ms=6, zorder=5)
ax.set(xlim=(4, 6), ylim=(-.1, 2), xlabel="x")
ax.legend(loc="upper center")
guardar(fig, "5-5-sandwich.png")

# 5.8
fig, ax = plt.subplots(figsize=(8, 4.8))
M, d = 4, 1/4
ax.axvspan(-d, 0, color=ROJO, alpha=.13, lw=0)
ax.axvspan(0, d, color=AZUL, alpha=.13, lw=0)
for x in (np.linspace(-1.5, -.05, 800), np.linspace(.05, 1.5, 800)):
    ax.plot(x, 1/x, color=NEGRO, lw=1.6)
ax.axhline(M, color=AZUL, ls="--", lw=1.2)
ax.axhline(-M, color=ROJO, ls="--", lw=1.2)
ax.plot([d], [M], "o", color=AZUL)
ax.plot([-d], [-M], "o", color=ROJO)
ax.text(1.48, M + .3, "M", color=AZUL, ha="right")
ax.text(-1.48, -M + .3, "−M", color=ROJO)
ax.text(.4, 7, "si 0 < x < δ, la curva\nqueda por encima de M", color=AZUL, va="center")
ax.text(-.4, -7, "si −δ < x < 0, la curva\nqueda por debajo de −M", color=ROJO, va="center", ha="right")
ax.axhline(0, color=NEGRO, lw=.8)
ax.set_xticks([-1, -d, 0, d, 1], ["−1", "−δ", "0", "δ", "1"])
ax.set(xlim=(-1.5, 1.5), ylim=(-10, 10), xlabel="x", ylabel="1/x")
guardar(fig, "5-8-definicion.png")
