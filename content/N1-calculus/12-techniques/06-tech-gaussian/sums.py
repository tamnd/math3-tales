"""The numbers of N1 12.6. The figures use the same functions."""
from math import exp, isclose, pi, sqrt


def bell(x):
    return exp(-x * x)


def area(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (k + .5) * h) for k in range(n))


def disc(r):
    """The sand up to the distance r from the middle."""
    return pi * (1 - exp(-r * r))


if __name__ == '__main__':
    # the ring from 1 to 1.1
    assert round(2 * pi * 1.05, 2) == 6.60 and round(bell(1.05), 3) == .332
    assert round(2 * pi * 1.05 * .1 * bell(1.05), 3) == .219 == round(disc(1.1) - disc(1), 3)
    assert [round(disc(r), 4) for r in (1, 2, 3)] == [1.9859, 3.0841, 3.1412]
    # the slices
    assert [round(bell(y), 3) for y in (0, .5, 1, 1.5)] == [1, .779, .368, .105]
    assert isclose(area(lambda y: area(bell, -6, 6, 400) * bell(y), -6, 6, 400), pi, rel_tol=1e-9)
    assert round(sqrt(pi), 5) == 1.77245
    assert round(area(bell, -3, 3), 5) == 1.77241 and exp(-9) / 6 < .00003
    # disc, square, disc
    rows = {1: (1.986, 2.231, 2.716), 2: (3.084, 3.112, 3.141), 3: (3.1412, 3.1415, 3.1416)}
    for r, row in rows.items():
        d = 4 if r == 3 else 3
        got = (disc(r), area(bell, -r, r) ** 2, disc(r * sqrt(2)))
        assert tuple(round(v, d) for v in got) == row and got[0] < got[1] < got[2] < pi
    assert round(area(bell, -1, 1), 4) == 1.4936 and round(1.4936 ** 2, 3) == 2.231
    # from 0 to 1 there is only the number
    assert round(area(bell, 0, 1), 4) == .7468
    # stretching
    assert round(sqrt(2 * pi), 4) == 2.5066 and isclose(area(lambda x: bell(x / sqrt(2)), -12, 12), sqrt(2 * pi), rel_tol=1e-9)
    assert round(area(lambda x: bell(x / sqrt(2)), -1, 1) / sqrt(2 * pi), 3) == .683
    # Think about it
    assert isclose(area(lambda x: exp(-9 * x * x), -4, 4), sqrt(pi) / 3, rel_tol=1e-9) and round(sqrt(pi) / 3, 3) == .591
    assert isclose(area(lambda x: x * x * bell(x), -8, 8), sqrt(pi) / 2, rel_tol=1e-9) and round(sqrt(pi) / 2, 3) == .886
    assert round(area(lambda x: exp(-x ** 4), -4, 4), 2) == 1.81
    print('ok')
