"""The numbers of N2 13.5: fields with a fence of 20, the field with five corners, the rim, and a wheel on an arm that measures an area."""
import sys
from fractions import Fraction as F
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from fields import along, shoelace, sides

FIELD = [(0, 0), (4, 0), (5, 3), (2, 5), (-1, 2)]
RIM = [(4, 0), (7, 1), (9, 4), (8, 7), (5, 9), (2, 8), (0, 5), (1, 2)]
BOW = [(0, 0), (2, 2), (2, 0), (0, 2)]
FENCED = [(9, 1), (8, 2), (5, 5)]
ARM = 10


def north(x, y):
    """The wind (0, x). Its scalar curl is 1."""
    return 0, x


def block(w, h):
    return [(0, 0), (w, 0), (w, h), (0, h)]


def books(corners):
    """For each side the rise, the middle value of x, and their product."""
    out = []
    for (a, b), (c, d) in zip(corners, corners[1:] + corners[:1], strict=True):
        out.append((d - b, F(a + c, 2), (d - b) * F(a + c, 2)))
    return out


def roll(x, y):
    """The wind that the wheel on the arm counts: strength 1, at a right angle to the arm. The elbow slides on the line y = 0."""
    return -y / ARM, sqrt(ARM * ARM - y * y) / ARM


def round_of(wind, corners):
    total = 0.0
    for a, b in zip(corners, corners[1:] + corners[:1], strict=True):
        total += along(wind, lambda t, a=a, b=b: (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), 0, 1, 2000)
    return total


if __name__ == '__main__':
    assert [(2 * (w + h), w * h) for w, h in FENCED] == [(20, 9), (20, 16), (20, 25)]
    assert [k[2] for k in books(FIELD)] == [0, F(27, 2), 7, F(-3, 2), 1] == sides(north, FIELD)
    assert sum(k[2] for k in books(FIELD)) == 20
    assert shoelace(FIELD) == [0, 12, 19, 9, 0] and sum(shoelace(FIELD)) == 40
    assert sum(shoelace(FIELD[::-1])) == -40 and sum(shoelace(BOW)) == 0
    assert shoelace(RIM) == [4, 19, 31, 37, 22, 10, -5, -8] and sum(shoelace(RIM)) == 110
    fence = sum(hypot(c - a, d - b) for (a, b), (c, d) in zip(FIELD, FIELD[1:] + FIELD[:1], strict=True))
    assert round(10 * fence) == 172
    assert abs(round_of(roll, FIELD) - 2) < 1e-6
    for w, h in FENCED:
        assert abs(round_of(roll, block(w, h)) - w * h / 10) < 1e-6
    # the wheel at the elbow rolls just as far: it moves with the elbow, by the part across the arm
    far = lambda t, a, b: (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))  # noqa: E731
    total = 0.0
    for a, b in zip(FIELD, FIELD[1:] + FIELD[:1], strict=True):
        for k in range(2000):
            (x0, y0), (x1, y1), (_, y) = far(k / 2000, a, b), far((k + 1) / 2000, a, b), far((k + .5) / 2000, a, b)
            total += -y / ARM * ((x1 - sqrt(100 - y1 * y1)) - (x0 - sqrt(100 - y0 * y0)))
    assert abs(total - 2) < 1e-4
    # questions: a field with a corner cut in, and an ellipse
    step = [(0, 0), (6, 0), (6, 2), (3, 2), (3, 5), (0, 5)]
    assert sum(k[2] for k in books(step)) == 21 and [k[2] for k in books(step)] == [0, 12, 0, 9, 0, 0]
    assert abs(along(north, lambda t: (3 * cos(t), 2 * sin(t)), 0, 2 * pi) - 6 * pi) < 1e-4
    print('ok')
