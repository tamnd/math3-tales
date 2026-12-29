"""The numbers of P1 1.7: the kettle sings at some time between eight and nine."""
from fractions import Fraction as F
from math import pi


def clock(p):
    """Minutes and seconds after eight, for a part p of the hour."""
    s = p * 3600
    return int(s // 60), float(s % 60)


assert F(1, 60) / 60 == F(1, 3600) and 30 * 52 // 60 == 26
assert F(20, 60) == F(1, 3)                                                        # Euclid, from 8.05 to 8.25


def piece(n):
    """The part of the strip that belongs to key n, when they lie side by side from eight on."""
    return 1 - F(1, n), 1 - F(1, n + 1)


assert [clock(piece(n)[1]) for n in range(1, 6)] == [(30, 0), (40, 0), (45, 0), (48, 0), (50, 0)]
assert clock(piece(12)[0]) == (55, 0) and [round(v, 2) for v in clock(piece(12)[1])] == [55, 23.08]
assert piece(12)[1] - piece(12)[0] == F(1, 156) and piece(12)[0] < F(55 * 60 + 14, 3600) < piece(12)[1]
assert clock(piece(60)[0]) == (59, 0)                                              # the last minute is for key 60 and all others
a, b = (3600 * (1 - p) for p in piece(412))
assert 8.71 < b < a < 8.74 and round(float(a - b), 3) == .021                      # Room 412 has a fiftieth of a second

# puzzles
assert F(5 + 10, 60) == F(1, 4) and piece(5)[1] - piece(5)[0] == F(1, 30) == F(2, 60)
assert F(9, 10)**3 == F(729, 1000) and F(9, 10)**100 < F(1, 10000)

# the card of the needle
assert F(2 * 25 * 3408, 30 * 1808) == F(355, 113) and abs(355 / 113 - pi) < 3e-7
assert sorted(round(2 * 2.5 * 3408 / (3 * h), 3) for h in (1807, 1809)) == [3.14, 3.143]
print('P1 1.7: all numbers agree')
