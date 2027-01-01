"""What the tales of this chapter share: the sum along a walk, and the drawing of winds, walks and the hay farmer.

A wind is a function (x, y) -> (P, Q): P is the part to the east, Q the part to the north. A walk is a list of corners, or a function of the time.
"""
from fractions import Fraction as F
from itertools import pairwise
from math import hypot

from sheet import BLUE, INK, ORANGE

GRASS, EARTH, WATER, GREEN = '#dfe9cf', '#eadfc9', '#cfe3ee', '#4d7c5a'
FARMER = ('clara', dict(coat='#8a5a3c', hair='#c9a24a'))


def side(wind, a, b):
    """The exact sum of the wind along the straight way from a to b, for winds whose parts are polynomials of a degree of at most 5 (rule of Boole)."""
    dx, dy, total = b[0] - a[0], b[1] - a[1], F(0)
    for k, w in enumerate((7, 32, 12, 32, 7)):
        p, q = wind(a[0] + F(k, 4) * dx, a[1] + F(k, 4) * dy)
        total += F(w, 90) * (p * dx + q * dy)
    return total


def sides(wind, corners):
    return [side(wind, a, b) for a, b in zip(corners, corners[1:] + corners[:1], strict=True)]


def across(wind):
    """The wind (-Q, P). Its sum along a walk is the sum of the wind (P, Q) across the walk, out to the right hand."""
    def turned(x, y):
        p, q = wind(x, y)
        return -q, p
    return turned


def along(wind, path, t0, t1, n=2000):
    """The sum along a bent walk, by the rule of the midpoint. path(t) is a point."""
    total, h = 0.0, (t1 - t0) / n
    for k in range(n):
        (x0, y0), (x1, y1) = path(t0 + k * h), path(t0 + (k + 1) * h)
        p, q = wind(*path(t0 + (k + .5) * h))
        total += p * (x1 - x0) + q * (y1 - y0)
    return total


def shoelace(corners):
    """The cross products of the sides. Half of their sum is the area."""
    return [a[0] * b[1] - b[0] * a[1] for a, b in zip(corners, corners[1:] + corners[:1], strict=True)]


# ---- drawing
def vane(s, p, wind, x, y, k, colour=ORANGE, width=2.2, head=9):
    """The wind at (x, y) as an arrow that starts there. k is the length in map units of a wind of strength 1. No wind is a small ring."""
    u, v = wind(x, y)
    (x0, y0), (x1, y1) = p(float(x), float(y)), p(float(x + k * u), float(y + k * v))
    if hypot(x1 - x0, y1 - y0) < 1.5:
        s.ring(x0, y0, 3, colour=colour, width=1.5, dash='')
    else:
        s.dot(x0, y0, colour, 2.2)
        s.arrow(x0, y0, x1, y1, colour, width, head=head)


def step(s, a, b, colour=BLUE, width=3.5, at=.56, head=14, dash=''):
    """A straight piece of a walk from a to b on the sheet, with an arrow head near its middle."""
    s.line(*a, *b, colour, width, dash)
    length = hypot(b[0] - a[0], b[1] - a[1])
    c, d = (b[0] - a[0]) / length, (b[1] - a[1]) / length
    m = at * length + head / 2
    tip(s, (a[0] + m * c, a[1] + m * d), (c, d), colour, head)


def tip(s, place, way, colour=BLUE, head=14):
    """An arrow head with its tip at the place, in the direction of way (a unit vector on the sheet)."""
    (x, y), (c, d) = place, way
    s.poly([(x, y), (x - head * c - .5 * head * d, y - head * d + .5 * head * c), (x - head * c + .5 * head * d, y - head * d - .5 * head * c)], fill=colour)


def walk(s, points, colour=BLUE, width=3.5, closed=True, at=.56, head=14):
    for a, b in pairwise(points + (points[:1] if closed else [])):
        step(s, a, b, colour, width, at, head)


def bend(s, points, colour=BLUE, width=3.5, tips=(.5,), head=14):
    """A bent walk through many points on the sheet, with arrow heads at the given parts of the list."""
    s.curve(points, colour, width)
    for part in tips:
        k = max(1, min(len(points) - 1, round(part * (len(points) - 1))))
        (x0, y0), (x1, y1) = points[k - 1], points[k]
        length = hypot(x1 - x0, y1 - y0)
        c, d = (x1 - x0) / length, (y1 - y0) / length
        tip(s, (x1 + head / 2 * c, y1 + head / 2 * d), (c, d), colour, head)


def grass(s, x, y, colour=GREEN):
    for dx in (-4, 0, 4):
        s.line(x, y, x + dx, y - 9, colour, 1.3)


def wheel(s, x, y, size=1.0, flag=ORANGE):
    """The measuring wheel with its handle and its flag. (x, y) is the place where it touches the ground."""
    r = 13 * size
    s.ring(x, y - r, r, colour=INK, width=2.5, dash='')
    s.dot(x, y - r, INK, 2.5)
    s.line(x, y - r, x - 30 * size, y - 62 * size, '#8a5a2b', 3.5)
    s.line(x - 20 * size, y - 44 * size, x - 20 * size, y - 84 * size, INK, 1.8)
    s.poly([(x - 20 * size, y - 84 * size), (x + 4 * size, y - 77 * size), (x - 20 * size, y - 70 * size)], fill=flag)
