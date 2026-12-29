"""Every number of N1 2.4 that a reader can check. Two boats swing round 8 and 14, and a rope hangs between them."""
from fractions import Fraction as F


def mail(n):
    """The mail boat goes to 8."""
    return 8 + F(4, n) * (-1) ** n


def barge(n):
    """The barge goes to 14, and she swings the other way."""
    return 14 - F(6, n) * (-1) ** n


def gap(n):
    return barge(n) - mail(n)


assert [round(float(mail(n)), 2) for n in range(1, 7)] == [4, 10, 6.67, 9, 7.2, 8.67]
assert [round(float(barge(n)), 2) for n in range(1, 7)] == [20, 11, 16, 12.5, 15.2, 13]
assert [round(float(gap(n)), 2) for n in range(1, 7)] == [16, 1, 9.33, 3.5, 8, 4.33]
assert all(gap(n) == 6 - F(10, n) * (-1) ** n for n in range(1, 400))


def first(row, place, near, last=20000):
    """The first index from which on the row is nearer than that (the errors of all rows here shrink)."""
    return next(n for n in range(1, last) if abs(row(n) - place) < near)


assert first(mail, 8, F(1, 2)) == 9 and first(barge, 14, F(1, 2)) == 13 and first(gap, 6, 1) == 11      # one metre for the rope
assert first(mail, 8, F(1, 4)) == 17 and first(barge, 14, F(1, 4)) == 25                                 # half a metre
seed = F(1, 1024)
assert first(mail, 8, seed / 2) == 8193 and first(barge, 14, seed / 2) == 12289
assert F(4, 11) < F(4, 10) and F(6, 11) < F(6, 10) and first(mail, 8, F(4, 10)) == first(barge, 14, F(6, 10)) == 11   # the best share in the play
assert 4000 / 10 == 400 and 21 + 20 == 41

assert round(float(gap(33)), 1) == 6.3                                       # the tarpaulin at rope 33
assert round(6.3 * 4.2, 2) == 26.46 and round(26.46 - 6 * 4, 2) == 2.46 and round(.3 * .2, 2) == .06
assert round(6.3 * .2, 2) == 1.26 and round(4 * .3, 2) == 1.2 and round(1.26 + 1.2, 2) == 2.46
for a, b, p, q in ((2.3, 1.7, 2, 1.5), (6.3, 4.2, 6, 4)):
    assert abs((a * b - p * q) - (a * (b - q) + q * (a - p))) < 1e-12

swing = [(8 - 2 * (-1) ** (n + 1), 14 - 2 * (-1) ** (n + 1)) for n in range(1, 9)]   # the furrows that swing together
assert swing[:4] == [(6, 12), (10, 16), (6, 12), (10, 16)] and all(q - p == 6 for p, q in swing)


def left(n):
    return 5 + F(3, n)


def right(n):
    return 9 - F(2, n)


assert first(left, 5, F(1, 20)) == 61 and first(right, 9, F(1, 20)) == 41 and first(lambda n: right(n) - left(n), 4, F(1, 10)) == 51
quot = [F(2 * n * n + n, n * n + 3) for n in (10, 100, 1000)]                # puzzle 2
assert round(float(quot[0]), 3) == 2.039 and round(float(quot[1]), 4) == 2.0094 and round(float(quot[2]), 5) == 2.00099
assert all(F(2 * n * n + n, n * n + 3) == (2 + F(1, n)) / (1 + F(3, n * n)) for n in range(1, 50))
