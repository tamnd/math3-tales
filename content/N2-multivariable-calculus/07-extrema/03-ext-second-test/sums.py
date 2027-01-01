"""The numbers of N2 7.3: the bends at the four level places, the square against the cube, and the meadow behind the hut."""
from fractions import Fraction as F


def p(t):
    return 3 * t - t * t * t


def h(x, y):
    return 1200 + 100 * (p(x) + p(y))


def g(x, y):
    """The meadow behind the hut, in metres."""
    return x ** 3 + y ** 3 - 3 * x * y


PLACES = [(1, 1), (-1, -1), (1, -1), (-1, 1)]
S = F(1, 10)


def bends(f, x, y, e=F(1, 100)):
    """The three second derivatives by small steps. For a polynomial of degree three they are exact."""
    xx = (f(x + e, y) - 2 * f(x, y) + f(x - e, y)) / e ** 2
    yy = (f(x, y + e) - 2 * f(x, y) + f(x, y - e)) / e ** 2
    xy = (f(x + e, y + e) - f(x + e, y - e) - f(x - e, y + e) + f(x - e, y - e)) / (4 * e ** 2)
    return xx, xy, yy


def det(b):
    return b[0] * b[2] - b[1] ** 2


if __name__ == '__main__':
    change = {q: [h(q[0] + a * S, q[1] + b * S) - h(*q) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))] for q in PLACES}
    assert change[1, 1] == [F('-3.1'), F('-2.9')] * 2 and change[-1, -1] == [F('2.9'), F('3.1')] * 2
    assert change[1, -1] == [F('-3.1'), F('-2.9'), F('2.9'), F('3.1')] and change[-1, 1] == [F('2.9'), F('3.1'), F('-3.1'), F('-2.9')]
    for x, y in PLACES:
        b = bends(h, x, y)
        assert b == (-600 * x, 0, -600 * y) and det(b) == 360000 * x * y
        assert (change[x, y][0] + change[x, y][1]) / S ** 2 == b[0]
    # the exact height near each of the four places
    some = [F(i, 4) for i in range(-9, 10)]
    for u in some:
        assert p(1 + u) == 2 - 3 * u ** 2 - u ** 3 and p(-1 + u) == -2 + 3 * u ** 2 - u ** 3
        for v in some:
            r2 = u * u + v * v
            assert h(1 + u, 1 + v) == 1600 - 300 * r2 - 100 * (u ** 3 + v ** 3)
            assert h(1 + u, -1 + v) == 1200 - 300 * u * u + 300 * v * v - 100 * (u ** 3 + v ** 3)
            assert (u ** 3 + v ** 3) ** 2 <= r2 ** 3  # so the cube part is at most 100 r^3
            if 0 < r2 < 9:
                assert h(1 + u, 1 + v) < 1600
    assert [(300 * r * r, 100 * r ** 3) for r in (F(1, 10), F(1, 2), 1, 2, 3)] == [(3, F(1, 10)), (75, F(25, 2)), (300, 100), (1200, 800), (2700, 2700)]
    assert h(1, 1 - 3) == 1600
    # the meadow
    assert bends(g, 0, 0) == (0, -3, 0) and det(bends(g, 0, 0)) == -9
    assert bends(g, 1, 1) == (6, -3, 6) and det(bends(g, 1, 1)) == 27 and g(1, 1) == -1
    e = F(1, 1000)
    for x, y, want in ((0, 0, (0, 0)), (1, 1, (0, 0)), (1, 0, (3, -3))):
        assert ((g(x + e, y) - g(x - e, y)) / (2 * e) - e * e, (g(x, y + e) - g(x, y - e)) / (2 * e) - e * e) == want
    assert g(F(1, 2), F(1, 2)) == F(-1, 2) and g(F(1, 2), F(-1, 2)) == F(3, 4) and g(F(1, 2), 0) == F(1, 8)
    assert all(g(t, t) == 2 * t ** 3 - 3 * t ** 2 and g(t, -t) == 3 * t ** 2 for t in some)
    # the questions
    assert det((2, 3, 2)) == -5 and 1 - 3 + 1 == -1
    assert det((-2, 1, -4)) == 7

    def q(x, y):
        return x * x - 2 * x + y ** 3 - 3 * y
    assert det(bends(q, 1, 1)) == 12 and det(bends(q, 1, -1)) == -12 and q(1, 1) == -3
    print('ok')
