"""Every number of N1 1.4 that a reader can check. The cat goes 1/400 of a length with each step."""
from fractions import Fraction as F
from math import ceil, floor, sqrt

STEP = F(25, 100)                                                                # one step in metres
assert 565 * STEP == F('141.25') and 566 * STEP == F('141.5') and 565 * .25 < 100 * sqrt(2) < 566 * .25
assert 280 * STEP == 70 and 284 * STEP == 71 and 285 * STEP == F('71.25')
left, right = F('71.10'), F('71.40')                                             # the patch of tar
assert [k for k in range(1000) if left < k * STEP < right] == [285] and STEP < right - left == F('0.3')
assert STEP / 100 == F(1, 400) and 270 * STEP < 70 and 120 * STEP == 30


def past(a, b):
    """The first n with n * a > b."""
    return floor(b / a) + 1


assert past(F('0.7'), F('4.5')) == 7 and 7 * F('0.7') == F('4.9')
assert past(F('0.003'), F(1)) == 334 and 334 * F('0.003') == F('1.002')
assert past(1 / 400, sqrt(2)) == 566 and F(566, 400) == F('1.415')
assert past(F('0.0007'), F(1)) == 1429 and round(1 / .0007, 2) == 1428.57        # puzzle 1
days = F(10) / F('0.001')                                                        # puzzle 2
assert days == 10000 and 27 * 366 < days < 28 * 365
assert 10 - 10 * (1 - F(1, 2 ** 50)) > 0


def prints(n, x, y):
    """The numbers m with x <= m/n <= y."""
    return range(ceil(x * n), floor(y * n) + 1)


x, y = F('0.71'), F('0.74')
assert F(1, 34) < y - x < F(1, 33) and floor(34 * x) + 1 == 25 and x < F(25, 34) < y and round(25 / 34, 3) == .735 and x < F(5, 7) < y
assert max(n for n in range(1, 3000) if not prints(n, x, y)) == 31               # the shortest step that jumps over
thin = F('1.4142'), F('1.4143')
assert min(n for n in range(1, 3000) if prints(n, *thin)) == 70 and list(prints(70, *thin)) == [99]
assert all(prints(n, *thin) for n in range(10000, 12000)) and (thin[1] - thin[0]) * 100 == F('0.01')
for n in range(1, 400):                                                          # the density proof on many patches
    for k in range(60):
        a = F(k * 37 % 200, 101); b = a + F(1, n) + F(1, 10 ** 6); m = floor(n * a) + 1
        assert a < F(m, n) < b
for n in range(15, 200):                                                         # puzzle 3, a cat with steps of sqrt(2)/n
    if sqrt(2) / n < .03: assert any(.71 < m * sqrt(2) / n < .74 for m in range(1, n))
