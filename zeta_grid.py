"""The Riemann zeta function as a deformation of the complex plane.

After 3Blue1Brown's "Visualizing the Riemann zeta function and analytic
continuation". A grid of straight lines in the s-plane is pushed through
zeta(s). Every line keeps its colour, so you can follow where it ends up:
blue lines come from the analytic continuation (Re s < 1), yellow and pink
ones from the half-plane where the series sum 1/n^s converges.

The gold curve is the critical line Re s = 1/2. Every time it passes
through the origin there is a non-trivial zero. The Riemann hypothesis
says that all of them lie on this line.

Run it on its own to get zeta_grid.png:  python zeta_grid.py
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap
from mpmath import zeta

SIGMA_MIN, SIGMA_MAX = -4.0, 8.0   # real parts of the input grid
T_MAX = 4.0                        # imaginary parts run from -T_MAX to T_MAX
STEP = 0.1                         # spacing of the input grid
SAMPLES = 1200                     # points along each grid line
VIEW = (-4.0, 6.0, -5.0, 5.0)      # output window: x_min, x_max, y_min, y_max
CRITICAL_T = 33.0                  # follow the critical line up to the 5th zero

BLACK, TEAL, AXIS, GOLD = "#000000", "#1c6e7d", "#bdbdbd", "#ffab2e"


def _at(sigma):
    """Position of a real part on the colour scale (0..1)."""
    return (sigma - SIGMA_MIN) / (SIGMA_MAX - SIGMA_MIN)


# Colour by real part: blue -> pale -> yellow at the pole s = 1 -> pink.
COLOURS = LinearSegmentedColormap.from_list("zeta", [
    (_at(-4), "#3b82c4"),
    (_at(0), "#c4d3f5"),
    (_at(1), "#f3e88f"),
    (_at(3), "#f08aa0"),
    (_at(8), "#fde6ec"),
])


def safe_zeta(points):
    """zeta at many points; NaN at the pole s = 1."""
    return np.array([np.nan if abs(p - 1) < 1e-9 else complex(zeta(complex(p)))
                     for p in points])


def segments(w):
    """Turn a curve into line segments, dropping points far outside the view."""
    x0, x1, y0, y1 = VIEW
    inside = (w.real > x0 - 1) & (w.real < x1 + 1) & (w.imag > y0 - 1) & (w.imag < y1 + 1)
    w = np.where(inside, w, np.nan)
    xy = np.column_stack([w.real, w.imag])
    return np.stack([xy[:-1], xy[1:]], axis=1)


def background(ax, labels=True):
    """The fixed teal coordinate grid with axis labels, as in the video."""
    x0, x1, y0, y1 = VIEW
    for x in range(int(x0), int(x1) + 1):
        ax.axvline(x, color=TEAL, lw=1.6, zorder=0)
    for y in range(int(y0), int(y1) + 1):
        ax.axhline(y, color=TEAL, lw=1.6, zorder=0)
    ax.axhline(0, color=AXIS, lw=1.6, zorder=0)
    ax.axvline(0, color=AXIS, lw=1.6, zorder=0)
    if not labels:
        return
    style = dict(color="white", fontsize=22, zorder=4)
    for x in range(int(x0) + 1, int(x1)):
        if x:
            ax.text(x, -0.12, f"${x}$", ha="center", va="top", **style)
    for y in range(int(y0) + 1, int(y1)):
        if y:
            name = {1: "i", -1: "-i"}.get(y, f"{y}i")
            ax.text(-0.12, y, f"${name}$", ha="right", va="center", **style)


def deformed_grid(ax, width=0.6):
    """Every grid line of the s-plane, after it went through zeta."""
    lines, colours = [], []
    t = np.linspace(-T_MAX, T_MAX, SAMPLES)
    for sigma in np.arange(SIGMA_MIN, SIGMA_MAX + 1e-9, STEP):      # vertical lines
        segs = segments(safe_zeta(sigma + 1j * t))
        lines.append(segs)
        colours += [COLOURS(_at(sigma))] * len(segs)
    s = np.linspace(SIGMA_MIN, SIGMA_MAX, SAMPLES)
    for height in np.arange(-T_MAX, T_MAX + 1e-9, STEP):            # horizontal lines
        segs = segments(safe_zeta(s + 1j * height))
        lines.append(segs)
        colours += list(COLOURS(_at((s[:-1] + s[1:]) / 2)))
    ax.add_collection(LineCollection(np.concatenate(lines), colors=colours,
                                     linewidths=width, zorder=2))


def critical_line(ax, width=2.0):
    """The image of Re s = 1/2: the curve of the Riemann hypothesis."""
    t = np.linspace(-CRITICAL_T, CRITICAL_T, 12000)
    w = safe_zeta(0.5 + 1j * t)
    ax.plot(w.real, w.imag, color=GOLD, lw=width, zorder=3)
    ax.plot(0, 0, "o", color="white", ms=7, zorder=4)


def draw(ax):
    plt.rcParams["mathtext.fontset"] = "cm"   # LaTeX-like digits, as in the video
    ax.set_facecolor(BLACK)
    background(ax)
    deformed_grid(ax)
    critical_line(ax)
    x0, x1, y0, y1 = VIEW
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    ax.axis("off")


if __name__ == "__main__":
    fig, ax = plt.subplots(figsize=(12, 12), facecolor=BLACK)
    draw(ax)
    fig.savefig("zeta_grid.png", dpi=150, facecolor=BLACK, bbox_inches="tight")
