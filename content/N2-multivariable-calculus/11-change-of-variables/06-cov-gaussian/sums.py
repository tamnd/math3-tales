"""The numbers of N2 11.6: the bell, its strips, its slices, the heap in rings and squares, and the leaning heap."""
from math import erf, exp, pi, sqrt

EVENINGS = 4000
TOTAL = sqrt(pi)


def bell(x):
    return exp(-x * x)


def strips(a, b, n):
    """The area under the bell between a and b, in n strips, each as high as the bell in its middle."""
    w = (b - a) / n
    return w * sum(bell(a + (i + .5) * w) for i in range(n))


def disc(r):
    """The snow of the round heap over the disc with radius r, as a part of the whole."""
    return 1 - exp(-r * r)


def lean(x, y, mixed=1):
    return x * x + mixed * x * y + y * y


def plane(f, far, n):
    w = 2 * far / n
    mids = [-far + (i + .5) * w for i in range(n)]
    return w * w * sum(f(x, y) for x in mids for y in mids)


if __name__ == '__main__':
    assert [round(bell(x), 2) for x in (0, .5, 1, 1.5, 2)] == [1, .78, .37, .11, .02] and bell(3) < .0002
    # five strips of width 1, then narrow ones, then the root of pi
    wide = sum(bell(k) for k in range(-3, 4))
    assert [round(bell(k), 4) for k in (1, 2, 3)] == [.3679, .0183, .0001] and round(wide, 4) == 1.7726
    assert abs(strips(-8, 8, 4000) - TOTAL) < 1e-9 and round(TOTAL, 4) == 1.7725 and round(1.7726 ** 2, 3) == 3.142
    # the evenings with a mistake of at most 1 millimetre, by strips and by the function erf
    part = strips(-1, 1, 4000)
    assert round(part, 3) == 1.494 and round(part / TOTAL, 3) == .843 == round(erf(1), 3) and round(EVENINGS * erf(1)) == 3371
    assert 3371 - 23 < 3381 < 3371 + 23 and round(sqrt(EVENINGS * .843 * .157)) == 23 and round(erf(2), 3) == .995
    # the slopes: of -e^(-x^2)/2 and of the attempt -e^(-x^2)/(2x)
    h = 1e-5
    for x in (.4, 1, 1.7):
        assert abs((-bell(x + h) + bell(x - h)) / 2 / (2 * h) - x * bell(x)) < 1e-8
        odd = lambda z: -bell(z) / (2 * z)
        assert abs((odd(x + h) - odd(x - h)) / (2 * h) - bell(x) * (1 + 1 / (2 * x * x))) < 1e-7
    # the slices of the heap, and the heap itself: slices, rings, squares
    assert [round(TOTAL * bell(y), 2) for y in (0, .5, 1, 1.5, 2)] == [1.77, 1.38, .65, .19, .03]
    assert abs(plane(lambda x, y: exp(-x * x - y * y), 7, 300) - pi) < 1e-9
    assert [round(100 * disc(r), 2) for r in (1, 2, 3)] == [63.21, 98.17, 99.99] and [round(pi * disc(r), 2) for r in (1, 2, 3)] == [1.99, 3.08, 3.14]
    k = 4000
    assert abs(2 * pi * sum(bell((i + .5) * 2 / k) * (i + .5) * 2 / k for i in range(k)) * 2 / k - pi * disc(2)) < 1e-6
    assert disc(2) < erf(2) ** 2 < disc(2 * sqrt(2))
    # the leaning heap: sum, completed square, factor
    assert abs(plane(lambda x, y: exp(-lean(x, y)), 9, 400) - 2 * pi / sqrt(3)) < 1e-9 and round(2 * pi / sqrt(3), 2) == 3.63
    for x, y in ((1, 2), (-.3, .7), (2, -2)):
        assert abs(lean(x, y) - ((x + y / 2) ** 2 + .75 * y * y)) < 1e-12 and abs(lean(x, y, 3) - ((x + 1.5 * y) ** 2 - 1.25 * y * y)) < 1e-12
    assert round(sqrt(3) / 2, 2) == .87 and [lean(x, x) for x in (1, 2)] == [3, 12] and [lean(x, -x) for x in (1, 2)] == [1, 4]
    assert [lean(x, -x, 3) for x in (1, 2, 3)] == [-1, -4, -9]
    assert lean(1, 1, 3) == 5 and [round(exp(k), 1) for k in (1, 4)] == [2.7, 54.6] and round(exp(9)) == 8103
    # think about it
    assert abs(plane(lambda x, y: exp(-2 * x * x - 3 * y * y), 7, 400) - pi / sqrt(6)) < 1e-9 and round(pi / sqrt(6), 2) == 1.28
    assert abs(strips(-8, 8, 4000) ** 3 - 5.568) < .001 and round(pi ** 1.5, 2) == 5.57
    assert round(sqrt(pi / 2), 2) == 1.25
    print('ok')
