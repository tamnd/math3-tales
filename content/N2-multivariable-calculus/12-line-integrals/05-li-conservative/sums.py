"""The numbers of tale 12.5: one place with one height, one place with two, and the test."""
from math import exp, isclose

STONES = [(4, 0), (7, 1), (9, 4), (8, 7), (5, 9), (2, 8), (0, 5), (1, 2)]
WINDS = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]


def good(x, y):
    return y, x


def bad(x, y):
    return -y, x


def simpson(f, a, b, n=200):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


def straight(wind, a, b):
    d = [q - p for p, q in zip(a, b, strict=True)]
    return simpson(lambda t: sum(u * v for u, v in zip(wind(*(p + t * e for p, e in zip(a, d, strict=True))), d, strict=True)), 0, 1)


def square(wind, a, b, h):
    corners = [(a, b), (a + h, b), (a + h, b + h), (a, b + h)]
    return [straight(wind, corners[k], corners[(k + 1) % 4]) for k in range(4)]


def forward():
    """On each piece of the rim: the piece times the wind of its first and of its second stone."""
    out = []
    for k in range(8):
        (a, b), (c, d) = STONES[k], STONES[(k + 1) % 8]
        out.append(tuple((c - a) * u + (d - b) * v for u, v in (WINDS[k], WINDS[(k + 1) % 8])))
    return out


def slopes(wind, x, y, e=1e-5):
    """The slope of P to the north and the slope of Q to the east."""
    return (wind(x, y + e)[0] - wind(x, y - e)[0]) / (2 * e), (wind(x + e, y)[1] - wind(x - e, y)[1]) / (2 * e)


if __name__ == '__main__':
    o, corner, north, goal = (0, 0), (2, 0), (0, 1), (2, 1)
    assert isclose(straight(good, o, goal), 2) and straight(good, o, corner) == 0 and isclose(straight(good, corner, goal), 2)
    assert abs(straight(bad, o, goal)) < 1e-12 and isclose(straight(bad, o, corner) + straight(bad, corner, goal), 2)
    assert isclose(straight(bad, o, north) + straight(bad, north, goal), -2)
    # out on one way and back on the other
    assert isclose(straight(bad, o, corner) + straight(bad, corner, goal) + straight(bad, goal, o), 2)
    assert [round(v, 9) for v in square(bad, 2, 1, .1)] == [-.1, .21, .11, -.2] and isclose(sum(square(bad, 2, 1, .1)), .02)
    assert [round(v, 9) for v in square(good, 2, 1, .1)] == [.1, .21, -.11, -.2] and abs(sum(square(good, 2, 1, .1))) < 1e-12
    for a, b, h in ((0, 0, 1), (-3, 2, .5), (1.7, -2.2, .01)):
        assert isclose(sum(square(bad, a, b, h)), 2 * h * h, rel_tol=1e-6) and abs(sum(square(good, a, b, h))) < 1e-9
    # the table of the test
    for x, y in ((1, 2), (-.7, 1.3), (2, -1)):
        for wind, left, right in ((good, 1, 1), (bad, -1, 1), (lambda x, y: (y * y, x), 2 * y, 1), (lambda x, y: (2 * x * y, x * x + 3 * y * y), 2 * x, 2 * x),
                                  (lambda x, y: (exp(y), x * exp(y) + 1), exp(y), exp(y)), (lambda x, y: (x * x * y, x * y * y), x * x, y * y)):
            got = slopes(wind, x, y)
            assert abs(got[0] - left) < 1e-6 and abs(got[1] - right) < 1e-6, (x, y, got)
    assert all(a > 0 and b > 0 for a, b in forward()), forward()
    # the wind in space and its hill x y z + y^2, by the straight way from 0
    def space(x, y, z):
        return y * z, x * z + 2 * y, x * y
    for x, y, z in ((1, 2, 3), (-1, .5, 2)):
        assert isclose(straight(space, (0, 0, 0), (x, y, z)), x * y * z + y * y)
    print('ok')
