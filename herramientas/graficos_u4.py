"""Genera los gráficos de la unidad 4. Uso: python graficos_u4.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SALIDA = Path(__file__).resolve().parent.parent / "unidad-4" / "img"
SALIDA.mkdir(parents=True, exist_ok=True)
AZUL, ROJO, GRIS = "#1d4ed8", "#c2410c", "#6b7280"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#e5e7eb",
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white"})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / nombre, dpi=160)
    plt.close(fig)


def cociente(ax, f, desde, hasta, asintotas, huecos, limite, titulo):
    """Dibuja por tramos, para que la curva no una los dos lados de una asíntota."""
    cortes = [desde, *asintotas, hasta]
    for i, (p, q) in enumerate(zip(cortes, cortes[1:])):
        x = np.linspace(p + 1e-3, q - 1e-3, 1501)
        ax.plot(x, f(x), color=AZUL)
    for i, p in enumerate(asintotas):
        ax.axvline(p, color=ROJO, ls="--", lw=1.3, label="asíntota vertical" if i == 0 else None)
    for i, (hx, hy) in enumerate(huecos):
        ax.plot(hx, hy, "o", mfc="white", mec=AZUL, ms=7, zorder=5, label="hueco" if i == 0 else None)
    ax.set(xlim=(desde, hasta), ylim=limite, title=titulo, xlabel="x")
    ax.axhline(0, color="#111827", lw=.8)


# 4.5
fig, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(9, 7))
cociente(a, lambda x: (x - 1)/2, -5, 5, [], [(-1, -1)], (-4, 4), "f₁/f₂")
cociente(b, lambda x: 2/(x - 1), -5, 5, [1], [(-1, -1)], (-8, 8), "f₂/f₁")
cociente(c, lambda x: (x + 1)/((x - 4)*(x + 2)), -6, 8, [-2, 4], [(1, -2/9)], (-4, 4), "f₁/f₃")
cociente(d, lambda x: (x - 4)*(x + 2)*(x - 1)/(2*(x + 1)), -5, 6, [-1], [], (-25, 35), "f₃/f₂")
marcas, nombres = b.get_legend_handles_labels()
fig.tight_layout(rect=(0, .05, 1, 1))
fig.legend(marcas, nombres, loc="lower center", ncol=2, frameon=False)
fig.savefig(SALIDA / "4-5-cocientes.png", dpi=160)
plt.close(fig)

# 4.8
fig, ejes = plt.subplots(1, 2, figsize=(9, 4.6))
for ax, base, nombre, inversa in ((ejes[0], 2, "2ˣ", "log₂(x)"), (ejes[1], .5, "(1/2)ˣ", "−log₂(x)")):
    x = np.linspace(-4, 4, 500)
    y = np.linspace(.03, 4, 500)
    ax.plot(x, base**x, color=AZUL, label=f"f(x) = {nombre}")
    ax.plot(y, np.log(y)/np.log(base), color=ROJO, label=f"inversa: {inversa}")
    ax.plot(x, x, "--", color=GRIS, lw=1.2, label="y = x")
    ax.set(xlim=(-4, 4), ylim=(-4, 4), aspect="equal", xlabel="x")
    ax.axhline(0, color="#111827", lw=.8)
    ax.axvline(0, color="#111827", lw=.8)
    ax.legend(fontsize=9, loc="lower right" if base == 2 else "lower left")
guardar(fig, "4-8-exponenciales-inversas.png")

# 4.11
fig, ejes = plt.subplots(1, 3, figsize=(11, 3.8))
marcas = [-np.pi, -np.pi/2, 0, np.pi/2, np.pi]
for ax, f, p, q, nombre in ((ejes[0], np.sin, -np.pi/2, np.pi/2, "sin(x)"), (ejes[1], np.cos, 0, np.pi, "cos(x)"),
                            (ejes[2], np.tan, -np.pi/2, np.pi/2, "tan(x)")):
    tan = f is np.tan
    tramos = [(-np.pi, -np.pi/2), (-np.pi/2, np.pi/2), (np.pi/2, np.pi)] if tan else [(-np.pi, np.pi)]
    for r, s in tramos:
        x = np.linspace(r + 1e-3, s - 1e-3, 600)
        ax.plot(x, f(x), color="#9ca3af", lw=1.5)
    x = np.linspace(p + (1e-3 if tan else 0), q - (1e-3 if tan else 0), 600)
    ax.plot(x, f(x), color=AZUL, lw=2.8, label="tramo elegido")
    if tan:
        ax.axvline(p, color=ROJO, ls="--", lw=1.2)
        ax.axvline(q, color=ROJO, ls="--", lw=1.2, label="asíntota vertical")
    else:
        ax.plot([p, q], [f(p), f(q)], "o", color=AZUL, ms=6)
    ax.set(xlim=(-np.pi, np.pi), ylim=(-5, 5) if tan else (-1.7, 1.3), title=nombre, xlabel="x (radianes)")
    ax.set_xticks(marcas, ["−π", "−π/2", "0", "π/2", "π"])
    ax.legend(fontsize=8.5, loc="lower right")
guardar(fig, "4-11-trigonometricas.png")

# 4.12
fig, ax = plt.subplots(figsize=(8, 4.6))
x = np.linspace(0, 16, 400)
ax.plot(x, 500*.8**x, color=AZUL)
ax.plot([0, 3], [500, 256], "o", color=ROJO)
ax.annotate("M(0) = 500 mg", (0, 500), (.6, 498))
ax.annotate("M(3) = 256 mg", (3, 256), (3.5, 262))
ax.annotate("se acerca a 0, pero no llega", (14, 500*.8**14), (9.2, 110), color=GRIS,
            arrowprops={"arrowstyle": "-", "color": GRIS})
ax.set(xlim=(0, 16), ylim=(0, 540), xlabel="tiempo t (h)", ylabel="medicamento M (mg)")
guardar(fig, "4-12-medicamento.png")

# 4.13
fig, ax = plt.subplots(figsize=(8, 4.6))
x = np.linspace(0, 22, 400)
ax.plot(x, 2*1.155**x, color=AZUL)
ax.plot([0, 10, 20], [2*1.155**k for k in (0, 10, 20)], "o", color=ROJO)
ax.annotate("A(0) = 2 m²", (0, 2), (.4, 4.2))
ax.annotate("A(10) ≈ 8,5 m²", (10, 8.45), (5.6, 10.5))
ax.annotate("A(20) ≈ 35,7 m²", (20, 35.7), (14.6, 36.5))
ax.set_xticks(range(0, 23, 5))
ax.set(xlim=(0, 22), ylim=(0, 50), xlabel="tiempo t (min)", ylabel="área A (m²)")
guardar(fig, "4-13-tela.png")
