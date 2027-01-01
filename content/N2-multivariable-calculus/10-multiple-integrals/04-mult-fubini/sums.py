"""The numbers of tale 10.4: the long room in slices both ways, the table of four fields, the blue room, and the heap with a pit at the corner."""
from fractions import Fraction as F
from math import atan, cos, e, exp, isclose, log, pi, sin


def snow(x, y):
    """The height in the long room, 0 <= x <= 2 and 0 <= y <= 1, in metres."""
    return F(6, 5) + F(2, 5) * x - F(3, 5) * y * y


def area_north(x):
    """The area of the slice that runs to the north at the place x."""
    return 1 + F(2, 5) * x


def area_east(y):
    """The area of the slice that runs to the east at the place y."""
    return F(16, 5) - F(6, 5) * y * y


def middle(f, a, b, n=2000):
    """The sum with n middles, for a check."""
    h = (b - a) / n
    return h * sum(f(a + (i + .5) * h) for i in range(n))


XS, YS = (0, 1, 2), (0, F(1, 2), 1)
# for the strip i to the east and the strip j to the north: the volume of the box below and of the box above
BOXES = {(i, j): (F(1, 2) * snow(XS[i], YS[j + 1]), F(1, 2) * snow(XS[i + 1], YS[j])) for i in (0, 1) for j in (0, 1)}


def column(i, which):
    return sum(BOXES[i, j][which] for j in (0, 1))


def row(j, which):
    return sum(BOXES[i, j][which] for i in (0, 1))


def pit(x, y):
    """The heap with a pit: positive where x > y, negative where x < y."""
    return (x * x - y * y) / (x * x + y * y)**2


if __name__ == '__main__':
    for x in (0, F(1, 2), 1, 2):
        assert isclose(middle(lambda y, x=x: float(snow(x, y)), 0, 1), area_north(x), rel_tol=1e-6)
    for y in (0, F(1, 2), 1):
        assert isclose(middle(lambda x, y=y: float(snow(x, y)), 0, 2), area_east(y), rel_tol=1e-6)
    assert [area_north(F(k, 2)) for k in range(5)] == [1, F(6, 5), F(7, 5), F(8, 5), F(9, 5)]
    assert [area_east(y) for y in YS] == [F(16, 5), F(29, 10), 2]
    # the exact integrals: 1 + 0.4x has the antiderivative x + 0.2x², and 3.2 - 1.2y² has 3.2y - 0.4y³
    assert 2 + F(1, 5) * 4 == F(16, 5) - F(2, 5) == F(14, 5)
    assert {k: (float(a), float(b)) for k, (a, b) in BOXES.items()} == {(0, 0): (.525, .8), (1, 0): (.725, 1), (0, 1): (.3, .725), (1, 1): (.5, .925)}
    assert [float(column(i, w)) for i in (0, 1) for w in (0, 1)] == [.825, 1.525, 1.225, 1.925]
    assert [float(row(j, w)) for j in (0, 1) for w in (0, 1)] == [1.25, 1.8, .8, 1.65]
    low, high = (sum(column(i, w) for i in (0, 1)) for w in (0, 1))
    slow, fast = area_north(0) + area_north(1), area_north(1) + area_north(2)
    assert (low, slow, fast, high) == (F(41, 20), F(12, 5), F(16, 5), F(69, 20)) and low <= slow <= F(14, 5) <= fast <= high
    assert all(column(i, 0) <= area_north(i) <= area_north(i + 1) <= column(i, 1) for i in (0, 1))
    # the blue room
    assert round((e - 1)**2, 3) == 2.952 and round(e - 1, 3) == 1.718
    assert isclose(middle(lambda x: middle(lambda y: exp(x + y), 0, 1, 200), 0, 1, 200), (e - 1)**2, rel_tol=1e-4)
    # the heap and the pit
    assert [round(pit(*p), 6) for p in ((.5, 0), (.2, 0), (.1, 0), (.2, .1), (.1, .2), (0, .1))] == [4, 25, 100, 12, -12, -100]
    for x in (1, .5, .2):
        assert isclose(middle(lambda y, x=x: pit(x, y), 0, 1, 20000), 1 / (1 + x * x), rel_tol=1e-5)
        assert isclose(middle(lambda t, x=x: pit(t, x), 0, 1, 20000), -1 / (1 + x * x), rel_tol=1e-5)
    assert atan(1) == pi / 4 and round(pi / 4, 3) == .785
    # the ring between the distances 1/2 and 1, below the diagonal: height cos(2w)/r², and a small piece has the area r dr dw
    half = middle(lambda w: middle(lambda r: pit(r * cos(w), r * sin(w)) * r, .5, 1, 300), 0, pi / 4, 300)
    assert isclose(half, log(2) / 2, rel_tol=1e-4) and round(log(2) / 2, 3) == .347
    # two puzzles: x² + y on [0, 1] x [1, 2], and xyz on the cube
    assert F(1, 3) + F(3, 2) == F(11, 6) and F(1, 2)**3 == F(1, 8)
    assert isclose(middle(lambda x: middle(lambda y: x * x + y, 1, 2, 200), 0, 1, 200), 11 / 6, rel_tol=1e-4)
    print('ok')
