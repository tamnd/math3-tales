"""The numbers of N2 1.3: three honest rulers, two that lie, their shapes, and how far they can disagree."""
from fractions import Fraction as F
from itertools import product
from math import cos, isclose, radians, sin, sqrt

ROAD = (3, 4)
POINTS = ((1, 0), (F(3, 5), F(4, 5)), (F(1, 2), F(1, 2)), (1, 1))
NEARER = ((3, 4), (1, 1), (F(1, 2), 0), (F(1, 10), F(1, 10)))
DRIFTS = (1, 4, 20)


def mule(x):
    return sum(abs(a) for a in x)


def crow(x):
    return sqrt(sum(a * a for a in x))


def shovels(x):
    return max(abs(a) for a in x)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def times(c, x):
    return tuple(c * a for a in x)


def no_root(x):
    return sum(a * a for a in x)


def only_east(x):
    return abs(x[0])


def snow(k, parts=2000):
    """The area under x^k from 0 to 1, by thin boards."""
    return sum(((i + .5) / parts) ** k for i in range(parts)) / parts


if __name__ == '__main__':
    assert (mule(ROAD), crow(ROAD), shovels(ROAD)) == (7, 5, 4)
    # the family of rulers between them
    assert round((3**10 + 4**10) ** .1, 2) == 4.02 and (3 + 4, sqrt(3**2 + 4**2)) == (7, 5)
    # the rules, on a net of walks
    net = list(product(range(-3, 4), repeat=2))
    for ruler in (mule, crow, shovels):
        assert all((ruler(x) == 0) == (x == (0, 0)) for x in net)
        assert all(isclose(ruler(times(-3, x)), 3 * ruler(x)) for x in net)
        assert all(ruler(add(x, y)) <= ruler(x) + ruler(y) + 1e-12 for x in net for y in net)
    # two rulers that lie
    half = times(F(1, 2), ROAD)
    assert no_root(ROAD) == 25 and no_root(half) == F(25, 4) and 2 * no_root(half) == F(25, 2) < 25 and no_root(times(2, ROAD)) == 100
    assert only_east((0, 4)) == 0 and shovels((0, 4)) == crow((0, 4)) == mule((0, 4)) == 4
    # p = 1/2: a detour over the corner would be shorter, so p must be at least 1
    def half_norm(x):
        return sum(sqrt(abs(a)) for a in x) ** 2
    assert (half_norm((1, 0)), half_norm((0, 1)), half_norm((1, 1))) == (1, 1, 4) and mule((F(1, 2), F(1, 2))) == 1
    assert all(isclose(mule((1 - w, w)), 1) and crow((1 - w, w)) <= 1 for w in (F(1, 3), F(2, 3)))
    # the shapes
    assert [mule(x) for x in POINTS] == [1, F(7, 5), 1, 2] and [shovels(x) for x in POINTS] == [1, F(4, 5), F(1, 2), 1]
    assert [round(crow(x), 2) for x in POINTS] == [1, 1, .71, 1.41]
    # the turned map: the walk (3, 4) becomes (5, 0)
    c, s = F(3, 5), F(4, 5)
    turned = (c * 3 + s * 4, -s * 3 + c * 4)
    assert turned == (5, 0) and (mule(turned), crow(turned), shovels(turned)) == (5, 5, 5)
    # the chain
    assert shovels(ROAD) <= crow(ROAD) <= mule(ROAD) <= 2 * shovels(ROAD) == 8 and round(sqrt(2) * 5, 2) == 7.07
    for n in (2, 3, 4):
        for x in product(range(-2, 3), repeat=n):
            assert shovels(x) <= crow(x) + 1e-12 and crow(x) <= mule(x) + 1e-12
            assert mule(x) <= sqrt(n) * crow(x) + 1e-12 and crow(x) <= sqrt(n) * shovels(x) + 1e-12
    assert [round(crow(x), 2) for x in NEARER] == [5, 1.41, .5, .14]
    assert [mule(x) for x in NEARER] == [7, 2, F(1, 2), F(1, 5)] and [shovels(x) for x in NEARER] == [4, 1, F(1, 2), F(1, 10)]
    ones = (1,) * 1000
    assert mule(ones) == 1000 and round(crow(ones), 1) == 31.6 and shovels(ones) == 1
    # the drifts: the height stays 1, the snow is 1/(k + 1)
    assert [F(1, k + 1) for k in DRIFTS] == [F(1, 2), F(1, 5), F(1, 21)] and round(1 / 21, 3) == .048
    assert all(isclose(snow(k), 1 / (k + 1), abs_tol=1e-5) for k in DRIFTS)
    # the questions
    w = (2, -1, 0, 2)
    assert (shovels(w), crow(w), mule(w)) == (2, 3, 5)
    q = [(cos(radians(t)), sin(radians(t))) for t in range(360)]
    assert all(max(2 * abs(a), abs(b)) > 0 for a, b in q) and max(2 * 3, 4) == 6
    print('ok')
