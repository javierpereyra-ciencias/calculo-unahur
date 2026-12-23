"""Genera los gráficos de la unidad 1. Uso: python graficos_u1.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SALIDA = Path(__file__).resolve().parent.parent / "unidad-1" / "img"
SALIDA.mkdir(parents=True, exist_ok=True)
AZUL, ROJO, GRIS, NEGRO = "#1d4ed8", "#c2410c", "#6b7280", "#111827"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#e5e7eb",
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / nombre, dpi=160)
    plt.close(fig)


# 1.3: (desde, hasta, extremos con su etiqueta y si están incluidos)
fig, ejes = plt.subplots(4, 1, figsize=(8, 5.2))
datos = (("a)  (−∞, 6]", [(None, 6)], [(6, "6", True)]),
         ("b)  (−5/3, 3]", [(-5/3, 3)], [(-5/3, "−5/3", False), (3, "3", True)]),
         ("c)  (1, +∞)", [(1, None)], [(1, "1", False)]),
         ("d)  (−∞, −2] ∪ [2, +∞)", [(None, -2), (2, None)], [(-2, "−2", True), (2, "2", True)]))
for ax, (titulo, tramos, extremos) in zip(ejes, datos):
    ax.axis("off")
    ax.set(xlim=(-8.5, 8.5), ylim=(-1.1, 1))
    ax.set_title(titulo, loc="left", fontsize=11)
    ax.annotate("", (8.3, 0), (-8.3, 0), arrowprops={"arrowstyle": "<->", "color": GRIS})
    for k in range(-7, 8):
        ax.plot([k, k], [-.1, .1], color=GRIS, lw=1)
    for u, v in tramos:
        ax.annotate("", (8.1 if v is None else v, 0), (-8.1 if u is None else u, 0),
                    arrowprops={"arrowstyle": "-" if None not in (u, v) else "->" if v is None else "<-",
                                "color": AZUL, "lw": 4, "shrinkA": 0, "shrinkB": 0})
    for p, texto, incluido in extremos:
        ax.plot(p, 0, "o", ms=10, mfc=AZUL if incluido else "white", mec=AZUL, mew=2, zorder=5)
        ax.text(p, -.85, texto, ha="center", fontsize=10)
guardar(fig, "1-3-rectas.png")
