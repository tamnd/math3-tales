"""The sums of N2 8.3: from two numbers back to a place, with one table and many steps."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin, sqrt

HAT = (F(1), F(1, 2))
CALL = (F(8, 10), F(11, 10))      # Oliver's stone
TEST = (F(1, 2), F(3, 2))         # the stone on which Sevlumma tests the rule


def chalk(x, y):
    return x * x - y * y, 2 * x * y


def back(p, q):
    """The table of the way back at the hat rock."""
    return (2 * p + q) / 5, (-p + 2 * q) / 5


def go(place, want):
    """One step of the rule: read the numbers here, compare, and go."""
    n = chalk(*place)
    h, k = back(want[0] - n[0], want[1] - n[1])
    return place[0] + h, place[1] + k


def guesses(want, n, start=HAT):
    found = [start]
    for _ in range(n):
        found.append(go(found[-1], want))
    return found


def root(want):
    """The exact place on Alice's side of the pole, as in the first tale."""
    p, q = (float(v) for v in want)
    size = hypot(p, q)
    x = sqrt((size + p) / 2)
    return x, q / (2 * x)


def factor(u):
    """By this factor at most the rule shrinks distances within u of the hat rock."""
    return 2 * u / sqrt(5)


RADIUS, WIDE = sqrt(5) / 4, 5 / 8   # where the factor is one half, and the numbers that it reaches
ROAD, TRY = guesses(CALL, 4), guesses(TEST, 12)


def wobble(x):
    return x + 2 * x * x * sin(1 / x) if x else 0.


def slope(x):
    return 1 + 4 * x * sin(1 / x) - 2 * cos(1 / x) if x else 1.


def lens(u):
    return u * (1 - u * u / 10)


LENS = [.9]
for _ in range(12):
    LENS.append(LENS[-1] + .9 - lens(LENS[-1]))

if __name__ == '__main__':
    assert chalk(*HAT) == (F(3, 4), 1)
    p, q = CALL[0] - F(3, 4), CALL[1] - 1
    h, k = back(p, q)
    assert (p, q, h, k) == (F(5, 100), F(1, 10), F(4, 100), F(3, 100)) and h * h + k * k == F(5, 100) ** 2
    assert (2 * h - k, h + 2 * k) == (p, q)
    assert ROAD[1] == (F(104, 100), F(53, 100)) and chalk(*ROAD[1]) == (F(8007, 10000), F(11024, 10000))
    assert back(F(-7, 10000), F(-24, 10000)) == (F(-76, 100000), F(-82, 100000))
    assert ROAD[2] == (F(103924, 100000), F(52918, 100000))
    assert abs(hypot(.00076, .00082) - .00112) < 1e-5
    exact = root(CALL)
    assert abs(exact[0] - 1.0393) < 5e-5 and abs(exact[1] - .5292) < 5e-5
    assert max(abs(float(a) - b) for a, b in zip(ROAD[4], exact, strict=True)) < 1e-6
    assert abs(float(chalk(*ROAD[2])[0]) - .8) < 2e-5 and abs(float(chalk(*ROAD[2])[1]) - 1.1) < 2e-4
    # the test stone
    assert TRY[1] == (1, F(3, 4)) and chalk(*TRY[1]) == (F(7, 16), F(3, 2))
    assert TRY[2] == (F(41, 40), F(59, 80))
    exact = root(TEST)
    assert abs(exact[0] - 1.0201) < 5e-5 and abs(exact[1] - .7352) < 5e-5
    off = [hypot(float(x) - exact[0], float(y) - exact[1]) for x, y in TRY]
    assert all(b < a / 2 for a, b in zip(off, off[1:], strict=False) if a > 1e-12)
    assert [round(100 * v, 2) for v in off[:5]] == [23.61, 2.49, .54, .11, .02]
    # the factor: the difference of the numbers of two places is the table in the middle between them, times the way
    for a, b, c, d in ((1.1, .6, .9, .3), (1.2, .1, .7, .9)):
        m, v = ((a + c) / 2, (b + d) / 2), (a - c, b - d)
        want = (2 * m[0] * v[0] - 2 * m[1] * v[1], 2 * m[1] * v[0] + 2 * m[0] * v[1])
        got = [s - t for s, t in zip(chalk(a, b), chalk(c, d), strict=True)]
        assert max(abs(s - t) for s, t in zip(want, got, strict=True)) < 1e-12
        e, g = go((a, b), (.8, 1.1)), go((c, d), (.8, 1.1))
        u = hypot(m[0] - 1, m[1] - .5)
        assert abs(hypot(e[0] - g[0], e[1] - g[1]) - factor(u) * hypot(*v)) < 1e-12
    assert abs(factor(RADIUS) - .5) < 1e-12 and abs(factor(sqrt(1.25)) - 1) < 1e-12 and abs(RADIUS - .559) < 1e-3
    assert [round(factor(u), 2) for u in (.05, .25, .559, 1.118)] == [.04, .22, .5, 1]
    assert abs(hypot(*back(.3, .4)) - .5 / sqrt(5)) < 1e-12 and abs(WIDE / sqrt(5) - RADIUS / 2) < 1e-12
    assert hypot(.25, .5) < WIDE and hypot(.05, .1) < WIDE
    # the two tables multiplied, and the determinant of the way back
    assert back(2, 1) == (1, 0) and back(-1, 2) == (0, 1)
    # the wobble
    for n in range(1, 40):
        assert abs(slope(1 / (2 * pi * n)) + 1) < 1e-9 and abs(slope(1 / ((2 * n + 1) * pi)) - 3) < 1e-9
    e = 1e-6
    for x in (.05, .13, -.2):
        assert abs((wobble(x + e) - wobble(x - e)) / (2 * e) - slope(x)) < 1e-4
    assert abs(wobble(1e-5) / 1e-5 - 1) < 1e-4
    # the photograph
    assert abs(lens(1) - .9) < 1e-12 and [round(u, 3) for u in LENS[:5]] == [.9, .973, .992, .998, .999]
    assert abs(1 - 3 / 10 - .7) < 1e-12 and abs(LENS[-1] - 1) < 1e-6
    print('sums of N2 8.3 are right')
