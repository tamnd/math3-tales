"""Every number of N1 1.1 that a reader can check. One length of the rope is 100 metres."""
from fractions import Fraction as F
from math import isclose, sqrt

LENGTH, LANDING = 100, 100 * sqrt(2)


def miss(call):
    """Metres past the landing; a minus means too short."""
    return float(call) * LENGTH - LANDING


def recipe(call):
    a, b = call.numerator, call.denominator
    return F(a + 2 * b, a + b)


calls = [F(1)]
while len(calls) < 8:
    calls.append(recipe(calls[-1]))
assert calls == [F(1), F(3, 2), F(7, 5), F(17, 12), F(41, 29), F(99, 70), F(239, 169), F(577, 408)]

for i, q in enumerate(calls):                                   # always by one, and on the other side each time
    assert q.numerator ** 2 - 2 * q.denominator ** 2 == (-1) ** (i + 1)
    assert (miss(q) > 0) == (i % 2 == 1)
assert [(q.numerator ** 2, 2 * q.denominator ** 2) for q in calls[:6]] == [(1, 2), (9, 8), (49, 50), (289, 288), (1681, 1682), (9801, 9800)]

assert isclose(miss(F(7, 5)), -1.42, abs_tol=.005)              # a metre and a half before the landing
assert isclose(miss(F(17, 12)), .245, abs_tol=.001)             # the length of a shoe
assert isclose(miss(F(41, 29)), -.042, abs_tol=.0005)           # three fingers
assert isclose(miss(F(99, 70)), .0072, abs_tol=.0001)           # seven millimetres
assert isclose(miss(F(239, 169)), -.0012, abs_tol=.0001)        # one millimetre
assert isclose(miss(F(577, 408)), .0002, abs_tol=.00002)        # a fifth of a millimetre
assert not any(round(b * sqrt(2)) ** 2 == 2 * b * b for b in range(1, 20000))
assert 1 < F(355, 226) < 2 and F(355, 226).denominator == 226

path = [F(0)] + calls[:7]                                       # the bill: the zigzag out, and the rope home
out = sum(abs(float(q - p)) * LENGTH for p, q in zip(path, path[1:], strict=False))
assert int(out) == 162 and int(LANDING) == 141 and 162 + 141 == 303


def up(q):
    return (2 * q + 2) / (q + 2)


for q in (F(1), F(7, 5), F(141, 100), F(142, 100), F(3, 2)):    # the two formulas of the secret
    assert up(q) - q == (2 - q * q) / (q + 2) and up(q) ** 2 - 2 == 2 * (q * q - 2) / (q + 2) ** 2
seq = [F(1)]
while len(seq) < 5:
    seq.append(up(seq[-1]))
assert seq == [F(1), F(4, 3), F(7, 5), F(24, 17), F(41, 29)]

assert F(297, 210) == F(99, 70) and isclose(297 - 210 * sqrt(2), .015, abs_tol=.0003)
assert 577 ** 2 == 332_929 and 2 * 408 ** 2 == 332_928          # puzzle 1
assert 3 ** 2 + 4 ** 2 == 5 ** 2 and 1 + 2 ** 2 == 5            # puzzle 2
assert up(F(142, 100)) == F(242, 171) and round(242 / 171, 4) == 1.4152 and F(242, 171) ** 2 > 2   # puzzle 3
