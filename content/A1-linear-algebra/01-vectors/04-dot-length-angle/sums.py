"""The numbers of A1 1.4: the lane (4, 2), the rope (1, 3), its shadow, five directions, two giants, three letters."""
from math import acos, cos, degrees, hypot, isclose, radians, sqrt

LANE, ROPE, SIDE, LONGER = (4, 2), (1, 3), (-1, 2), (8, 4)
PULL, ANGLES = 100, (0, 45, 90, 135, 180)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def size(u):
    return sqrt(dot(u, u))


def angle(u, v):
    return degrees(acos(max(-1, min(1, dot(u, v) / size(u) / size(v)))))


def shadow(v, u):
    t = dot(u, v) / dot(u, u)
    return tuple(t * a for a in u)


if __name__ == '__main__':
    assert dot(LANE, ROPE) == 10 and dot(LANE, SIDE) == 0 and dot(LANE, LANE) == 20 and dot(ROPE, ROPE) == 10
    third = tuple(b - a for a, b in zip(LANE, ROPE, strict=True))
    assert third == (-3, 1) and dot(third, third) == 10 == 20 + 10 - 2 * 10
    upright = tuple(b - a for a, b in zip(LANE, SIDE, strict=True))
    assert dot(upright, upright) == 25 == 20 + 5
    assert (1 - 4) ** 2 == 1 + 16 - 2 * 4 and (3 - 2) ** 2 == 9 + 4 - 2 * 6 and 2 * (4 * 1 + 2 * 3) == 20
    total = tuple(a + b for a, b in zip(LANE, ROPE, strict=True))
    assert total == (5, 5) and dot(total, total) == 50 == 20 + 2 * 10 + 10 and round(sqrt(50), 2) == 7.07
    assert round(sqrt(20) + sqrt(10), 2) == 7.63 and round((sqrt(20) + sqrt(10)) ** 2, 1) == 58.3 and round(sqrt(200), 1) == 14.1
    p = shadow(ROPE, LANE)
    assert p == (2, 1) and tuple(b - a for a, b in zip(p, ROPE, strict=True)) == SIDE and isclose(size(p), 10 / sqrt(20)) and round(size(p), 2) == 2.24
    assert isclose(angle(LANE, ROPE), 45) and round(10 / sqrt(200), 3) == .707
    assert [round(PULL * cos(radians(a)), 1) for a in ANGLES] == [100, 70.7, 0, -70.7, -100]
    assert isclose(angle(LANE, LONGER), 0, abs_tol=1e-5) and round(dot(LANE, ROPE) / size(LANE) / size(ROPE), 2) == .71
    assert dot((3, 4), (8, -6)) == 0 and isclose(50 * cos(radians(60)), 25) and hypot(3, 4) == 5
    print('ok')
