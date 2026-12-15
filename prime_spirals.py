"""Prime numbers in polar coordinates.

After 3Blue1Brown's "Why do prime numbers make these spirals?".
Every prime p becomes the point with radius p and angle p (in radians).
Nothing is moved, added or smoothed: each bright dot is a real prime at
its exact position, and the faint dust behind them is every integer n.

The integers curl into 44 spiral arms, because 44 radians is almost
exactly 7 full turns (44 / 2pi = 7.0028...): arm a holds the numbers
n = a (mod 44). Apart from 2 and 11, primes only sit on the 20 arms whose
residue is coprime to 44, so the other 24 arms stay dust only. Dirichlet's
theorem says each of the 20 holds infinitely many primes, and in the long
run they share them equally.

Further out the arms straighten into 710 rays, since 710 radians is almost
exactly 113 turns: the same coincidence that makes 355/113 so close to pi.

Run it on its own to get prime_spirals.png:  python prime_spirals.py
"""
from math import gcd

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

BLACK, DUST = "#000000", "#8fa3c0"
ARMS = 44
LIVING_ARMS = [a for a in range(ARMS) if gcd(a, ARMS) == 1]   # the 20 arms with primes

# Bright cyclic palette: the 20 prime-bearing arms get 20 evenly spaced hues.
PALETTE = LinearSegmentedColormap.from_list("arms", [
    "#58c4dd", "#7fd6a6", "#f7e463", "#f5a35c", "#f0789a", "#b58cf0", "#58c4dd",
])

# A soft glow: the same dot drawn several times, larger and fainter.
GLOW = [(14.0, 0.04), (6.0, 0.10), (2.5, 0.25), (1.0, 1.0)]


def primes_up_to(n):
    """Sieve of Eratosthenes."""
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[:2] = False
    for k in range(2, int(n ** 0.5) + 1):
        if is_prime[k]:
            is_prime[k * k::k] = False
    return np.nonzero(is_prime)[0]


def polar(n):
    """(radius n, angle n) -> Cartesian coordinates."""
    return n * np.cos(n), n * np.sin(n)


def arm_colour(p):
    """Colour of the arm a prime sits on; 2 and 11 (on dust arms) are white."""
    hue = {a: i / len(LIVING_ARMS) for i, a in enumerate(LIVING_ARMS)}
    return [PALETTE(hue[a]) if a in hue else (1, 1, 1, 1) for a in p % ARMS]


def galaxy(ax, n=15000, dot=6.0):
    """All integers below n as faint dust, the primes among them glowing."""
    ax.set_facecolor(BLACK)
    x, y = polar(np.arange(1, n + 1))
    ax.scatter(x, y, s=dot * 0.4, color=DUST, alpha=0.22, linewidths=0)

    p = primes_up_to(n)
    x, y = polar(p)
    colours = arm_colour(p)
    for scale, alpha in GLOW:
        ax.scatter(x, y, s=dot * scale, c=colours, alpha=alpha, linewidths=0)
    ax.scatter(x, y, s=dot * 0.25, color="white", alpha=0.8, linewidths=0)   # hot core

    edge = n * 1.03
    ax.set_xlim(-edge, edge)
    ax.set_ylim(-edge, edge)
    ax.set_aspect("equal")
    ax.axis("off")


if __name__ == "__main__":
    fig, ax = plt.subplots(figsize=(12, 12), facecolor=BLACK)
    galaxy(ax)
    fig.savefig("prime_spirals.png", dpi=150, facecolor=BLACK, bbox_inches="tight")
