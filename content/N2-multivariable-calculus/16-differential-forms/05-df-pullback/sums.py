"""The numbers of N2 16.5: the round map at r = 2, a piece of ring, two clocks on one road, the glass turned over, two orders."""
from math import atan2, cos, isclose, pi, sin

R, C, S = 2, .6, .8
W = atan2(S, C)
TILE = .1


def polar(r, w):
    return r * cos(w), r * sin(w)


def push(f, at, step, h=1e-6):
    """Where a step on the table leads on the mountain: numbers from two places close to each other."""
    a, b = f(*(p + h * q for p, q in zip(at, step, strict=True))), f(*(p - h * q for p, q in zip(at, step, strict=True)))
    return tuple((p - q) / 2 / h for p, q in zip(a, b, strict=True))


def area(u, v):
    return u[0] * v[1] - u[1] * v[0]


def bites(road, n=4000):
    """y dx + x dy along road(t), 0 to 1, each bite served in its middle."""
    total = 0
    for k in range(n):
        (a, b), (c, d), (x, y) = road(k / n), road((k + 1) / n), road((k + .5) / n)
        total += y * (c - a) + x * (d - b)
    return total


if __name__ == '__main__':
    e, w = push(polar, (R, W), (1, 0)), push(polar, (R, W), (0, 1))
    assert all(isclose(p, q, abs_tol=1e-8) for p, q in zip((*e, *w), (.6, .8, -1.6, 1.2), strict=True)) and isclose(R * C, 1.2) and isclose(R * S, 1.6)
    assert isclose(.6 * 1.2 - -1.6 * .8, 2) and isclose(.6 * 1.2, .72) and isclose(1.6 * .8, 1.28) and isclose(area(e, w), R, rel_tol=1e-8)
    # the piece of ring: exact, and by the form
    assert isclose(((R + TILE)**2 - R * R) / 2 * TILE, .0205) and isclose(R * TILE**2, .02)
    assert isclose(pi * (4 - 1), 9.42, abs_tol=.005) and isclose(2 * pi, 6.28, abs_tol=.005)
    n = 3000
    assert isclose(sum((1 + (k + .5) / n) / n for k in range(n)) * 2 * pi, 3 * pi)
    # two clocks
    assert isclose(bites(lambda t: (t, t * t)), 1, rel_tol=1e-6) and isclose(bites(lambda u: (u * u, u**4)), 1, rel_tol=1e-6)
    assert (.5, .25) == (.5, .5**2) and (.5**2, .5**4) == (.25, .0625)
    # the glass
    glass = (push(lambda x, y: (-x, y), (1, 1), (1, 0)), push(lambda x, y: (-x, y), (1, 1), (0, 1)))
    assert isclose(area(*glass), -1)
    # the two orders for x^2 y
    x, y = R * C, R * S
    assert isclose(2 * x * y, 3.84) and isclose(x * x, 1.44)
    there = tuple(3.84 * p + 1.44 * q for p, q in ((.6, .8), (-1.6, 1.2)))
    here = (3 * R * R * C * C * S, R**3 * (C**3 - 2 * C * S * S))
    assert all(isclose(p, q) for p, q in zip(there, here, strict=True)) and isclose(here[0], 3.456) and isclose(here[1], -4.416)
    h = 1e-6

    def f(r, w):
        return (r * cos(w))**2 * r * sin(w)
    assert isclose((f(R + h, W) - f(R - h, W)) / 2 / h, 3.456, rel_tol=1e-6) and isclose((f(R, W + h) - f(R, W - h)) / 2 / h, -4.416, rel_tol=1e-6)
    # questions
    assert area((1, 1), (1, -1)) == -2
    u, v = 1.3, .7
    a = push(lambda u, v: (u * u, u * v), (u, v), (1, 0)), push(lambda u, v: (u * u, u * v), (u, v), (0, 1))
    assert isclose(u * u * a[0][1], u * u * v) and isclose(u * u * a[1][1], u**3)
    print('ok')
