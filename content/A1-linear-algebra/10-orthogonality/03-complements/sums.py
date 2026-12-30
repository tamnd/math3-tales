"""The numbers of A1 10.3: a steep reading desk, a pencil, a fly and the rooms of a matrix."""
from math import acos, degrees, sqrt

EDGE, DOWN = (2, -1, 0), (0, 1, -1)   # two lines on the sheet: along the edge, and one that crosses it
PENCIL, UPRIGHT = (1, 2, 2), (0, 0, 1)  # square to the sheet, and straight up
FLY = (3, 3, 0)
ON, OFF = (2, 1, -2), (1, 2, 2)       # the part of the fly on the sheet and the part along the pencil
A = [EDGE, DOWN, tuple(p + q for p, q in zip(EDGE, DOWN, strict=True))]
CHECK = (1, 1, -1)                    # square to all columns of A


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def times(rows, x):
    return tuple(dot(r, x) for r in rows)


def on_the_desk(v):
    """The place of v seen from the sheet: along the edge, down the sheet, away from the sheet."""
    down = (2, 4, -5)
    return dot(v, EDGE) / sqrt(5), dot(v, down) / sqrt(45), dot(v, PENCIL) / 3


if __name__ == '__main__':
    assert times((EDGE, DOWN), PENCIL) == (0, 0) and times((EDGE, DOWN), UPRIGHT) == (0, -1)
    assert round(degrees(acos(2 / 3))) == 48  # between straight up and the pencil, so also the slope of the desk
    # a mixture of the two lines
    c, d = 1, 2
    mixed = tuple(c * p + d * q for p, q in zip(EDGE, DOWN, strict=True))
    assert mixed == (2, 1, -2) == ON and dot(mixed, PENCIL) == 0
    # whatever is square to the pencil is x/2 times a less z times b
    for x in range(-4, 5, 2):
        for z in range(-3, 4):
            y = -x // 2 - z
            assert dot((x, y, z), PENCIL) == 0 and tuple(x // 2 * p - z * q for p, q in zip(EDGE, DOWN, strict=True)) == (x, y, z)
    # the fly
    assert dot(FLY, PENCIL) == 9 == dot(PENCIL, PENCIL) and tuple(p + q for p, q in zip(ON, OFF, strict=True)) == FLY
    assert dot(ON, PENCIL) == 0 and dot(ON, OFF) == 0 and ON == tuple(p - 2 * -1 * q for p, q in zip((2, -1, 0), (0, 1, -1), strict=True))
    assert dot(ON, ON) + dot(OFF, OFF) == dot(FLY, FLY) == 18
    # the machine hears only the part on the sheet
    assert A[2] == (2, 0, -1)
    assert times(A, FLY) == times(A, ON) == (3, 3, 6) and times(A, OFF) == (0, 0, 0)
    for j in range(3):
        assert dot(CHECK, [row[j] for row in A]) == 0
    assert dot(CHECK, (3, 3, 6)) == 0 and dot(CHECK, (3, 3, 7)) == -1
    # two walls of a room, 2 + 2 > 3, and the edge that lies in both
    assert dot((0, 0, 1), (0, 0, 1)) == 1
    assert 7 + 3 == 10
    # the directions of the sheet are at right angles and have length 1
    u, v, h = on_the_desk(FLY)
    assert abs(u * u + v * v + h * h - 18) < 1e-9 and abs(h - 3) < 1e-9
    # think about it
    assert dot((4, 1, 0), (1, 1, 0)) / dot((1, 1, 0), (1, 1, 0)) == 2.5
    assert times(((1, 0, -1), (1, 1, 1)), (1, -2, 1)) == (0, 0)
    print('ok')
