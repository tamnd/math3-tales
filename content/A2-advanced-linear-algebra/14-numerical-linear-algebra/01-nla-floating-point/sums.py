"""The numbers of A2 14.1. The engine keeps three digits: each operation is exact and is then rounded once.

The rounding rule: to the nearest number with three digits. If two are equally near, the larger one in size.
"""
from fractions import Fraction as F

U = F(1, 200)  # half of the distance from 1 to 1.01


def fl(x, digits=3):
    """The number of the engine that is nearest to x."""
    x = F(x)
    if x == 0:
        return x
    size, unit = abs(x), F(1)
    while size >= unit * 10:
        unit *= 10
    while size < unit:
        unit /= 10
    unit /= 10 ** (digits - 1)
    n = (size / unit + F(1, 2)).__floor__()  # half a unit goes up in size
    return n * unit * (1 if x > 0 else -1)


def add(numbers):
    """The engine adds from left to right. The list of what its window shows."""
    total, shown = fl(numbers[0]), []
    for x in numbers[1:]:
        total = fl(total + fl(x))
        shown.append(total)
    return shown


WHEEL, BOX, BOXES, LIMIT = 1000, 4, 100, 1200
WHEEL_FIRST = add([WHEEL] + [BOX] * BOXES)
SMALL_FIRST = add([BOX] * BOXES + [WHEEL])
HELD = [(name, true, fl(true)) for name, true in (('1/3', F(1, 3)), ('2/3', F(2, 3)), ('1234', F(1234)), ('0.04567', F('0.04567')))]


def worst(n):
    """The bound for the product of n rounding factors: nu/(1 - nu)."""
    return n * U / (1 - n * U)


if __name__ == '__main__':
    # what the engine holds
    assert [h for _, _, h in HELD] == [F('0.333'), F('0.667'), 1230, F('0.0457')]
    assert [round(float(abs(h - t) / t * 100), 2) for _, t, h in HELD] == [0.10, 0.05, 0.32, 0.07]
    assert fl(3 * fl(F(1, 3))) == F('0.999') and fl(3 * fl(F(2, 3))) == 2
    assert fl(1005) == 1010 and fl(-1005) == -1010 and fl(1004) == 1000 and fl(1006) == 1010
    # a second road to the rounding: search all numbers with three digits near x
    for x in (F(1, 3), F(1004), F(1006), F(9996), F(99999, 100000), F(12345), F('0.0045678')):
        grid = [F(d) * F(10) ** e for d in range(100, 1000) for e in range(-7, 4)]
        near = min(abs(g - x) for g in grid)
        assert fl(x) == max(g for g in grid if abs(g - x) == near)
    # the gaps, and the error as a part of the number
    numbers = [F(d) * F(10) ** e for e in range(-4, 3) for d in range(100, 1000)]
    gaps = [(b - a) / a for a, b in zip(numbers, numbers[1:], strict=False)]
    assert max(gaps) == F(1, 100) and min(gaps) == F(1, 999)
    assert max(abs(fl(F(k, 7)) - F(k, 7)) / F(k, 7) for k in range(1, 40000, 13)) <= U
    assert abs(fl(1005) - 1005) / F(1005) < U
    # the wheel and the boxes
    assert set(WHEEL_FIRST) == {1000} and SMALL_FIRST[-1] == 1400 and SMALL_FIRST[-2] == 400
    assert SMALL_FIRST[:-1] == [BOX * k for k in range(2, BOXES + 1)]
    assert WHEEL + BOX * BOXES == 1400 > LIMIT and WHEEL + 50 * BOX == LIMIT
    assert round(400 / 1400 * 100) == 29 and round(4 / 1004 * 100, 1) == 0.4
    assert add([1000] + [6] * 100)[-1] == 2000 and 1000 + 600 == 1600
    assert add([1000] + [5] * 100)[-1] == 2000
    # with 0.4 per cent at each step, one has 0.4 per cent of 1004 and not of 1400
    # the factors
    assert worst(10) == F(1, 19) and round(float(worst(10) * 100), 1) == 5.3
    assert worst(100) == 1 and (1 + U) ** 10 - 1 < worst(10) and 1 - (1 - U) ** 10 < worst(10)
    assert round(float((1 + U) ** 10), 4) == 1.0511 and round(float((1 - U) ** 10), 4) == 0.9511
    assert round(float((1 + U) ** 100), 2) == 1.65 and round(float((1 - U) ** 100), 2) == 0.61
    for n in range(1, 200):
        assert (1 + U) ** n * (1 - n * U) <= 1 and (1 - U) ** n >= 1 - n * U
    # four numbers: how many roundings each one passes
    a, b, c, d = 1230, 456, F('78.9'), F('5.43')
    s1 = fl(a + b)
    s2 = fl(s1 + c)
    s3 = fl(s2 + d)
    assert (s1, s2, s3) == (1690, 1770, 1780) and a + b + c + d == F('1770.33')
    d1, d2, d3 = s1 / F(a + b) - 1, s2 / (s1 + c) - 1, s3 / (s2 + d) - 1
    assert s3 == a * (1 + d1) * (1 + d2) * (1 + d3) + b * (1 + d1) * (1 + d2) * (1 + d3) + c * (1 + d2) * (1 + d3) + d * (1 + d3)
    assert max(abs(x) for x in (d1, d2, d3)) <= U
    # subtraction
    assert fl(1234) == fl(1226) == 1230 and 1234 - 1226 == 8
    assert fl(1236) - fl(1234) == 10
    assert fl(fl(101 * 101) - fl(100 * 100)) == 200 and fl(fl(101 - 100) * fl(101 + 100)) == 201 == 101 ** 2 - 100 ** 2
    assert fl(101 * 101) == 10200
    # the second reading: 1000 is the exact sum of 996 and 4, and 996 differs from 1000 by 0.4 per cent
    assert 996 + 4 == 1000 and F(4, 1000) < U
    # double precision
    eps = F(1, 2 ** 52)
    assert float(eps) == 2.220446049250313e-16 and 1.0 + float(eps) > 1.0 and 1.0 + float(eps) / 2 == 1.0
    assert 2.0 ** 53 + 1.0 == 2.0 ** 53 and 2 ** 53 == 9007199254740992
    n = 10 ** 6
    assert 1.1e-10 < float(n * (eps / 2) / (1 - n * (eps / 2))) < 1.12e-10
    assert (0.1 + 0.2) != 0.3
