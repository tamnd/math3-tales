"""The numbers of tale 10.8: a heap on a floor without an end, a heap without a top, and heaps next to pits."""
from math import erf, exp, hypot, isclose, log, pi, sqrt


def heap(x, y):
    """The height of the snow in metres, x and y metres from the middle of the hall."""
    return exp(-x * x - y * y)


def reach(z):
    """The radius of the slice at the height z: there the snow is exactly z high."""
    return sqrt(-log(z))


def slab(z):
    """The area of the slice at the height z."""
    return -pi * log(z)


def square(a):
    """The snow inside the square fence from -a to a."""
    return pi * erf(a)**2


def round_(a):
    """The snow inside the round fence with the radius a."""
    return pi * (1 - exp(-a * a))


def spire(p, top=None):
    """The snow under the height r to the power -p on the floor of radius 1, cut off at the height top."""
    if top is None:
        return 2 * pi / (2 - p)
    if p == 2:
        return pi + pi * log(top)
    k = 1 - 2 / p
    return pi + pi * (top**k - 1) / k


def field(i, j):
    """A heap on the field (i, j) is 1, a pit is -1. i counts to the east and j to the north."""
    return (i == j) - (i == j + 1)


def middle(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + (k + .5) * h) for k in range(n))


if __name__ == '__main__':
    assert [round(heap(r, 0), 4) for r in (0, 1, 2, 3)] == [1, .3679, .0183, .0001]
    assert [round(square(a), 3) for a in (1, 2, 3, 4)] == [2.231, 3.112, 3.141, 3.142]
    assert [round(round_(a), 3) for a in (1, 2, 3, 4)] == [1.986, 3.084, 3.141, 3.142]
    assert pi - square(4) < 1e-6 and pi - round_(4) < 1e-6  # with four metres less than a cubic centimetre is missing
    for a in (1, 2, 3):  # the square fence once more, as the square of one integral and as a plain double sum
        one = middle(lambda x: exp(-x * x), -a, a, 2000)
        assert isclose(one**2, square(a), rel_tol=1e-6)
        n = 120
        h = 2 * a / n
        spots = [-a + (k + .5) * h for k in range(n)]
        assert isclose(h * h * sum(heap(x, y) for x in spots for y in spots), square(a), rel_tol=1e-3)
        assert round_(a) < square(a) < round_(a * sqrt(2)) < pi
        assert isclose(h * h * sum(heap(x, y) for x in spots for y in spots if hypot(x, y) < a), round_(a), rel_tol=5e-3)
        low = exp(-a * a)  # the round fence in slices: full discs below the height low, smaller ones above
        assert isclose(pi * a * a * low + middle(slab, low, 1, 20000), round_(a), rel_tol=1e-4)
    assert isclose(middle(slab, 0, 1, 200000), pi, rel_tol=1e-5)
    assert [round(z * log(z), 4) for z in (.1, .01, .001)] == [-.2303, -.0461, -.0069] and round(log(10), 1) == 2.3
    for z in (.1, .5, .8):
        assert isclose(heap(reach(z), 0), z) and isclose(pi * reach(z)**2, slab(z))
    assert [round(reach(z), 2) for z in (.1, .5, .8)] == [1.52, .83, .47]
    assert [round(slab(z), 2) for z in (.1, .5, .8)] == [7.23, 2.18, .7]
    assert int(100 * pi) == 314  # glasses of milk, ten litres for each glass
    assert round(sqrt(pi), 4) == 1.7725
    for h in (10, 100, 1000):  # slices of the chimney heaps, pi/z^2 and pi/z, one after the other in steps of equal ratio
        for p in (1, 2):
            assert isclose(spire(p, h), pi + middle(lambda u, q=p: pi * exp(-2 * u / q) * exp(u), 0, log(h), 4000), rel_tol=1e-5)
    assert [round(spire(1, h), 2) for h in (10, 100, 1000)] == [5.97, 6.25, 6.28]
    assert [round(spire(2, h), 2) for h in (10, 100, 1000)] == [10.38, 17.61, 24.84]
    assert isclose(spire(1, 1e9), spire(1), rel_tol=1e-8) and round(2 * pi, 2) == 6.28
    big = 50
    assert all(sum(field(i, j) for i in range(big + 1)) == 0 for j in range(big))  # each row
    assert [sum(field(i, j) for j in range(big)) for i in range(big)] == [1] + [0] * (big - 1)  # each column
    assert all(sum(field(i, j) for i in range(n) for j in range(n)) == 1 for n in range(1, 20))
    assert all(sum(field(i, j) for i in range(n + 1) for j in range(n)) == 0 for n in range(1, 20))
    # the questions: y is measured with a stick twice as long, and 1/(x^2 y^2) far from both edges
    assert isclose(middle(lambda x: exp(-x * x), -6, 6, 2000) * middle(lambda y: exp(-4 * y * y), -6, 6, 2000), pi / 2, rel_tol=1e-9)
    assert isclose((1 - 1 / 1000)**2, .998, rel_tol=1e-5)
    print('ok')
