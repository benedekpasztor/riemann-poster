# Riemann poster

Two 50 x 70 cm posters, both after 3Blue1Brown videos:

- `zeta_grid.py`: the Riemann zeta function bending a grid of the complex plane.
  The highlighted curve is the critical line Re s = 1/2.
- `prime_spirals.py`: primes plotted at polar coordinates (p, p), which shows
  44 spiral arms that turn into 710 rays further out.

```
pip install -r requirements.txt
python zeta_grid.py           # zeta_grid.png
python prime_spirals.py       # prime_spirals.png
python poster.py zeta         # poster_zeta.pdf
python poster.py primes       # poster_primes.pdf
```

All values are computed: zeta with mpmath, primes with a sieve.
