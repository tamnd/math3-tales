"""The numbers of the workshop of A1 12: two keys on one string, three eggs by post, four bowls, nine puzzles and the machine at the door."""
from math import acos, atan2, cos, degrees, isclose, pi, radians, sin, sqrt

SLOW, FAST = 10, 11  # swings of the two steady motions in the same time
EGGS = [((5, 6, 5), 8, (-1, 1)), ((3, -2, 3), 8, (1, 1)), ((5, 4, 2), 6, (-1, 2))]  # x², xy, y², then the rim and the long way
BOWLS = [(3, 1, 3), (1, 2, 1), (1, 1, 1), (4, 6, 8)]  # a, b, c of ax² + 2bxy + cy²
DOOR = [[1, 4], [0, 1]]


def times(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def product(a, b):
    return [[sum(p * q for p, q in zip(row, col, strict=True)) for col in zip(*b, strict=True)] for row in a]


def turned(m):
    return [list(col) for col in zip(*m, strict=True)]


def keys(t):
    """Where the two keys are when only the first was pulled aside. t goes from 0 to 1, and at 1 the swing is back."""
    slow, fast = cos(2 * pi * SLOW * t), cos(2 * pi * FAST * t)
    return (slow + fast) / 2, (slow - fast) / 2


def value(egg, x, y):
    (a, k, c), _, _ = egg
    return a * x * x + k * x * y + c * y * y


def reach(egg, x, y):
    """How far the egg goes from its middle in the direction (x, y)."""
    return sqrt(egg[1] / value(egg, x, y)) * sqrt(x * x + y * y)


def slope(bowl, angle):
    a, b, c = bowl
    x, y = cos(radians(angle)), sin(radians(angle))
    return a * x * x + 2 * b * x * y + c * y * y


def kind(bowl):
    """What the marble does on each of the twelve lines."""
    return [0 if abs(v := slope(bowl, 15 * i)) < 1e-9 else 1 if v > 0 else -1 for i in range(12)]


if __name__ == '__main__':
    # keys: at the start only the first moves, in the middle only the second, at the end only the first
    assert keys(0) == (1, 0) and all(isclose(p, q, abs_tol=1e-9) for t, w in ((.5, (0, 1)), (1, (1, 0))) for p, q in zip(keys(t), w, strict=True))
    for a, b in ((4, 2), (7, -3)):  # equal numbers on the diagonal: the axes do not depend on a and b
        assert times([[a, b], [b, a]], (1, 1)) == (a + b, a + b) and times([[a, b], [b, a]], (1, -1)) == (a - b, b - a)
    # eggs: no direction is longer than the one that the play accepts
    for egg in EGGS:
        best = max(reach(egg, cos(radians(w)), sin(radians(w))) for w in range(360))
        assert reach(egg, *egg[2]) >= best - 1e-9
    assert [round(reach(e, *e[2]), 2) for e in EGGS] == [2, 2, 2.45]
    # bowls: the marble finds the fourth one on one line only
    assert [min(kind(b)) for b in BOWLS] == [1, -1, 0, -1] and kind(BOWLS[3]).count(-1) == 1 and kind(BOWLS[3])[10] == -1 and kind(BOWLS[3])[9] == 0
    assert [a * c - b * b for a, b, c in BOWLS] == [8, -3, 0, -4] and round(slope(BOWLS[3], 150), 1) == -.2
    # the paper test on the second bowl gives exactly 0 at 105 and at 165 degrees
    assert [i * 15 for i, v in enumerate(kind(BOWLS[1])) if v == 0] == [105, 165] and (round(cos(radians(15)), 2), round(sin(radians(15)), 2)) == (.97, .26)
    # no other result of the four bowls is as small as 0.05
    assert min(abs(slope(b, 15 * i)) for b in BOWLS for i in range(12) if abs(slope(b, 15 * i)) > 1e-9) > .05
    # puzzle 1: 6 and 2
    assert times([[4, 2], [2, 4]], (1, 1)) == (6, 6) and times([[4, 2], [2, 4]], (1, -1)) == (2, -2)
    # puzzle 2: a matrix with these two arrows, and it is not symmetric
    assert dot((1, 0), (1, 1)) == 1 and times([[2, 1], [0, 3]], (1, 0)) == (2, 0) and times([[2, 1], [0, 3]], (1, 1)) == (3, 3)
    # puzzle 3
    assert [a * c - b * b for a, b, c in ((3, 1, 3), (1, 1, 1), (1, 3, 2))] == [8, 0, -7]
    assert 1 - 6 + 2 == -3
    # puzzle 4: 2x² + 2xy + 2y² = 3
    assert times([[2, 1], [1, 2]], (1, 1)) == (3, 3) and times([[2, 1], [1, 2]], (1, -1)) == (1, -1) and round(sqrt(3), 2) == 1.73
    # puzzle 5: 4, 4 and 6 give 4x² - 2xy + 4y²
    assert 6 - 4 - 4 == -2 and times([[4, -1], [-1, 4]], (1, 1)) == (3, 3) and times([[4, -1], [-1, 4]], (1, -1)) == (5, -5)
    # puzzle 6
    m = [[3, 1], [1, 3]]
    p = m
    for _ in range(4):
        p = product(p, m)
    assert times(p, (1, -1)) == (32, -32) and times(p, (1, 1)) == (1024, 1024) and times(p, (2, 0)) == (1056, 992)
    # puzzle 7
    low = [[2, 0], [1, 2]]
    assert product(low, turned(low)) == [[4, 2], [2, 5]] and 4 * 1 - 2 * 2 == 0
    # puzzle 8: 8s + 3(1 - s) = 7.9
    share = (7.9 - 3) / (8 - 3)
    assert isclose(share, .98) and round(degrees(acos(sqrt(share)))) == 8
    # puzzle 9 and the door
    mtm = product(turned(DOOR), DOOR)
    assert mtm == [[1, 4], [4, 17]] and 1 * 17 - 4 * 4 == 1
    assert degrees(atan2(4, 1)) > 0
    print('ok')
