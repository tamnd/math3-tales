"""The numbers of P1 1.8: one nail from each family, and the pushes that fill the corridor."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, sqrt


def families(n, step):
    """The families of a ring with n spots, when one may only push by multiples of step."""
    return sorted({tuple(sorted((s + step * k) % n for k in range(n))) for s in range(step)}) if n % step == 0 else None


def tiles(nails, n, step):
    """True if the pushes of the nails lie on each spot of the ring exactly once."""
    return sorted((v + step * k) % n for v in nails for k in range(n // step)) == list(range(n))


def fam(n, step):
    return [sorted(set(f)) for f in families(n, step)]


# every choice of one nail from each family fills the ring once, and no other set of spots does
for n, step in ((12, 3), (12, 2), (12, 1), (12, 4)):
    fs = fam(n, step)
    good = {tuple(sorted(c)) for c in product(*fs)}
    assert len(fs) == step and all(len(f) == n // step for f in fs) and all(tiles(c, n, step) for c in good)
    every = [tuple(i for i in range(n) if m >> i & 1) for m in range(1 << n)]
    assert {c for c in every if tiles(c, n, step)} == good
assert F(3, 12) == F(1, 4) and F(2, 12) == F(1, 6)                                # the clock, and the version on paper

# the cat: quarters of the round, and two fifths
assert sorted({F(k, 4) % 1 for k in range(9)}) == [0, F(1, 4), F(1, 2), F(3, 4)]
assert [F(2 * k, 5) % 1 for k in range(6)] == [0, F(2, 5), F(4, 5), F(1, 5), F(3, 5), 0]

# no weight fits
assert 1_000_000 * F(1, 1_000_000) == 1 < 1_000_001 * F(1, 1_000_000) and 4 * F(1, 4) == 1 < 5 * F(1, 4)

# pairs of the second puzzle: the way is a half; the other two ways contain the root of two
assert F(7, 10) - F(2, 10) == F(1, 2) and abs((2 - sqrt(2)) - (sqrt(2) - 1) - (3 - 2 * sqrt(2))) < 1e-12
assert all(isqrt(2 * q * q)**2 != 2 * q * q for q in range(1, 5000))

assert 19 * 52 == 988                                                              # the Sundays of the officer

# the third picture: five nails that differ by no small fraction, and pushes that never meet
NAILS = [(sqrt(k) * m) % 1 for k, m in ((2, 1), (3, 1), (5, 1), (7, 1), (11, 1))]
PUSHES = [F(0), F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(1, 5), F(2, 5)]
dots = sorted((v + float(r)) % 1 for v in NAILS for r in PUSHES)
assert min(b - a for a, b in zip(dots, dots[1:], strict=False)) > 1e-3
if __name__ == '__main__': print('P1 1.8: all numbers agree', len(dots), 'dots')
