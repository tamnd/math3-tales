"""The numbers of N2 16.1: a rope, a bed, a net and a box, each counted at its edge and inside, and the four corners of a bed."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, cos, isclose, pi, sin

ROPE = ((-1, -1), (-1, 0), (0, 0), (1, 0), (1, 1))
DETOUR = ((-1, -1), (0, -1), (1, -1), (1, 0), (1, 1))
SIDES = (F(0), F(3), F(-2), F(0))  # bottom, right, top, left of the bed 2 by 1 in the wind (y^2, 3xy), counterclockwise
CORNERS = ((0, 0), (2, 0), (2, 1), (0, 1))


def height(x, y):
    def p(t):
        return 3 * t - t**3
    return 1200 + 100 * (p(x) + p(y))


def climbs(way):
    return [height(*b) - height(*a) for a, b in zip(way, way[1:], strict=False)]


def walk(field, place, n):
    """The sum of the field along the curve place(t), t from 0 to 1, with the middle of each small step."""
    total = 0
    for k in range(n):
        a, b, m = place(k / n), place((k + 1) / n), place((k + .5) / n)
        total += sum(f * (q - p) for f, p, q in zip(field(*m), a, b, strict=True))
    return total


if __name__ == '__main__':
    assert [height(*q) for q in ROPE] == [800, 1000, 1200, 1400, 1600]
    assert climbs(ROPE) == [200] * 4 and sum(climbs(ROPE)) == 800
    assert climbs(DETOUR) == [200, 200, 200, 200] and height(1, -1) == 1200
    # a way that also falls: out to the east of the pass and back
    fall = ((-1, -1), (0, -1), (0, 0), (0, 1), (-1, 1), (0, 1), (1, 1))
    assert climbs(fall) == [200, 200, 200, -200, 200, 200] and sum(climbs(fall)) == 800
    # the bed: each side as an exact integral, and with small steps
    assert SIDES == (0, 2 * 3 * F(1, 2), -2 * 1, 0) and sum(SIDES) == 1

    def wind(x, y):
        return y * y, 3 * x * y
    ends = [(CORNERS[k], CORNERS[(k + 1) % 4]) for k in range(4)]
    for (a, b), value in zip(ends, SIDES, strict=True):
        assert isclose(walk(wind, lambda t, a=a, b=b: (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), 400), value, abs_tol=1e-9)
    n = 200
    inside = sum(3 * y - 2 * y for y in ((j + .5) / n for j in range(n))) / n * 2
    assert isclose(inside, 1)
    # the net on the hoop: along the hoop, and through the net with the turning (1, 1, 1) and the pole (2x, 2y, 1)
    hoop = walk(lambda x, y, z: (z, x, y), lambda t: (cos(2 * pi * t), sin(2 * pi * t), 0.), 4000)
    assert isclose(hoop, pi, rel_tol=1e-5)
    net = sum((2 * r * cos(w) + 2 * r * sin(w) + 1) * r for r in ((i + .5) / 200 for i in range(200)) for w in (2 * pi * (k + .5) / 200 for k in range(200)))
    assert isclose(net * 2 * pi / 40000, pi, rel_tol=1e-9)
    # the box with side 1 in the stream (x, y, z): three sides let 1 out each, three let nothing through
    assert sum(1 * 1 for _ in range(3)) + sum(-0 for _ in range(3)) == 3 == 3 * 1
    # the same field walked along a hoop: nothing
    assert abs(walk(lambda x, y, z: (x, y, z), lambda t: (cos(2 * pi * t), sin(2 * pi * t), .5), 500)) < 1e-9
    # the corners: each is once the end of a side and once the start of one
    count = {q: [0, 0] for q in CORNERS}
    for a, b in ends:
        count[b][0] += 1
        count[a][1] -= 1
    assert all(v == [1, -1] for v in count.values())
    assert [comb(3, k) for k in range(4)] == [1, 3, 3, 1] and len(list(combinations(range(4), 2))) == 6
    assert comb(5, 2) == 10 and [n for n in range(1, 50) if comb(n, 2) == n] == [3]
    # question 1: G(x) = x^3 on [1, 2]
    assert 2**3 - 1**3 == 7 and isclose(sum(3 * (1 + (k + .5) / 1000)**2 for k in range(1000)) / 1000, 7, rel_tol=1e-6)
    print('ok')
