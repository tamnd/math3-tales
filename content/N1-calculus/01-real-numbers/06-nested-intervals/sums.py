"""Every number of N1 1.6 that a reader can check. The first box goes from one length to two, and that is 100 metres."""
from fractions import Fraction as F
from math import ceil, sqrt


def boxes(x, n, a=F(1), b=F(2)):
    """The first n boxes of the husband for the square root of x."""
    out = [(a, b)]
    while len(out) < n:
        m = (a + b) / 2
        a, b = (m, b) if m * m < x else (a, m)
        out.append((a, b))
    return out


eight = boxes(2, 8)
assert eight[:4] == [(1, 2), (1, F(3, 2)), (F(5, 4), F(3, 2)), (F(11, 8), F(3, 2))]
assert eight[4:] == [(F(11, 8), F(23, 16)), (F(45, 32), F(23, 16)), (F(45, 32), F(91, 64)), (F(181, 128), F(91, 64))]
assert all(a * a < 2 <= b * b for a, b in eight) and [16 / 2 ** k for k in range(8)][5:] == [.5, .25, .125]  # centimetres
assert 9.7 < 10000 / 2 ** 10 < 9.8 and 100000 / 2 ** 17 < 1 < 100000 / 2 ** 16   # the 10th and the 17th halving
assert 100 / 2 ** 40 < 1e-10 < 100 / 2 ** 39                                     # an atom is about 1e-10 metres
many = boxes(2, 60)
assert max(a for a, b in many) < min(b for a, b in many)                         # no left board gets past a right one
assert all(p[0] <= q[0] and q[1] <= p[1] and q[1] - q[0] == (p[1] - p[0]) / 2 for p, q in zip(many, many[1:], strict=False))
for x in (F(1, 1000), F(1, 10 ** 6), F(3, 7), F(9, 10)):                         # the boxes of Oliver, (0, 1/n)
    n = ceil(1 / x)
    assert not x < F(1, n) and (n == 1 or x < F(1, n - 1))
for k in range(1, 30):                                                           # nines
    assert 1 - F(1, 10 ** k) == F(10 ** k - 1, 10 ** k) <= 1
assert 29.7 / 2 ** 5 < 1 and 2.2 < 297 / 2 ** 7 < 2.4                            # the strip of paper
assert 2 ** 10 == 1024 > 1000 > 2 ** 9 == 512                                    # puzzle 1
assert boxes(3, 4) == [(1, 2), (F(3, 2), 2), (F(3, 2), F(7, 4)), (F(13, 8), F(7, 4))]                # puzzle 3
assert F(7, 4) ** 2 == F(49, 16) > 3 and F(13, 8) ** 2 == F(169, 64) < 3
clay = 1 + F(24, 60) + F(51, 3600) + F(10, 216000)                               # the first card
assert round(float(clay), 8) == 1.41421296 and 0 < sqrt(2) - clay < 1e-6
assert 675 // 2 == 337
