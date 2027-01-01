"""The numbers of N2 11.3: the cake in four rings, the heap 4 - x^2 - y^2, the apple 1 + cos t, and the drift round the pole."""
from fractions import Fraction as F
from math import cos, log, pi, sqrt

CAKE, WIDTH = 20, 5                       # the radius of the cake and the width of a ring, in centimetres
RINGS = [(k * WIDTH, (k + 1) * WIDTH) for k in range(4)]
HEAP = 2                                  # the radius of the heap in metres


def ring(a, b):
    """The area between the circles of radius a and b, divided by pi."""
    return b * b - a * a


def height(r):
    return 4 - r * r


def heap(n):
    """The sum over n rings of equal width: the height in the middle of the ring times the area of the ring, divided by pi."""
    w = F(HEAP, n)
    return sum(height((i + F(1, 2)) * w) * ring(i * w, (i + 1) * w) for i in range(n))


def reach(t):
    return 1 + cos(t)


def drift(p, k, n=20000):
    """The snow of depth r^-p between the distances 2^-(k+1) and 2^-k."""
    a, b = .5 ** (k + 1), .5 ** k
    h = (b - a) / n
    return 2 * pi * sum((a + (i + .5) * h) ** (1 - p) for i in range(n)) * h


if __name__ == '__main__':
    assert [ring(*q) for q in RINGS] == [25, 75, 125, 175] and sum(ring(*q) for q in RINGS) == CAKE ** 2 == 16 * 25
    assert [round(pi * ring(*q), 1) for q in RINGS] == [78.5, 235.6, 392.7, 549.8] and round(pi * CAKE ** 2) == 1257
    # the exact area of a ring is the length of its middle circle times its width
    assert all(ring(a, b) == 2 * F(a + b, 2) * (b - a) for a, b in RINGS)
    # all rings laid straight make a triangle with the base 2 pi R and the height R
    assert F(1, 2) * 2 * CAKE * CAKE == CAKE ** 2
    # the heap: by rings, by level slices of the area pi (4 - h), and by the table
    assert 2 * (4 * F(2) ** 2 / 2 - F(2) ** 4 / 4) == 8 == 4 * 4 - F(4 ** 2, 2)
    table = [(r := (i + .5) / 2, height(r), pi * ring(i / 2, (i + 1) / 2), pi * height(r) * ring(i / 2, (i + 1) / 2)) for i in range(4)]
    assert [round(q[1], 2) for q in table] == [3.94, 3.44, 2.44, .94]
    assert [round(q[2], 2) for q in table] == [.79, 2.36, 3.93, 5.5] and [round(q[3], 2) for q in table] == [3.09, 8.1, 9.57, 5.15]
    assert round(pi * heap(4), 2) == round(sum(q[3] for q in table), 2) == 25.92 and round(pi * heap(20), 2) == 25.16 and round(8 * pi, 2) == 25.13
    # the apple
    n = 20000
    assert abs(sum(reach(2 * pi * i / n) ** 2 / 2 for i in range(n)) * 2 * pi / n - 3 * pi / 2) < 1e-9
    assert round(3 * pi / 2, 2) == 4.71 and round(9 * 3 * pi / 2, 1) == 42.4
    assert abs(sum(cos(2 * pi * i / n) ** 2 for i in range(n)) * 2 * pi / n - pi) < 1e-9
    # the drift: 1/r gives pi, pi/2, pi/4, ...; 1/r^2 gives 2 pi ln 2 each time
    assert all(abs(drift(1, k) - pi / 2 ** k) < 1e-6 and abs(drift(2, k) - 2 * pi * log(2)) < 1e-6 for k in range(4))
    assert [round(pi / 2 ** k, 2) for k in range(4)] == [3.14, 1.57, .79, .39] and round(2 * pi * log(2), 2) == 4.36
    # think about it
    assert round(20 / sqrt(2), 1) == 14.1 and 2 * F(2) ** 4 / 4 == 8
    assert abs(sum(drift(1.5, k) for k in range(60)) - 4 * pi) < 1e-3 and round(2 ** 1.5 / 4, 2) == .71
    print('ok')
