"""The numbers of P1 1.6: one pound of sand on endlessly many keys."""
from fractions import Fraction as F
from itertools import accumulate
from math import log

# all alike: a hundredth on each of 101 keys is too much, and a thousandth on each of 1000 keys is all
assert 101 * F(1, 100) > 1 and 1000 * F(1, 1000) == 1

# halves
half = [F(1, 2**n) for n in range(1, 60)]
assert all(1 - s == h for s, h in zip(accumulate(half), half, strict=True))              # what is left in the jar
assert 2**20 == 1048576 and len(str(2**412)) == 125

# a half, a third, a quarter: the chain breaks at the third key
assert F(1, 2) + F(1, 3) < 1 < F(1, 2) + F(1, 3) + F(1, 4) == F(13, 12)


def key(n):
    """The weight of key n in the list of Alice."""
    return F(1, n) - F(1, n + 1)


assert [key(n) for n in range(1, 6)] == [F(1, 2), F(1, 6), F(1, 12), F(1, 20), F(1, 30)]
assert all(key(n) == F(1, n * (n + 1)) for n in range(1, 500))
assert all(1 - s == F(1, n + 1) for n, s in enumerate(accumulate(key(n) for n in range(1, 500)), 1))
assert key(20) == F(1, 420) and key(412) == F(1, 170156) and round(170156 / 365.25) == 466
assert 70214 * 70215 == 4930076010
assert sum(key(n) for n in range(1, 10)) == F(9, 10)                                     # so one tenth is for key 10 and more
assert abs(float(sum(key(n) for n in range(1, 4001, 2))) - log(2)) < 3e-4 and round(log(2), 3) == .693

# the play: 1/(n(n+1)(n+2)) needs 4, thirds need 2, 1/(n(n+1)) needs 1
assert abs(4 * sum(F(1, n * (n + 1) * (n + 2)) for n in range(1, 300)) - 1) < F(1, 40000)
assert abs(float(2 * sum(F(1, 3**n) for n in range(1, 40))) - 1) < 1e-12
assert abs(float(3 * sum(F(1, 4**n) for n in range(1, 40))) - 1) < 1e-12

# puzzles
assert sum(F(1, 8**k) for k in range(1, 40)) < F(1, 7) < sum(F(1, 8**k) for k in range(1, 40)) + F(1, 8**39)
assert F(2, 3) / (1 - F(1, 3)) == 1
assert 1 - F(1, 100) == F(99, 100) and 1 - F(1, 2**6) < F(99, 100) < 1 - F(1, 2**7)
assert round(log(2) / log(10), 3) == .301 and round(1 - log(9) / log(10), 3) == .046
print('P1 1.6: all numbers agree')
