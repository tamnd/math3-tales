"""The numbers of A1 7.8: the knob, the hundred directions, the pond and the curved gate."""
from math import cos, isclose, pi, radians

POND = [[2, 1], [.5, 1.5]]
FOURS = [[[2, 0], [0, 2]], [[4, 0], [0, 1]], [[1, 3], [0, 4]]]
KNOB = {.5: (.5, .25, .125), 1: (1, 1, 1), 2: (2, 4, 8), 3: (3, 9, 27)}
STREETS = (0, 1, 2, 3)


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def cells(k):
    """The squares with side 1/k that meet the disk with radius 1, and for each if it lies inside."""
    out = []
    for a in range(-k, k):
        for b in range(-k, k):
            near = min(a * a, (a + 1) ** 2) + min(b * b, (b + 1) ** 2)
            far = max(a * a, (a + 1) ** 2) + max(b * b, (b + 1) ** 2)
            if near < k * k:
                out.append((a, b, far <= k * k))
    return out


def bounds(k):
    """The area of the squares inside, and of all squares that meet the disk."""
    c = cells(k)
    return sum(w for *_, w in c) / k ** 2, len(c) / k ** 2


def local(y, h):
    """How many times larger a square with side h at the height y becomes under (x, y) to (x, y squared)."""
    return h * ((y + h) ** 2 - y ** 2) / h ** 2


if __name__ == '__main__':
    for s, row in KNOB.items():
        assert row == (s, s ** 2, s ** 3)
    assert isclose(.9 ** 2, .81) and isclose(.9 ** 3, .729) and round(.9 ** 10, 2) == .35
    assert round(100 * .9 ** 100, 4) == .0027 and 1 / .9 ** 100 > 37_000
    assert det(POND) == 2.5 and round(pi, 2) == 3.14 and round(2.5 * pi, 2) == 7.85
    assert bounds(2) == (1, 4) and bounds(5) == (2.4, 3.52) and bounds(10) == (2.76, 3.44)
    inner, outer = bounds(50)
    assert (round(inner, 2), round(outer, 2)) == (3.06, 3.21)
    assert [(round(2.5 * a, 2), round(2.5 * b, 2)) for a, b in map(bounds, (2, 5, 10, 50))] == [(2.5, 10), (6, 8.8), (6.9, 8.6), (7.64, 8.02)]
    gaps = [b - a for a, b in map(bounds, (5, 10, 50))]
    assert [round(g, 2) for g in gaps] == [1.12, .68, .15]
    assert all(det(m) == 4 for m in FOURS)
    assert 2 * 3 * 0 == 0 and 2 * 3 == 6
    for y in (.5, 1, 2, 3):
        assert isclose(local(y, .1), 2 * y + .1) and isclose(local(y, .01), 2 * y + .01)
    assert [y * y for y in STREETS] == [0, 1, 4, 9] and (-1) ** 2 == 1 ** 2
    assert isclose(1 / cos(radians(60)) ** 2, 4)
    # think about it: the knob at 1.5, the ellipse with half axes 2 and 3, the number 40 twice
    assert (1.5 ** 2, 1.5 ** 3) == (2.25, 3.375)
    assert round(6 * pi, 2) == 18.85
    # history
    assert (9 ** 2, 9 ** 3, 12 ** 3, 1728 - 1724) == (81, 729, 1728, 4)
    print('all sums agree')
