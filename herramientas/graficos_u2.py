"""Genera los gráficos de la unidad 2. Uso: python graficos_u2.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SALIDA = Path(__file__).resolve().parent.parent / "unidad-2" / "img"
SALIDA.mkdir(parents=True, exist_ok=True)
AZUL, ROJO, GRIS, NEGRO = "#1d4ed8", "#c2410c", "#6b7280", "#111827"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#e5e7eb",
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / nombre, dpi=160)
    plt.close(fig)


def plano(ax, lado, paso=1):
    """Ejes cartesianos con la misma escala en x e y."""
    ax.axhline(0, color=NEGRO, lw=.9)
    ax.axvline(0, color=NEGRO, lw=.9)
    ax.set(xlim=(-lado, lado), ylim=(-lado, lado), aspect="equal", xlabel="x", ylabel="y",
           xticks=range(-lado, lado + 1, paso), yticks=range(-lado, lado + 1, paso))


# 2.2
fig, ax = plt.subplots(figsize=(5.6, 5.6))
plano(ax, 7)
for x, y, t in ((2, 5, "a) (2; 5)"), (-3, 2.5, "b) (−3; 2,5)"), (4, -5, "c) (4; −5)"),
                (-6, -3, "d) (−6; −3)"), (0, -3, "e) (0; −3)"), (2.5, -2, "f) (5/2; −2)")):
    ax.plot(x, y, "o", color=AZUL, ms=7, zorder=5)
    ax.annotate(t, (x, y), (8, 6), textcoords="offset points", fontsize=10,
                bbox={"fc": "white", "ec": "none", "pad": 1})
guardar(fig, "2-2-puntos.png")

# 2.3
fig, ejes = plt.subplots(2, 3, figsize=(10, 7))
for ax, t in zip(ejes.flat, ("a) cuatro puntos", "b) y = 5", "c) x = −2", "d) −1 ≤ x ≤ 1", "e) x ≤ 0", "f) x > 0, y > 0")):
    plano(ax, 7)
    ax.set(xticks=range(-6, 7, 2), yticks=range(-6, 7, 2))
    ax.set_title(t)
a, b, c, d, e, f = ejes.flat
a.plot([-1, 0, 0, 5], [0, 0, 4, -6], "o", color=AZUL, ms=7, zorder=5)
b.axhline(5, color=AZUL, lw=2.5)
c.axvline(-2, color=AZUL, lw=2.5)
d.axvspan(-1, 1, color=AZUL, alpha=.25)
d.axvline(-1, color=AZUL, lw=2.5)
d.axvline(1, color=AZUL, lw=2.5)
e.axvspan(-7, 0, color=AZUL, alpha=.25)
e.axvline(0, color=AZUL, lw=2.5)
f.fill_between([0, 7], 0, 7, color=AZUL, alpha=.25)
f.plot([0, 0, 7], [7, 0, 0], color=AZUL, lw=2.5, ls=":", zorder=4)
guardar(fig, "2-3-conjuntos.png")

# 2.4
fig, ax = plt.subplots(figsize=(6.4, 5.2))
x = np.linspace(-6, 3, 50)
ax.plot(x, 3*x - 1, color=AZUL, lw=2, label="y = 3x − 1")
ax.axhline(0, color=NEGRO, lw=.9)
ax.axvline(0, color=NEGRO, lw=.9)
for px, py, t, si, dx, ha in ((2, 5, "a)", True, 9, "left"), (0, 1, "b)", False, -9, "right"), (-2, -7, "c)", True, 9, "left"),
                              (-5, -14, "d)", False, -9, "right"), (1/3, 0, "e)", True, 9, "left")):
    ax.plot(px, py, "o" if si else "X", color=AZUL if si else ROJO, ms=8, zorder=5)
    ax.annotate(t, (px, py), (dx, -12 if si else 3), textcoords="offset points", ha=ha)
ax.plot([], [], "o", color=AZUL, label="está")
ax.plot([], [], "X", color=ROJO, label="no está")
ax.legend()
ax.set(xlabel="x", ylabel="y")
guardar(fig, "2-4-recta.png")

# 2.5
t = np.linspace(0, 1, 800)
curvas = {
    1: [(8*t - 4, 1.8*np.sin(1.7*(8*t - 4)) + .4)],
    2: [(np.array([k, k + 1]), np.array([k + .5, k + .5])*.8) for k in range(-4, 4)],
    3: [(2.4*np.cos(2*np.pi*t) - .4, 2.4*np.sin(2*np.pi*t) + .3)],
    4: [(s*(.35 + 3.85*t), s/(.35 + 3.85*t)) for s in (1, -1)],
    5: [(1.9*np.sin(18*t)*(.6 + .5*t), 6*t - 3)],
    6: [(6.5*t - 2.5, .8*(6.5*t - 2.5))],
}


def ejes_simples(ax, n):
    for u, v in curvas[n]:
        ax.plot(u, v, color=AZUL, lw=2.3)
    ax.axhline(0, color=NEGRO, lw=.9)
    ax.axvline(0, color=NEGRO, lw=.9)
    ax.grid(False)
    ax.set(xlim=(-4.4, 4.4), ylim=(-3.8, 3.8), xticks=[], yticks=[], title=str(n))
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.text(4.3, -.5, "x", ha="right")
    ax.text(.15, 3.4, "y")


fig, ejes = plt.subplots(2, 3, figsize=(10, 6.2))
for ax, n in zip(ejes.flat, curvas):
    ejes_simples(ax, n)
guardar(fig, "2-5-graficos.png")

fig, ejes = plt.subplots(1, 2, figsize=(8, 3.6))
for ax, n, corte in zip(ejes, (3, 5), (.8, .6)):
    ejes_simples(ax, n)
    ax.axvline(corte, color=ROJO, ls="--", lw=1.6)
    for u, v in curvas[n]:
        i = np.nonzero(np.diff(np.sign(u - corte)))[0]
        ax.plot([corte]*len(i), v[i], "o", color=ROJO, ms=7, zorder=5)
guardar(fig, "2-5-verticales.png")

# 2.7 e
fig, ax = plt.subplots(figsize=(6.6, 4.4))
x, c = np.linspace(-1.7, 1.3, 400), 4**(-1/3)
ax.plot(x, x**4 + x + 3, color=AZUL, lw=2.2)
ax.axhline(3 - .75*c, color=ROJO, ls="--", lw=1.2)
ax.plot(-c, 3 - .75*c, "o", color=ROJO, ms=7, zorder=5)
ax.annotate("mínimo ≈ (−0,63; 2,53)", (-c, 3 - .75*c), (0, -18), textcoords="offset points", ha="center")
ax.axvline(0, color=NEGRO, lw=.9)
ax.set(ylim=(1.5, 7.5), xlabel="x", ylabel="f(x)")
guardar(fig, "2-7e.png")

# 2.9
fig, ax = plt.subplots(figsize=(5, 5))
plano(ax, 6)
ax.plot([-7, 6], [-6, 7], color=ROJO, lw=2.2)
guardar(fig, "2-9-recta.png")
