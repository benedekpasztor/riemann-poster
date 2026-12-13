"""Prime numbers in polar coordinates.

After 3Blue1Brown's "Why do prime numbers make these spirals?".
Every prime p becomes the point with radius p and angle p (in radians).

Up close the primes curl into 44 spiral arms, because 44 radians is
almost exactly 7 full turns (44 / 2pi = 7.0028...). Zoom far out and the
arms straighten into rays: 710 radians is almost exactly 113 full turns,
the same coincidence that makes 355/113 such a good approximation of pi.
Apart from 2 and 11, primes only sit on arms whose residue mod 44 is coprime to 44
(Dirichlet's theorem says each of those contains infinitely many).

Run it on its own to get prime_spirals.png:  python prime_spirals.py
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

BLACK = "#000000"
ARMS = 44

# A bright cyclic palette, so neighbouring arms get different colours.
PALETTE = LinearSegmentedColormap.from_list("arms", [
    "#58c4dd", "#83c167", "#f7e463", "#f0a35e", "#f08aa0", "#b189e0", "#58c4dd",
])


def primes_up_to(n):
    """Sieve of Eratosthenes."""
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[:2] = False
    for k in range(2, int(n ** 0.5) + 1):
        if is_prime[k]:
            is_prime[k * k::k] = False
    return np.nonzero(is_prime)[0]


def polar(p):
    """(radius p, angle p) -> Cartesian coordinates."""
    return p * np.cos(p), p * np.sin(p)


def arm_colour(p):
    """Colour each prime by the spiral arm it sits on (its residue mod 44)."""
    return PALETTE((p % ARMS) / ARMS)


def galaxy(ax, n=20000, dot=4.0):
    """The 44-armed spiral: primes below n."""
    p = primes_up_to(n)
    x, y = polar(p)
    ax.scatter(x, y, s=dot, c=arm_colour(p), linewidths=0)
    _frame(ax, n)


def rays(ax, n=400000, dot=0.25):
    """Further out the arms become 710 straight rays."""
    p = primes_up_to(n)
    x, y = polar(p)
    ax.scatter(x, y, s=dot, c=arm_colour(p), linewidths=0)
    _frame(ax, n)


def _frame(ax, n):
    ax.set_facecolor(BLACK)
    ax.set_xlim(-n * 1.02, n * 1.02)
    ax.set_ylim(-n * 1.02, n * 1.02)
    ax.set_aspect("equal")
    ax.axis("off")


if __name__ == "__main__":
    fig, (left, right) = plt.subplots(1, 2, figsize=(20, 10), facecolor=BLACK)
    galaxy(left)
    rays(right)
    fig.savefig("prime_spirals.png", dpi=150, facecolor=BLACK, bbox_inches="tight")
