"""Genera los graficos de la unidad 3. Uso: python graficos_u3.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SALIDA = Path(__file__).resolve().parent.parent / "unidad-3" / "img"
AZUL, ROJO, GRIS = "#1d4ed8", "#c2410c", "#6b7280"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.grid": True, "grid.color": "#e5e7eb",
                     "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white",
                     "axes.formatter.use_locale": False})


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / nombre, dpi=160)
    plt.close(fig)


def recta(ax, y, xs, etiqueta):
    ax.axhline(y, color=ROJO, ls="--", lw=1.3, label=etiqueta)
    ax.plot(xs, [y]*len(xs), "o", color=ROJO, ms=5, zorder=5)
    ax.legend(loc="best", fontsize=9)


# 3.1
fig, ejes = plt.subplots(2, 2, figsize=(9, 7))
a, b, c, d = ejes.flat
x = np.linspace(-2, 2, 400)
a.plot(x, x**5 + 4*x + 1, color=AZUL)
recta(a, 10, [np.real([r for r in np.roots([1, 0, 0, 0, 4, -9]) if abs(r.imag) < 1e-9][0])], "un solo corte")
a.set_title("a) Inyectiva")
x = np.linspace(-6.7, 6.7, 600)
b.plot(x, x**5/4 - 10*x**3 + 4*x + 1, color=AZUL)
recta(b, 1, sorted(np.real(np.roots([.25, 0, -10, 0, 4, 0]))), "y = 1: cinco cortes")
b.set_title("b) No inyectiva")
x = np.linspace(-1.6, 1.3, 400)
c.plot(x, (3*x**4 + 2*x**3 + 6)/(x - 7), color=AZUL)
r = np.real([z for z in np.roots([21, 14, 0, 6]) if abs(z.imag) < 1e-9][0])
recta(c, -6/7, [r, 0], "y = −6/7: dos cortes")
c.set_title("c) No inyectiva (detalle cerca de x = 0)")
d.plot([-1, 2], [5, 5], color=AZUL)
x = np.linspace(2, 5, 200)
d.plot(x, x**2 - 6*x + 10, color=AZUL)
d.plot([5, 6.5], [5, 11], color=AZUL)
d.plot(2, 5, "o", color=AZUL)
d.plot(2, 2, "o", mfc="white", mec=AZUL)
d.plot(5, 5, "o", color=AZUL)
d.plot([0, 1], [5, 5], "o", color=ROJO, zorder=5, label="f(0) = f(1) = 5")
d.legend(fontsize=9)
d.set_title("d) No inyectiva")
for e in ejes.flat:
    e.set_xlabel("x")
    e.set_ylabel("f(x)")
guardar(fig, "3-1-inyectividad-grafica.png")

# 3.2
fig, e = plt.subplots(figsize=(5, 5))
x = np.linspace(0, 3, 300)
e.plot(x, x**2, color=AZUL, label="f₁(x) = x²")
e.plot(x, np.sqrt(x), color=ROJO, label="f₆(x) = √x")
e.plot(x, x, color=GRIS, ls="--", label="y = x")
e.set(xlim=(0, 3), ylim=(0, 3), aspect="equal", xlabel="x", ylabel="y", title="Una función y su inversa son simétricas")
e.legend()
guardar(fig, "3-2-simetria-inversa.png")

# 3.8
fig, e = plt.subplots(figsize=(7.5, 4.6))
t0 = 2 + np.sqrt(4.3)
h = lambda t: -5*t**2 + 20*t + 1.5
t = np.linspace(0, t0, 300)
e.plot(t, h(t), color=AZUL, label="h(t) mientras está en el aire")
t = np.linspace(t0, 5, 100)
e.plot(t, h(t), color=GRIS, ls=":", label="sin sentido físico (h < 0)")
e.axhline(0, color="black", lw=1)
e.plot([0, 4], [1.5, 1.5], "o--", color=ROJO, lw=1, label="h(0) = h(4) = 1,5")
e.plot(2, 21.5, "o", color=AZUL)
e.annotate("altura máxima\n(2; 21,5)", (2, 21.5), (1.45, 10), arrowprops={"arrowstyle": "-", "color": GRIS})
e.plot(t0, 0, "s", color="black")
e.annotate("toca el suelo\nt ≈ 4,07 s", (t0, 0), (2.75, -13), arrowprops={"arrowstyle": "-", "color": GRIS})
e.set(xlabel="tiempo t (s)", ylabel="altura h (m)", xlim=(0, 5))
e.legend(loc="lower left", fontsize=9)
guardar(fig, "3-8-pelota.png")

# 3.9
fig, e = plt.subplots(figsize=(7.5, 4.3))
t = np.linspace(0, 100, 300)
e.plot(t, (10 - .1*t)*(8 - .05*t)*(6 - .02*t), color=AZUL)
for a_, b_, s, dx in [(0, 480, "v(0) = 480", 4), (50, 137.5, "v(50) = 137,5", 3), (100, 0, "v(100) = 0", -14)]:
    e.plot(a_, b_, "o", color=ROJO)
    e.text(a_ + dx, b_ + (45 if a_ == 100 else 16), s)
e.set(xlabel="tiempo t (h)", ylabel="volumen v (cm³)", xlim=(0, 102), ylim=(0, 520))
guardar(fig, "3-9-volumen-caja.png")
