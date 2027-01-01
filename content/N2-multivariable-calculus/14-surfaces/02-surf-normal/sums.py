"""The numbers of N2 14.2: the pole square to two threads, its length, the board at the hole, and two places where the recipe gives no pole."""
from fractions import Fraction as F
from itertools import pairwise
from math import acos, cos, degrees, hypot, isclose, pi, sin, sqrt

HOLE = (2, 2)
PLACES = ((0, 0), (1, 2), (2, 2))
BOARD_STEPS = (F(1), F(1, 10), F(1, 100))
HAT_WAYS = ((1, 0, -1), (-1, 0, -1), (0, 1, -1), (0, -1, -1))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def arrows(u, v):
    """The velocities on the two threads of the round tent of height 4.5 - (u² + v²)/2."""
    return (1, 0, -u), (0, 1, -v)


def height(u, v):
    return F(9, 2) - F(u * u + v * v) / 2


def board(x, y):
    """The height of the board that is fixed square to the pole (2, 2, 1) at the place (2, 2, 1/2)."""
    return F(1, 2) - 2 * (x - 2) - 2 * (y - 2)


def area(a, b):
    """The parallelogram on two arrows: long side times height, and the height by Pythagoras."""
    shadow = dot(a, b) / sqrt(dot(a, a))
    return sqrt(dot(a, a)) * sqrt(dot(b, b) - shadow ** 2)


def ball(phi, theta, a=2):
    return a * sin(phi) * cos(theta), a * sin(phi) * sin(theta), a * cos(phi)


def ball_arrows(phi, theta, a=2):
    return (a * cos(phi) * cos(theta), a * cos(phi) * sin(theta), -a * sin(phi)), (-a * sin(phi) * sin(theta), a * sin(phi) * cos(theta), 0)


if __name__ == '__main__':
    a, b = arrows(*HOLE)
    assert (a, b) == ((1, 0, -2), (0, 1, -2))
    # the candidates of the table
    table = {(0, 0, 1): (-2, -2), (1, 1, 0): (1, 1), (2, 2, 1): (0, 0), (-2, -2, -1): (0, 0)}
    for n, products in table.items():
        assert (dot(a, n), dot(b, n)) == products
    # only the multiples of (2, 2, 1) are square to both: a search over all small whole numbers
    found = [(p, q, r) for p in range(-6, 7) for q in range(-6, 7) for r in range(-6, 7) if dot(a, (p, q, r)) == dot(b, (p, q, r)) == 0]
    assert all(n == (2 * n[2], 2 * n[2], n[2]) for n in found) and len(found) == 7
    # each way over the cloth is square to the pole
    for s in range(-3, 4):
        for t in range(-3, 4):
            way = tuple(s * x + t * y for x, y in zip(a, b, strict=True))
            assert dot(way, (2, 2, 1)) == 0
    # the recipe, and its length as an area
    assert cross(a, b) == (2, 2, 1) and cross(b, a) == (-2, -2, -1)
    assert hypot(2, 2, 1) == 3 and isclose(area(a, b), 3)
    assert dot(a, a) == dot(b, b) == 5 and dot(a, b) == 4 and F(5) - F(16, 5) == F(9, 5) and 5 * F(9, 5) == 9
    for (u, v), length in zip(PLACES, (1, 2.449, 3), strict=True):
        n = cross(*arrows(u, v))
        assert n == (u, v, 1) and abs(hypot(*n) - length) < 5e-4 and isclose(area(*arrows(u, v)), hypot(*n))
        # a small piece of the real tent, from four corners, divided by its ground
        h = F(1, 1000)
        corner = [(float(u + i), float(v + j), float(height(u + i, v + j))) for i, j in ((0, 0), (h, 0), (0, h))]
        sides = [tuple(x - y for x, y in zip(c, corner[0], strict=True)) for c in corner[1:]]
        assert abs(hypot(*cross(*sides)) / float(h * h) - hypot(*n)) < 2e-3
    # area² = a² b² - (a·b)² for many arrows
    some = [(1, 2, 3), (-2, 0, 5), (4, -1, 1), (0, 3, -2), (1, 1, 1)]
    for p, q in pairwise(some):
        n = cross(p, q)
        assert dot(n, n) == dot(p, p) * dot(q, q) - dot(p, q) ** 2 and dot(n, p) == dot(n, q) == 0
    # the board and the cloth
    for h, gap, each in zip(BOARD_STEPS, (F(1, 2), F(1, 200), F(1, 20000)), (F(1, 2), F(1, 20), F(1, 200)), strict=True):
        assert board(2 + h, 2) - height(2 + h, 2) == gap == h * h / 2 and gap / h == each
        x, y, z = 2 + h, 2, board(2 + h, 2)
        assert 2 * (x - 2) + 2 * (y - 2) + (z - F(1, 2)) == 0
    assert [board(2 + h, 2) for h in BOARD_STEPS] == [F(-3, 2), F(3, 10), F(48, 100)]
    assert [height(2 + h, 2) for h in BOARD_STEPS] == [-2, F(59, 200), F(47995, 100000)]
    # the ball of radius 2: the pole is 2 sin φ times the place, its length 4 sin φ
    for i in range(1, 30):
        phi, theta = i / 10, i / 7
        n = cross(*ball_arrows(phi, theta))
        place = ball(phi, theta)
        assert all(isclose(x, 2 * sin(phi) * y, abs_tol=1e-12) for x, y in zip(n, place, strict=True)) and isclose(hypot(*n), 4 * sin(phi), abs_tol=1e-12)
    assert hypot(*cross(*ball_arrows(0, 1))) == 0 and hypot(*cross(*ball_arrows(pi, 1))) < 1e-12
    # the area of the board is the length of the pole with last number 1, for its shadow on the ground is one square
    assert all(cross(*arrows(u, v))[2] == 1 for u, v in PLACES)
    # the gap in every direction
    assert all(board(2 + h, 2 + k) - height(2 + h, 2 + k) == (h * h + k * k) / 2 for h in BOARD_STEPS for k in BOARD_STEPS)
    assert isclose(hypot(*cross(*ball_arrows(pi / 2, 1))), 4) and isclose(4 * sin(pi / 6), 2)
    # the hat: no pole is square to all four ways
    assert [n for n in found if all(dot(n, w) == 0 for w in HAT_WAYS)] == [(0, 0, 0)]
    grid = [(p, q, r) for p in range(-9, 10) for q in range(-9, 10) for r in range(-9, 10)]
    assert [n for n in grid if all(dot(n, w) == 0 for w in HAT_WAYS)] == [(0, 0, 0)]
    # the flat square with crowded threads
    assert cross((3 * 0 ** 2, 0, 0), (0, 1, 0)) == (0, 0, 0) and cross((3 * F(1, 2) ** 2, 0, 0), (0, 1, 0)) == (0, 0, F(3, 4))
    # the questions: z = u² - v² at (1, 1), and the wall of radius 2
    n = cross((1, 0, 2), (0, 1, -2))
    assert n == (-2, 2, 1) and hypot(*n) == 3
    t = .9
    n = cross((-2 * sin(t), 2 * cos(t), 0), (0, 0, 1))
    assert all(isclose(x, y, abs_tol=1e-12) for x, y in zip(n, (2 * cos(t), 2 * sin(t), 0), strict=True))
    assert round(degrees(acos(1 / 3))) == 71 and round(1 / cos(acos(1 / 3)), 9) == 3
    print('ok')
