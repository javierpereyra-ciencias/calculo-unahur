"""Genera los gráficos de la unidad 9. Uso: python graficos_u9.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SALIDA = Path(__file__).resolve().parent.parent / "unidad-9" / "img"
SALIDA.mkdir(parents=True, exist_ok=True)
AZUL, ROJO, GRIS, NEGRO = "#1d4ed8", "#c2410c", "#6b7280", "#111827"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#e5e7eb",
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / nombre, dpi=160)
    plt.close(fig)


def por_signo(ax, f, g, x, positivo, negativo):
    """Dibuja f en azul donde g > 0 y en rojo donde g < 0."""
    y, s = f(x), g(x)
    ax.plot(x, np.where(s >= 0, y, np.nan), color=AZUL, lw=2.2, label=positivo)
    ax.plot(x, np.where(s <= 0, y, np.nan), color=ROJO, lw=2.2, label=negativo)
    ax.axhline(0, color=NEGRO, lw=.8)
    ax.set_xlabel("x")


def marcar(ax, x, y, texto, dx=0, dy=9, ha="center", color=NEGRO):
    ax.plot(x, y, "o", color=color, ms=6, zorder=5)
    ax.annotate(texto, (x, y), (dx, dy), textcoords="offset points", ha=ha, fontsize=9)


# 9.1
fig, ejes = plt.subplots(1, 3, figsize=(11, 3.8))
for ax, f, lim, alto, r, t in zip(ejes, (lambda x: x**2 - 4, lambda x: -2*x + 6, lambda x: x**3 - 9*x),
                                 ((-3.5, 3.5), (-1, 7), (-4, 4)), ((-5, 8), (-8, 8), (-20, 20)),
                                 ((-2, 2), (3,), (-3, 0, 3)), ("a) x² − 4", "b) −2x + 6", "c) x³ − 9x")):
    por_signo(ax, f, f, np.linspace(*lim, 4001), "positiva", "negativa")
    ax.plot(r, [0]*len(r), "o", color=NEGRO, ms=5, zorder=5)
    ax.set(xlim=lim, ylim=alto, title=t)
ejes[1].legend(fontsize=9)
guardar(fig, "9-1-signos.png")

# 9.2
fig, ejes = plt.subplots(2, 2, figsize=(9, 7))
datos = ((lambda x: x**2 - 6*x + 8, lambda x: 2*x - 6, (0, 6), (-2.5, 8), "a) x² − 6x + 8", ((3, -1, "mín (3, −1)", -16),)),
         (lambda x: -x**2 + 4*x, lambda x: -2*x + 4, (-1, 5), (-5, 5.5), "b) −x² + 4x", ((2, 4, "máx (2, 4)", 8),)),
         (lambda x: x**3 - 3*x**2, lambda x: 3*x**2 - 6*x, (-1.3, 3.5), (-6, 4), "c) x³ − 3x²", ((0, 0, "máx (0, 0)", 8), (2, -4, "mín (2, −4)", -16))),
         (lambda x: x**2/2 - 2*x + 1, lambda x: x - 2, (-1.5, 5.5), (-2.2, 5), "d) x²/2 − 2x + 1", ((2, -1, "mín (2, −1)", -16),)))
for ax, (f, g, lim, alto, t, puntos) in zip(ejes.flat, datos):
    por_signo(ax, f, g, np.linspace(*lim, 4001), "crece", "decrece")
    for px, py, texto, dy in puntos:
        marcar(ax, px, py, texto, dy=dy)
    ax.set(xlim=lim, ylim=alto, title=t)
ejes[0, 0].legend(fontsize=9, loc="upper center")
guardar(fig, "9-2-extremos.png")

# 9.3
fig, ejes = plt.subplots(1, 3, figsize=(11, 4))
datos = ((lambda x: x**3 - 6*x**2 + 9*x, lambda x: 6*x - 12, (-.5, 4.5), (-4, 8), "a) x³ − 6x² + 9x", ((2, 2, "(2, 2)", 9, 3),)),
         (lambda x: x**4 - 2*x**3, lambda x: 12*x*(x - 1), (-1, 2.3), (-2.5, 3), "b) x⁴ − 2x³", ((0, 0, "(0, 0)", 6, 6), (1, -1, "(1, −1)", 8, 3))),
         (lambda x: -x**3 + 3*x + 2, lambda x: -6*x, (-2.4, 2.4), (-3, 8), "c) −x³ + 3x + 2", ((0, 2, "(0, 2)", 9, -6),)))
for ax, (f, g, lim, alto, t, puntos) in zip(ejes, datos):
    por_signo(ax, f, g, np.linspace(*lim, 4001), "cóncava hacia arriba", "cóncava hacia abajo")
    for px, py, texto, dx, dy in puntos:
        marcar(ax, px, py, texto, dx, dy, "left")
    ax.set(xlim=lim, ylim=alto, title=t)
ejes[2].legend(fontsize=8, loc="upper right")
guardar(fig, "9-3-concavidad.png")


def completo(nombre, f, tramos, xlim, ylim, puntos, vertical=None, horizontal=None):
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    for u, v in tramos:
        x = np.linspace(u, v, 3000)
        ax.plot(x, f(x), color=AZUL, lw=2)
    ax.axhline(0, color=NEGRO, lw=.8)
    ax.axvline(0, color=NEGRO, lw=.8)
    if vertical is not None:
        ax.axvline(vertical, color=ROJO, ls="--", lw=1.3, label=f"x = {vertical}".replace("-", "−"))
    if horizontal is not None:
        ax.axhline(horizontal, color=ROJO, ls=":", lw=1.8, label=f"y = {horizontal}")
        ax.legend(title="asíntotas", fontsize=9)
    for p in puntos:
        marcar(ax, *p)
    ax.set(xlim=xlim, ylim=ylim, xlabel="x", ylabel="f(x)")
    guardar(fig, nombre)


r3, r2, r6 = 3**.5, 2**.5, 6**.5/3
completo("9-4a.png", lambda x: x**3 - 3*x, [(-2.6, 2.6)], (-2.6, 2.6), (-4, 4),
         [(-1, 2, "máximo (−1, 2)"), (1, -2, "mínimo (1, −2)", 0, -17), (0, 0, "inflexión (0, 0)", 9, 5, "left"),
          (-r3, 0, "−√3", -8, 5, "right"), (r3, 0, "√3", 8, -13, "left")])
completo("9-4b.png", lambda x: -x**2 + 2*x + 3, [(-2.2, 4.2)], (-2.2, 4.2), (-5, 5.5),
         [(1, 4, "máximo (1, 4)"), (-1, 0, "−1", -8, 5, "right"), (3, 0, "3", 8, 5, "left")])
completo("9-4c.png", lambda x: x**4 - 4*x**2, [(-2.4, 2.4)], (-2.6, 2.6), (-5, 5),
         [(0, 0, "máximo (0, 0)"), (-r2, -4, "mínimo (−√2, −4)", 0, -16), (r2, -4, "mínimo (√2, −4)", 0, -16),
          (-r6, -20/9, "inflexión", 9, -3, "left"), (r6, -20/9, "inflexión", -9, -3, "right"),
          (-2, 0, "−2", -8, 5, "right"), (2, 0, "2", 8, 5, "left")])
completo("9-5a.png", lambda x: 1/(x - 2), [(-3, 2 - 1e-3), (2 + 1e-3, 7)], (-3, 7), (-5, 5), [], 2, 0)
completo("9-5b.png", lambda x: x/(x + 1), [(-6, -1 - 1e-3), (-1 + 1e-3, 5)], (-6, 5), (-5, 7),
         [(0, 0, "(0, 0)", 8, -13, "left")], -1, 1)
completo("9-5c.png", lambda x: x*np.exp(x), [(-6, 1)], (-6, 1), (-.6, 1),
         [(-1, -np.exp(-1), "mínimo (−1, −1/e)", 0, -17), (-2, -2*np.exp(-2), "inflexión (−2, −2/e²)", -6, -16, "right"),
          (0, 0, "(0, 0)", 9, -13, "left")], None, 0)
