"""The numbers of A1 8.1: a map on rubber, five arrows, and the arrows that do not turn."""
from math import atan2, cos, degrees, hypot, radians, sin

A = ((2, 1), (1, 2))
TOWN = {'bakery': (1, 0), 'post': (0, 1), 'pond': (2, 1), 'station': (1, 1), 'bridge': (1, -1)}
MIRROR, SHADOW, PUSH, TURN = ((1, 0), (0, -1)), ((1, 0), (0, 0)), ((1, 1), (0, 1)), ((0, -1), (1, 0))


def go(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def angle(v):
    return degrees(atan2(v[1], v[0]))


def circle(m, n=360):
    """The images of n unit arrows, one for each step of the circle."""
    return [go(m, (cos(radians(360 * k / n)), sin(radians(360 * k / n)))) for k in range(n)]


def lines(m, n=1800):
    """The angles from 0 to 180 degrees, in steps of a tenth, at which the line of the arrow is kept or the arrow is destroyed."""
    out = []
    for k in range(n):
        v = cos(radians(k / 10)), sin(radians(k / 10))
        w = go(m, v)
        if abs(v[0] * w[1] - v[1] * w[0]) < 1e-9:
            out.append(k / 10)
    return out


if __name__ == '__main__':
    image = {k: go(A, v) for k, v in TOWN.items()}
    assert image == {'bakery': (2, 1), 'post': (1, 2), 'pond': (5, 4), 'station': (3, 3), 'bridge': (1, -1)}
    assert image['bakery'] == TOWN['pond']  # the way to the bakery on the rubber map ends in the pond
    turned = {k: round(angle(image[k]) - angle(v), 1) for k, v in TOWN.items()}
    assert turned == {'bakery': 26.6, 'post': -26.6, 'pond': 12.1, 'station': 0, 'bridge': 0}
    assert hypot(*image['bridge']) == hypot(*TOWN['bridge'])
    # the test: both entries must grow by the same factor
    assert (5 / 2, 4 / 1) == (2.5, 4) and go(A, (2, 2)) == (6, 6) and go(A, (-2, -2)) == (-6, -6)
    # among all directions, only two lines are kept
    assert lines(A) == [45, 135]
    assert lines(MIRROR) == [0, 90] == lines(SHADOW) and lines(PUSH) == [0] and lines(TURN) == []
    assert go(MIRROR, (0, 1)) == (0, -1) and go(SHADOW, (0, 1)) == (0, 0) and go(PUSH, (0, 1)) == (1, 1)
    # the same arrow in other machines
    twice = tuple(go(A, c) for c in A)  # A is symmetric, so its rows are its columns
    assert twice == ((5, 4), (4, 5)) and go(twice, (1, 1)) == (9, 9) and go(((3, 1), (1, 3)), (1, 1)) == (4, 4)
    back = ((2 / 3, -1 / 3), (-1 / 3, 2 / 3))
    assert all(abs(x - 1 / 3) < 1e-12 for x in go(back, (1, 1))) and all(abs(x - y) < 1e-12 for x, y in zip(go(back, (5, 4)), (2, 1), strict=True))
    # think about it: the machine 5I keeps every line, and the bridge under two maps
    assert len(lines(((5, 0), (0, 5)))) == 1800 and go(twice, (1, -1)) == (1, -1)
    print('ok')
