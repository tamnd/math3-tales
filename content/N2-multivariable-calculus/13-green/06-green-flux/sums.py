"""The numbers of N2 13.6: along and across the sides of one square in several winds, and the two tests as limits."""
import sys
from fractions import Fraction as F
from math import cos, hypot, pi, sin
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from fields import across, along, sides

ONE = [(0, 0), (1, 0), (1, 1), (0, 1)]
WINDS = {
    'shear': lambda x, y: (y, 0),
    'spread': lambda x, y: (x, y),
    'turn': lambda x, y: (-y, x),
    'both': lambda x, y: (x - y, x + y),
    'pole': lambda x, y: (-y / (x * x + y * y), x / (x * x + y * y)),
}


def both_ways(wind, corners=None):
    """The sides of the field along the wind, and the sides across it."""
    c = corners or ONE
    return sides(wind, c), sides(across(wind), c)


def mixed(x, y):
    """The wind (x^2 - y, xy): its curl is y + 1, its divergence 3x."""
    return x * x - y, x * y


def small(h):
    """Circulation and flux of the small square with the corner (1, 1) and the side h, divided by its area."""
    h = F(h)
    c = [(1, 1), (1 + h, 1), (1 + h, 1 + h), (1, 1 + h)]
    return tuple(sum(v) / h ** 2 for v in both_ways(mixed, c))


if __name__ == '__main__':
    h = F(1, 2)
    assert both_ways(WINDS['shear']) == ([0, 0, -1, 0], [0, h, 0, -h])
    assert both_ways(WINDS['spread']) == ([h, h, -h, -h], [0, 1, 1, 0])
    assert both_ways(WINDS['turn']) == ([0, 1, 1, 0], [-h, -h, h, h])
    assert [small(k) for k in (1, F(1, 2), F(1, 10), F(1, 100))] == [
        (F(5, 2), F(9, 2)), (F(9, 4), F(15, 4)), (F(41, 20), F(63, 20)), (F(401, 200), F(603, 200))]
    # the wind round a pole: 2 pi along and 0 across each circle, and nothing at all round a square off the pole
    ring = lambda t: (2 * cos(t), 2 * sin(t))  # noqa: E731
    assert abs(along(WINDS['pole'], ring, 0, 2 * pi) - 2 * pi) < 1e-4 and abs(along(across(WINDS['pole']), ring, 0, 2 * pi)) < 1e-9
    for w in (WINDS['pole'], across(WINDS['pole'])):
        off = [(1, 1), (2, 1), (2, 2), (1, 2)]
        total = sum(along(w, lambda t, a=a, b=b: (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), 0, 1)
                    for a, b in zip(off, off[1:] + off[:1], strict=True))
        assert abs(total) < 1e-6
    # questions: (x^3, y^3) out of the unit square, (x - y, x + y), and the wind that blows straight away from a pole
    assert sum(both_ways(lambda x, y: (x ** 3, y ** 3))[1]) == 2
    a, b = both_ways(lambda x, y: (x - y, x + y))
    assert sum(a) == 2 and sum(b) == 2
    away = lambda x, y: (x / hypot(x, y) ** 2, y / hypot(x, y) ** 2)  # noqa: E731
    assert abs(along(across(away), ring, 0, 2 * pi) - 2 * pi) < 1e-4
    # the two arms of a small cross: how fast the wind turns the arm from west to east, and the arm from south to north
    def arms(w, x, y, h=1e-4):
        return (w(x + h, y)[1] - w(x - h, y)[1]) / (2 * h), -(w(x, y + h)[0] - w(x, y - h)[0]) / (2 * h)
    for name, (x, y), want in (('shear', (.5, .5), (0, -1)), ('pole', (1, 0), (-1, 1)), ('both', (0, 0), (1, 1)), ('spread', (0, 0), (0, 0))):
        assert all(abs(u - v) < 1e-6 for u, v in zip(arms(WINDS[name], x, y), want, strict=True))
    print('ok')
