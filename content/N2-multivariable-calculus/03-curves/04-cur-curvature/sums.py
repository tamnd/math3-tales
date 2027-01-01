"""The numbers of N2 3.4: how far an arrow turns in each metre, discs in the bend y = x^2, the circle through three near points, and the sign."""
from math import asinh, atan, hypot, isclose, pi, sqrt


def walked(t):
    """The length of y = x^2 from x = 0 to x = t."""
    return t * sqrt(1 + 4 * t * t) / 2 + asinh(2 * t) / 4


def turn(a, b):
    """The angle by which the arrow of y = x^2 turns from x = a to x = b, and the metres between."""
    return atan(2 * b) - atan(2 * a), walked(b) - walked(a)


def bend(x):
    """The bend number of y = x^2."""
    return 2 / (1 + 4 * x * x) ** 1.5


def disc(r, x):
    """The height of the edge of a disc of radius r that lies at the lowest point."""
    return r - sqrt(r * r - x * x)


def through_three(h, x=.5):
    """The radius and the middle of the circle through the places x - h, x, x + h of y = x^2."""
    (ax, ay), (bx, by), (cx, cy) = ((v, v * v) for v in (x - h, x, x + h))
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    a, b, c = ax * ax + ay * ay, bx * bx + by * by, cx * cx + cy * cy
    ux, uy = (a * (by - cy) + b * (cy - ay) + c * (ay - by)) / d, (a * (cx - bx) + b * (ax - cx) + c * (bx - ax)) / d
    return hypot(ux - ax, uy - ay), ux, uy


def side(x):
    """The bend number with its sign for y = x^3 - x, walked from left to right."""
    return 6 * x / (1 + (3 * x * x - 1) ** 2) ** 1.5


if __name__ == '__main__':
    table = [tuple(round(v, 4) for v in turn(a, b)) for a, b in ((-.1, .1), (-.01, .01), (.4, .6), (.49, .51))]
    print(table, [round(t / m, 4) for t, m in (turn(a, b) for a, b in ((-.1, .1), (-.01, .01), (.4, .6), (.49, .51)))])
    assert bend(0) == 2 and isclose(bend(.5), 1 / sqrt(2)) and round(bend(.5), 3) == .707 and round(bend(2), 3) == .029
    assert all(isclose(t / m, bend(x), abs_tol=1e-4) for x in (0, .5, 1) for t, m in [turn(x - .001, x + .001)])
    assert [round(disc(r, .1), 4) for r in (.3, .5, 1)] == [.0172, .0101, .005]
    # a disc of radius r goes to the bottom without touching the sides before exactly if r <= 1/2: x^2 + (x^2 - r)^2 >= r^2 means x^2 >= 2r - 1
    assert all((min(x * x + (x * x - r) ** 2 - r * r for x in (k / 1000 for k in range(1, 1000))) >= 0) == (r <= .5) for r in (.3, .5, .6, 1))
    # a board that touches at (1/2, 1/4) from inside has its middle on the line across the wall there: 1/sqrt(2) is the largest radius that fits
    def fits(r):
        x0, y0 = .5 - r / sqrt(2), .25 + r / sqrt(2)
        return min(hypot(x - x0, x * x - y0) for x in (k / 1000 for k in range(-1500, 1501))) >= r - 1e-9
    assert fits(.5) and fits(1 / sqrt(2)) and not fits(.72) and not fits(1)
    # x^4 has the bend number 0 at 0 and a positive one on both sides
    flat = lambda x: 12 * x * x / (1 + 16 * x**6) ** 1.5
    assert flat(0) == 0 and flat(-.1) > 0 and flat(.1) > 0
    # the disc with the middle (0, 3/4) touches at (1/2, 1/4) and (-1/2, 1/4) and nowhere goes through the bend
    r = hypot(.5, .5)
    assert round(r, 3) == .707 and min(hypot(x, x * x - .75) for x in (k / 1000 for k in range(-1500, 1501))) >= r - 1e-9
    assert [round(through_three(h)[0], 4) for h in (.5, .3, .1)] == [1.4252, 1.4156, 1.4142]
    assert all(isclose(u, v, abs_tol=1e-3) for u, v in zip(through_three(.01), (sqrt(2), -.5, 1.25), strict=True))
    # the circle with the middle (-1/2, 5/4) is crossed by the bend at (1/2, 1/4): outside on one side and inside on the other
    far = lambda x: hypot(x + .5, x * x - 1.25) - sqrt(2)
    assert far(.4) * far(.6) < 0 and far(.6) > 0
    assert [round(side(x), 2) for x in (-1, -1 / sqrt(3), 0, 1 / sqrt(3), 1)] == [-.54, -3.46, 0, 3.46, .54]
    # questions: ln x at 1, and the oval (2 cos t, sin t) at its two kinds of ends
    oval = lambda s, c: 2 / (4 * s * s + c * c) ** 1.5
    assert oval(0, 1) == 2 and oval(1, 0) == .25 and isclose(1 / 2**1.5, 1 / (2 * sqrt(2))) and round(2 * sqrt(2), 2) == 2.83
    assert isclose(2 * pi / (2 * pi * 4), .25)
    print('ok')
