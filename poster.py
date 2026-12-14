"""Print-ready 50 x 70 cm posters from zeta_grid.py and prime_spirals.py.

Usage:
    python poster.py zeta              -> poster_zeta.pdf
    python poster.py primes            -> poster_primes.pdf
    python poster.py zeta --preview    -> poster_zeta_preview.png (small, quick)

The text printed on the poster is Hungarian on purpose (it is a gift);
everything else here is English.
"""
import os
import sys

import matplotlib
from matplotlib import font_manager
from matplotlib.patches import Rectangle

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import prime_spirals  # noqa: E402
import zeta_grid  # noqa: E402

# --- Things you may want to change ----------------------------------------
DEDICATION = "Édesapának, 2026 karácsonyán"
CREDIT = "3Blue1Brown videója nyomán"
CODE_URL = "https://github.com/benedekpasztor/riemann-poster"   # the QR code points here
CODE_LABEL = "a kép kódja"

# --- Page ------------------------------------------------------------------
CM = 1 / 2.54
WIDTH, HEIGHT = 50 * CM, 70 * CM
BLACK, SOFT, WHITE = "#000000", "#a9b4c2", "#ffffff"

GEORGIA = "/System/Library/Fonts/Supplemental/Georgia.ttf"
GEORGIA_ITALIC = "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"


def font(path, fallback):
    """Georgia when this machine has it, otherwise matplotlib's DejaVu."""
    if os.path.exists(path):
        return font_manager.FontProperties(fname=path)
    return font_manager.FontProperties(family=fallback)


SERIF = font(GEORGIA, "DejaVu Serif")
ITALIC = font(GEORGIA_ITALIC, "DejaVu Serif")


def title(fig, main, formula, caption_lines):
    fig.text(0.5, 0.947, main, ha="center", va="center", color=WHITE,
             fontproperties=SERIF, fontsize=64)
    fig.text(0.5, 0.893, formula, ha="center", va="center", color=WHITE, fontsize=44)
    for i, line in enumerate(caption_lines):
        fig.text(0.5, 0.180 - i * 0.017, line, ha="center", va="center",
                 color=SOFT, fontproperties=ITALIC, fontsize=19)


def qr_code(fig, x, y, size):
    """A vector QR code linking to the source; a dashed placeholder until CODE_URL is set."""
    ax = fig.add_axes([x, y, size * HEIGHT / WIDTH, size])
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(-0.02, 1.02)
    ax.axis("off")
    if not CODE_URL:
        ax.add_patch(Rectangle((0, 0), 1, 1, fill=False, ec=SOFT, ls="--", lw=1.2))
        ax.text(0.5, 0.5, "QR", ha="center", va="center", color=SOFT, fontsize=22)
        return
    import segno
    matrix = segno.make(CODE_URL, error="m").matrix
    n = len(matrix) + 2                                   # one-module quiet border
    ax.add_patch(Rectangle((0, 0), 1, 1, color=WHITE, lw=0))
    for row, bits in enumerate(matrix):
        for col, bit in enumerate(bits):
            if bit:
                # A slight overlap hides hairline seams between modules in print.
                ax.add_patch(Rectangle(((col + 1) / n, 1 - (row + 2) / n),
                                       1.05 / n, 1.05 / n, color=BLACK, lw=0))


def footer(fig):
    fig.text(0.07, 0.055, DEDICATION, color=WHITE, fontproperties=ITALIC,
             fontsize=26, va="center")
    fig.text(0.07, 0.033, CREDIT, color=SOFT, fontproperties=ITALIC,
             fontsize=15, va="center")
    size = 0.05                                           # 3.5 cm on the page
    qr_code(fig, 0.93 - size * HEIGHT / WIDTH, 0.022, size)
    fig.text(0.93 - size * HEIGHT / WIDTH - 0.012, 0.047, CODE_LABEL, ha="right",
             va="center", color=SOFT, fontproperties=ITALIC, fontsize=15)


def zeta_poster(fig):
    title(fig, "A Riemann-féle zéta-függvény",
          r"$\zeta(s) \;=\; \sum_{n=1}^{\infty} \frac{1}{n^{s}}$",
          ["A komplex sík minden színes egyenese, ahogy a ζ elhajlítja.",
           "Az arany görbe a kritikus egyenes, Re s = ½: valahányszor átmegy az origón,",
           "ott egy gyök van. A sejtés szerint minden nem triviális gyök ezen fekszik."])
    ax = fig.add_axes([0.07, 0.215, 0.86, 0.86 * WIDTH / HEIGHT])
    zeta_grid.draw(ax)


def primes_poster(fig):
    title(fig, "A prímek spirálja",
          r"$p \;\mapsto\; (\,r = p,\;\; \varphi = p\,)$",
          ["Minden p prím a p sugarú, p radián szögű pont. 44 spirálkar rajzolódik ki,",
           "mert 44 radián majdnem pontosan 7 teljes kör. Messzebbről nézve a karok",
           "710 egyenes sugárrá válnak: 710 ≈ 113 · 2π, ugyanezért jó közelítés a 355/113 ≈ π."])
    big = fig.add_axes([0.13, 0.305, 0.74, 0.74 * WIDTH / HEIGHT])
    prime_spirals.galaxy(big, n=20000, dot=9)
    small = fig.add_axes([0.74, 0.205, 0.19, 0.19 * WIDTH / HEIGHT])
    prime_spirals.rays(small, n=400000, dot=0.35)
    fig.text(0.735, 0.235, "távolról:\n710 sugár", ha="right", va="center",
             color=SOFT, fontproperties=ITALIC, fontsize=16)


POSTERS = {"zeta": zeta_poster, "primes": primes_poster}


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "zeta"
    preview = "--preview" in sys.argv
    plt.rcParams["pdf.fonttype"] = 42          # embed real TrueType fonts
    plt.rcParams["mathtext.fontset"] = "cm"
    fig = plt.figure(figsize=(WIDTH, HEIGHT), facecolor=BLACK)
    POSTERS[name](fig)
    footer(fig)
    if preview:
        fig.savefig(f"poster_{name}_preview.png", dpi=40, facecolor=BLACK)
    else:
        fig.savefig(f"poster_{name}.pdf", facecolor=BLACK)


if __name__ == "__main__":
    main()
