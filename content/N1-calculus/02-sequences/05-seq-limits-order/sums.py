"""Every number of N1 2.5 that a reader can check. Two lanterns go to 20, and a dark boat goes between them."""
from fractions import Fraction as F
from math import pi, sin, sqrt


def left(n):
    """The barge of the long sailor."""
    return 20 - F(12, n)


def right(n):
    """The rowing boat of the short sailor."""
    return 20 + F(9, n)


assert [float(left(n)) for n in range(1, 7)] == [8, 14, 16, 17, 17.6, 18]
assert [float(right(n)) for n in range(1, 7)] == [29, 24.5, 23, 22.25, 21.8, 21.5]
seen = [26, 15, 22.5, 17.5]                                                  # the mail boat, while her lamp burned
assert all(left(n) < m < right(n) for n, m in enumerate(seen, 1))
assert all(left(n) < 20 < right(n) for n in range(1, 1000))
assert next(n for n in range(1, 99) if 20 - left(n) < F(1, 2)) == 25 and next(n for n in range(1, 99) if right(n) - 20 < F(1, 2)) == 19
assert (4 - 3) / 2 == .5 and 20 - 2 == 18 and 20 + 2 == 22                    # a boat of three metres in a gap of four
assert float(left(60)) == 19.8 and float(right(60)) == 20.15
assert 20 - 8 == 12 and 12 * 2 == 24                                         # twelve metres of cranking, two minutes for each
assert (60 - 25) == 35                                                       # one rope in a minute: rope 25 is 35 minutes before the beam
for n in range(1, 500):                                                      # puzzle 1
    a = F(n + (-1) ** n, n + 1)
    assert F(n - 1, n + 1) <= a <= 1
assert F(10 + 1, 11) == 1 and round(9 / 11, 3) == .818 and F(9 - 1, 10) == F(4, 5)
assert all(abs(sin(n) / n) <= 1 / n for n in range(1, 500))
assert 265 / 153 < sqrt(3) < 1351 / 780                                      # the card about Archimedes
assert 3 + 10 / 71 < pi < 3 + 1 / 7 and 6 * 2 ** 4 == 96
assert round(3 + 10 / 71, 4) == 3.1408 and round(3 + 1 / 7, 4) == 3.1429
