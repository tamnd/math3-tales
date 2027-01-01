"""The numbers of N2 3.6: a hut one pole wide between a rope inside and a rope outside, the rope in steps, the walk along the wall, angles as lengths."""
from fractions import Fraction as F
from math import acos, cos, degrees, hypot, isclose, pi, radians, sin, sqrt, tan

CORNERS = (6, 12, 24, 48, 96)


def inside(n):
    """The rope through n nails at equal distances in the wall of a hut that is 1 wide."""
    return n * sin(radians(180 / n))


def outside(n):
    """The rope round n posts, each straight piece touching the wall."""
    return n * tan(radians(180 / n))


def doubled(i, o):
    """Both ropes for twice as many corners, without sine and tangent."""
    new = 2 * i * o / (i + o)
    return sqrt(i * new), new


def stair(level):
    """The corners of the rope in steps round a quarter of the hut (radius 1/2), after pushing in the corners level times."""
    cuts = sorted([cos(k * pi / 2 / 2**level) / 2 for k in range(2**level + 1)], reverse=True)
    points = [(cuts[0], 0.0)]
    for x0, x1 in zip(cuts, cuts[1:], strict=False):
        y = sqrt(max(0, .25 - x1 * x1))
        points += [(x0, y), (x1, y)]
    return points


if __name__ == '__main__':
    # the rope, added piece by piece from the corners themselves
    for n in CORNERS:
        place = lambda k, r, n=n: (r * cos(2 * pi * k / n), r * sin(2 * pi * k / n))
        for r, rope in ((.5, inside(n)), (.5 / cos(pi / n), outside(n))):
            assert isclose(sum(hypot(*(u - v for u, v in zip(place(k, r), place(k + 1, r), strict=True))) for k in range(n)), rope)
    assert [f'{inside(n):.4f}' for n in CORNERS] == ['3.0000', '3.1058', '3.1326', '3.1394', '3.1410']
    assert [f'{outside(n):.4f}' for n in CORNERS] == ['3.4641', '3.2154', '3.1597', '3.1461', '3.1427']
    gaps = [outside(n) - inside(n) for n in CORNERS]
    print([f'{g:.4f}' for g in gaps], [round(a / b, 2) for a, b in zip(gaps, gaps[1:], strict=False)])
    assert [f'{g:.4f}' for g in gaps] == ['0.4641', '0.1096', '0.0270', '0.0067', '0.0017']
    i, o = 3.0, 2 * sqrt(3)
    for n in CORNERS:
        assert isclose(i, inside(n)) and isclose(o, outside(n)) and i < pi < o
        i, o = doubled(i, o)
    assert round(2 * 3 * 3.4641 / 6.4641, 4) == 3.2154 and round(sqrt(3 * 3.2154), 4) == 3.1058
    # four more doublings after 96: with 1536 corners both lengths begin with 3.14159, with 768 not yet
    begin = lambda n: [f'{v:.9f}'[:7] for v in (inside(n), outside(n))]
    assert 96 * 2**4 == 1536 and begin(1536) == ['3.14159'] * 2 and begin(768) != ['3.14159'] * 2
    # the triangles over the string: half the height times the string, and this comes to the floor
    triangles = lambda n: n * sin(2 * pi / n) / 8
    assert all(isclose(triangles(n), cos(pi / n) / 2 * inside(n) / 2) for n in CORNERS) and isclose(triangles(10**6), pi / 4)
    assert isclose(sin(radians(30)) / 2, 1 / 4) and round(4 - 3.14159, 2) == .86
    assert round(tan(radians(30)), 4) == .5774
    assert F(223, 71) == 3 + F(10, 71) and F(223, 71) < inside(96) and outside(96) < F(22, 7)
    assert round(223 / 71, 4) == 3.1408 and round(22 / 7, 4) == 3.1429
    # the floor: the outer polygon has the area 1/4 of its rope, and the hut 1/4 of its wall
    assert all(isclose(n * (tan(pi / n) / 2 * .5), outside(n) / 4) for n in CORNERS) and isclose(pi * .25, pi / 4)
    # the rope in steps stays 4 and comes as near as one likes
    for level in range(1, 9):
        p = stair(level)
        assert isclose(4 * sum(abs(a - c) + abs(b - d) for (a, b), (c, d) in zip(p, p[1:], strict=False)), 4)
    far = [max(hypot(*q) - .5 for q in stair(level)) for level in range(9)]
    print([round(f, 3) for f in far])
    assert far == sorted(far, reverse=True) and far[-1] < .003
    # walking along the wall: speed 1/2 for the time 2 pi, and the first zero of the cosine from its series
    steps = 1000
    assert isclose(sum(hypot(sin(k), cos(k)) / 2 for k in range(steps)) * 2 * pi / steps, pi)
    series = lambda x: sum((-1) ** k * x ** (2 * k) / prod for k, prod in enumerate(factorials))
    factorials = [1]
    for k in range(1, 15):
        factorials.append(factorials[-1] * (2 * k - 1) * (2 * k))
    low, high = 1.0, 2.0
    for _ in range(50):
        low, high = ((low + high) / 2, high) if series((low + high) / 2) > 0 else (low, (low + high) / 2)
    assert isclose(2 * low, pi, abs_tol=1e-12)
    assert round(degrees(1), 1) == 57.3 and [round(radians(d), 3) for d in (360, 180, 90, 60)] == [6.283, 3.142, 1.571, 1.047]
    assert round(acos(.6), 3) == .927 and round(degrees(acos(.6))) == 53
    # questions: a quarter of a circle of radius 3, the square inside, a rope 0.1 away from the wall
    assert round(3 * pi / 2, 2) == 4.71 and round(inside(4), 4) == 2.8284 and isclose(outside(4), 4)
    assert round(2 * pi * .1, 2) == .63
    print('ok')
