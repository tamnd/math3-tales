"""The numbers of N2 14.3: boards on a piece of cloth, the whole round tent, a ball in equal slices, and the folded lantern."""
from math import atan, cos, degrees, hypot, isclose, pi, sin, sqrt

CORNERS = 8
LAYERS = (1, 4, 16, 64)
CUTS = (1, 2, 4, 10, 100)
RINGS = (.5, 1.5, 2.5)
TENT = 2 * pi / 3 * (10 * sqrt(10) - 1)


def pole(u, v):
    """The length of the pole (u, v, 1) of the round tent."""
    return sqrt(1 + u * u + v * v)


def boards(n):
    """The cloth over the square from (1, 1) to (2, 2), with n times n boards, each with its pole at the corner nearest to the mast."""
    h = 1 / n
    return sum(pole(1 + i * h, 1 + j * h) for i in range(n) for j in range(n)) * h * h


def ring(r):
    """Ground and cloth of a ring of width 1 whose middle is at the distance r."""
    return 2 * pi * r, 2 * pi * r * sqrt(1 + r * r)


def ring_points(m, n, k):
    """The m corners on ring k of the lantern with n layers, radius 1 and height 1."""
    return [(cos(2 * pi * (i + k % 2 / 2) / m), sin(2 * pi * (i + k % 2 / 2) / m), k / n) for i in range(m)]


def triangles(m, n):
    out = []
    for k in range(n):
        low, high = ring_points(m, n, k), ring_points(m, n, k + 1)
        for i in range(m):
            if k % 2 == 0:
                out += [(low[i], low[(i + 1) % m], high[i]), (high[i], high[(i + 1) % m], low[(i + 1) % m])]
            else:
                out += [(low[i], low[(i + 1) % m], high[(i + 1) % m]), (high[i], high[(i + 1) % m], low[i])]
    return out


def area(p, q, r):
    a, b = (tuple(y - x for x, y in zip(p, c, strict=True)) for c in (q, r))
    return hypot(a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]) / 2


def lantern(m, n):
    """2 m n triangles, each with the base 2 sin(π/m); the middle of the base lies 1 - cos(π/m) inside the wall."""
    return 2 * m * n * sin(pi / m) * hypot(1 / n, 1 - cos(pi / m))


if __name__ == '__main__':
    # boards on one piece
    assert [round(boards(n), 2) for n in CUTS] == [1.73, 2.05, 2.21, 2.30, 2.36]
    n = 400
    exact = sum(pole(1 + (i + .5) / n, 1 + (j + .5) / n) for i in range(n) for j in range(n)) / n ** 2
    assert round(exact, 3) == 2.366 and abs(boards(1000) - exact) < 1e-3
    # a slanted flat board of ground 1 by 1 and slope 2: one side stays, the other is √5
    assert isclose(hypot(-2, 0, 1), sqrt(5))
    # the whole tent
    rows = [ring(r) for r in RINGS]
    assert [round(g, 2) for g, _ in rows] == [3.14, 9.42, 15.71] and [round(c, 2) for _, c in rows] == [3.51, 16.99, 42.29]
    assert [round(sqrt(1 + r * r), 3) for r in RINGS] == [1.118, 1.803, 2.693]
    assert round(sum(g for g, _ in rows), 2) == round(9 * pi, 2) == 28.27 and round(sum(c for _, c in rows), 1) == 62.8
    n = 200000
    total = sum(ring(3 * (i + .5) / n)[1] * 3 / n for i in range(n))
    assert isclose(total, TENT, rel_tol=1e-9) and round(TENT, 1) == 64.1
    # the ball: each strip is 2πa times its height, and the whole is 4πa²
    a = 2
    for i in range(5):
        top, low = a - i * .8, a - (i + 1) * .8
        t0, t1 = (pi / 2 - atan(h / sqrt(max(a * a - h * h, 1e-30))) for h in (top, low))
        n = 20000
        strip = sum(2 * pi * a * a * sin(t0 + (t1 - t0) * (j + .5) / n) * (t1 - t0) / n for j in range(n))
        assert isclose(strip, 2 * pi * a * .8, rel_tol=1e-6)
    assert round(4 * pi * a * a, 1) == 50.3 and round(4 * pi, 2) == 12.57 and round(2 * pi * a * .8, 2) == 10.05
    # the lantern, by the formula and by adding real triangles
    for n, words in zip(LAYERS, (6.14, 6.40, 9.65, 30.45), strict=True):
        assert round(lantern(CORNERS, n), 2) == words and len(triangles(CORNERS, n)) == 16 * n
        assert isclose(sum(area(*t) for t in triangles(CORNERS, n)), lantern(CORNERS, n))
    assert all(isclose(hypot(x, y), 1) for t in triangles(8, 4) for x, y, _ in t)
    assert round(2 * pi, 2) == 6.28
    # one triangle of 16 layers
    base, inside, high = 2 * sin(pi / 8), 1 - cos(pi / 8), 1 / 16
    slant = hypot(inside, high)
    assert (round(base, 3), round(inside, 3), round(high, 4), round(slant, 4)) == (.765, .076, .0625, .0985)
    assert round(base * slant / 2, 4) == .0377 and round(256 * base * slant / 2, 2) == 9.65 and round(degrees(atan(inside / high))) == 51
    assert round(256 * base * high / 2, 2) == 6.12 and round(base * high / 2, 4) == .0239
    # the pole from one corner of a piece to the next
    assert [round(pole(c, c), 3) for c in (1, 1.1, 1.01)] == [1.732, 1.849, 1.744]
    # n = m²: the way in is π²/2 times the height of a layer
    assert round(pi ** 2 / 2, 2) == 4.93 and round(hypot(1, pi ** 2 / 2), 2) == 5.04 and round(2 * pi * hypot(1, pi ** 2 / 2), 1) == 31.6
    assert round(degrees(atan(inside * 64))) == 78
    # more corners and more layers together
    table = {10: (6.88, 30.9, 302.6), 100: (6.29, 31.6, 3099.9), 1000: (6.28, 31.6, 31006.2)}
    for m, (one, two, three) in table.items():
        assert (round(lantern(m, m), 2), round(lantern(m, m * m), 1), round(lantern(m, m ** 3), 1)) == (one, two, three)
    assert isclose(lantern(10 ** 5, 10 ** 10), 2 * pi * sqrt(1 + pi ** 4 / 4), rel_tol=1e-6)
    assert round(lantern(8, 3), 4) == 6.2806
    # the questions: the hat of slope 1 and radius 2, and the tyre
    n = 1000
    hat = sum(2 * pi * r * sqrt(2) * 2 / n for r in ((i + .5) * 2 / n for i in range(n)))
    assert isclose(hat, 4 * sqrt(2) * pi) and round(hat, 2) == 17.77 and isclose(hat / sqrt(2), 4 * pi)
    print('ok')
