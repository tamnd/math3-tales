"""The numbers of N2 8.2: the plan on the floor, its one true point, and the cases without such a point."""
from fractions import Fraction as F
from math import cos, hypot, sin, sqrt
from random import Random

WIDE, DEEP = 6, 4  # the floor of the hut, in metres
POINT = (F(3), F(2))


def plan(x, y):
    """Where the plan, half as large and turned by a quarter, shows the spot (x, y) of the floor."""
    return 4 - y / 2, F(1, 2) + x / 2


def walk(x, y, n, rule=plan):
    path = [(x, y)]
    for _ in range(n):
        path.append(rule(*path[-1]))
    return path


def far(p, q):
    return hypot(float(p[0] - q[0]), float(p[1] - q[1]))


def pair(x, y):
    return sin(x + y) / 2, cos(x - y) / 2


PATH = walk(F(0), F(0), 12)
OTHERS = [walk(F(6), F(0), 8), walk(F(5), F(4), 8)]
STEPS = [far(a, b) for a, b in zip(PATH, PATH[1:], strict=False)]
SYSTEM = walk(0., 0., 60, pair)
HOME = SYSTEM[-1]
RULER = [F(1)]
for _ in range(8):
    RULER.append(RULER[-1] + 1 / RULER[-1])


def bound(k, first, scale):
    return scale ** k / (1 - scale) * first


if __name__ == '__main__':
    assert plan(*POINT) == POINT
    corners = [plan(F(x), F(y)) for x, y in ((0, 0), (6, 0), (6, 4), (0, 4))]
    assert corners == [(4, F(1, 2)), (4, F(7, 2)), (2, F(7, 2)), (2, F(1, 2))]
    assert all(0 <= x <= WIDE and 0 <= y <= DEEP for x, y in corners)
    assert PATH[1:5] == [(4, F(1, 2)), (F(15, 4), F(5, 2)), (F(11, 4), F(19, 8)), (F(45, 16), F(15, 8))]
    assert [round(s, 2) for s in STEPS[:5]] == [4.03, 2.02, 1.01, .5, .25]
    assert all(abs(b - a / 2) < 1e-12 for a, b in zip(STEPS, STEPS[1:], strict=False))
    assert abs(2 * STEPS[0] - 8.06) < .005
    for k in range(13):
        assert abs(far(PATH[k], POINT) - far(PATH[0], POINT) / 2 ** k) < 1e-12
        assert far(PATH[k], POINT) <= bound(k, STEPS[0], .5) + 1e-12
    assert abs(bound(10, STEPS[0], .5) - .0079) < 5e-5 and abs(far(PATH[10], POINT) - .0035) < 5e-5
    assert all(far(p[-1], POINT) < .02 for p in OTHERS)
    # the country: 4 km by 4 km on a sheet of 40 cm, so 1 to 10 000
    assert abs(hypot(4000, 4000) / 10 ** 4 - .57) < .005 and abs(hypot(4000, 4000) / 10 ** 8 * 1000 - .057) < .001
    # the ruler: x + 1/x never stops, and its square grows by more than 2
    assert [round(float(x), 2) for x in RULER[:5]] == [1, 2, 2.5, 2.9, 3.24]
    x = F(1)
    for _ in range(6):
        assert (x + 1 / x) ** 2 == x * x + 2 + 1 / x ** 2
        x += 1 / x
    y = 1.
    for _ in range(100):
        y += 1 / y
    assert y > sqrt(201) > 14
    a, b = F(3), F(4)
    assert (b + 1 / b) - (a + 1 / a) == (b - a) * (1 - 1 / (a * b))
    # the two equations
    want = [(0, 0), (0, .5), (.240, .439), (.314, .490), (.360, .492), (.376, .496)]
    assert all(abs(p[i] - q[i]) < 6e-4 for p, q in zip(SYSTEM, want, strict=False) for i in (0, 1))
    assert abs(HOME[0] - .386451) < 1e-6 and abs(HOME[1] - .496951) < 1e-6
    assert far(pair(*HOME), HOME) < 1e-12
    rng = Random(82)
    for _ in range(5000):
        p, q = [(rng.uniform(-4, 4), rng.uniform(-4, 4)) for _ in range(2)]
        assert far(pair(*p), pair(*q)) <= sqrt(.5) * far(p, q) + 1e-12
    assert abs(bound(5, .5, sqrt(.5)) - .30) < .005
    # the exercises
    assert bound(12, 2, .5) < 1e-3 < bound(11, 2, .5) and F(4, 4096) < F(1, 1000) < F(4, 2048)
    assert cos(.7390851332151607) - .7390851332151607 < 1e-15
    assert (F(0) + 3 * 2) / 3 == 2 and F(2) / 3 + F(4, 3) == 2
    print('sums of N2 8.2 are right')
