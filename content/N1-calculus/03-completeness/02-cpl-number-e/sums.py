"""Every number of N1 3.2 that a reader can check. At bell n lock two stands at (1 + 1/n)^n, and one part more gives (1 + 1/n)^(n+1)."""
from fractions import Fraction as F
from math import e, sqrt


def lock(n):
    return (1 + F(1, n)) ** n


def more(n):
    return (1 + F(1, n)) ** (n + 1)


def bell(day, hour):
    """The number of the bell. Bell 1 is on Saturday at noon, and that is day 0."""
    return 24 * day + hour - 12 + 1


SILL = F(11, 4)
assert bell(2, 9) == 46 and bell(2, 10) == 47 and bell(2, 5) == 42           # Monday at nine, at ten and at five in the morning
assert bell(7, 7) == 164 and bell(7, 8) - bell(2, 9) == 119                  # Saturday at seven, and the hours that are left on Monday
rows = {1: (2, 4), 2: (2.25, 3.375), 3: (2.370, 3.160), 4: (2.441, 3.052), 12: (2.613, 2.831)}
assert all((round(float(lock(n)), 3), round(float(more(n)), 3)) == r for n, r in rows.items())
late = {42: (2.6866, 2.7506), 45: (2.6887, 2.7484), 46: (2.6893, 2.7478), 47: (2.6899, 2.7471)}
assert all((round(float(lock(n)), 4), round(float(more(n)), 4)) == r for n, r in late.items())
assert more(42) > SILL > more(43)                                            # the last bell at which one part more was enough
assert .00055 < lock(46) - lock(45) < .00065 and 7 < 119 * .06 < 7.2 and .06 < SILL - lock(46) < .061
assert .0022 < SILL - more(46) < .0023 and .058 < more(46) - lock(46) < .06  # two millimetres are missing after a step of nearly six centimetres
assert round(float(lock(6) - lock(5)), 2) == .03 and .008 < lock(12) - lock(11) < .01
assert F(4, 3) * 1 < F(7, 6) ** 2 and round(49 / 36, 2) == 1.36 and F(1, 3) / 2 == F(1, 6)           # the fair sharing
for n in range(1, 200):
    assert lock(n) < lock(n + 1) < more(n + 1) < more(n) and more(n) - lock(n) == lock(n) / n
    assert n * (1 + F(1, n)) + 1 == n + 2 == (n + 1) * (1 + F(1, n + 1))     # the same sum, shared by n + 1
    assert 1 / more(n) == (1 - F(1, n + 1)) ** (n + 1)
    assert n < 6 or more(n) - lock(n) < F(3, n)
x = more(47)                                                                 # 48 parts out of the pipe, and one metre is left
for _ in range(48):
    x -= x / 48
assert x == 1
assert (round((1 + 1 / 1000) ** 1000, 4), round((1 + 1 / 1000) ** 1001, 4)) == (2.7169, 2.7196)
assert round((1 + 1 / 164) ** 164, 4) == 2.7100 and (1 + 1 / 163) ** 163 < 2.71 < (1 + 1 / 164) ** 164
assert round(2.75 - 2.71, 2) == 40 * .001                                    # forty crates, one millimetre each
assert lock(2) == F(9, 4) and lock(3) == F(64, 27) and more(3) == F(256, 81) and more(2) == F(27, 8)
assert lock(2) < lock(3) < more(3) < more(2)
assert all((1 + F(1, 2 * n)) ** (2 * n) == lock(2 * n) for n in range(1, 30)) and round(sqrt(e), 4) == 1.6487
assert 3 / 30000 <= 1e-4 and 30000 / (24 * 365) > 3
assert round(e, 5) == 2.71828
