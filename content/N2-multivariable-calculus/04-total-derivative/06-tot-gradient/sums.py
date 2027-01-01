"""The numbers of tale 4.6: the arrow at the hut and at other posts, the wheel of directions, the contour line at (1, 0), and the pole."""
import os
import sys
from fractions import Fraction as F
from math import atan, cos, degrees, hypot, pi, radians, sin, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mountain import arrow, height

# the same posts as in tale 4.5
POSTS = [(x, y) for x in range(-2, 3) for y in range(-2, 3)] + [(F(2 * x + 1, 2), F(2 * y + 1, 2)) for x in range(-2, 2) for y in range(-2, 2)]
TABLE = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1)), (F(3, 2), F(3, 2)), (F(3, 2), F(1, 2)), (F(1), F(1))]
WHEEL = (0, 45, 90, 135, 180)


def slope(place, angle):
    """The slope at a place in the direction that is turned by the angle away from the arrow."""
    return hypot(*map(float, arrow(*place))) * cos(radians(angle))


def level(t):
    """How far north the line of 1400 metres is, t kilometres east of (1, 0)."""
    y = 0.0
    for _ in range(60):
        y = (3 * t * t + t ** 3 + y ** 3) / 3
    return y


if __name__ == '__main__':
    assert [round(slope((0, 0), w)) for w in WHEEL] == [424, 300, 0, -300, -424] and round(300 * sqrt(2)) == 424
    # the product of the arrow with the direction is the slope of the cut
    for i in range(24):
        a, b, t = cos(pi * i / 12), sin(pi * i / 12), 1e-6
        assert abs((height(t * a, t * b) - 1200) / t - (300 * a + 300 * b)) < 1e-2
    assert 300 * F(3, 5) + 300 * F(4, 5) == 420
    # the professor
    assert height(F(3, 2), F(3, 2)) == 1425 and height(2, 2) == 800 and round(hypot(.5, .5), 2) == .71
    assert [(height(*q), *arrow(*q)) for q in TABLE] == [(1200, 300, 300), (1400, 0, 300), (1400, 300, 0), (1425, -375, -375), (1450, -375, 225), (1600, 0, 0)]
    assert [round(hypot(*map(float, arrow(*q)))) for q in TABLE] == [424, 300, 300, 530, 437, 0]
    assert sorted(q for q in POSTS if arrow(*q) == (0, 0)) == [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    up = [q for q in POSTS if arrow(*q)[0] > 0 and arrow(*q)[0] == arrow(*q)[1]]
    print('posts at which the printed arrow is right:', [tuple(map(float, q)) for q in up])
    # the corner behind the hollow is as high as the summit, and the ground goes on rising there
    assert height(-2, -2) == 1600 == height(1, 1) and arrow(-2, -2) == (-900, -900) and height(F(-21, 10), F(-21, 10)) > 1600
    # the tips of Figure 3 see the gradient under a right angle
    for v in range(-75, 76, 15):
        x, y = (slope((0, 0), v) * g(radians(45 + v)) for g in (cos, sin))
        assert abs(x * (300 - x) + y * (300 - y)) < 1e-6
    # the contour line at (1, 0)
    for t, y in ((.1, .0103), (.01, .0001)):
        assert round(level(t), 4) == y and abs(height(1 + t, level(t)) - 1400) < 1e-9
    # the second plaster model on the diagonal
    t = 1e-4
    assert abs(t * t * t / (t ** 4 + t * t) / t - 1) < 1e-6
    # the pole is square to two ways on the board, in kilometres
    pole = (F(-3, 10), F(-3, 10), 1)
    for way in ((1, 0, F(3, 10)), (0, 1, F(3, 10))):
        assert sum(u * v for u, v in zip(pole, way, strict=True)) == 0
    assert round(degrees(atan(.3 * sqrt(2)))) == 23
    # the questions: x^2 + 2 y^2 at (1, 1/2)
    x, y = 1, F(1, 2)
    assert (2 * x, 4 * y) == (2, 2) and x * x + 2 * y * y == F(3, 2) and round(sqrt(8), 2) == 2.83
    # the snow slope of 4.3: xy at (2, 1) has the arrow (1, 2)
    assert round(hypot(1, 2), 2) == 2.24
    print('sums 4.6: all right')
