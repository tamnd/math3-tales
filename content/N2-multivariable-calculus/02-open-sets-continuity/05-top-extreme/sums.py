"""The numbers of N2 2.5: the slope with its sheep, three meadows without a winner, the cloth of Chapter 1 and the table that fits everywhere."""

from fractions import Fraction as F
from math import cos, hypot, pi, sin, sqrt

R = 100
SHEEP = [1, 2, 3, 4, 9, 17]


def slope(x, y):
    """The height of the round meadow, in steps."""
    return (F(3, 5) * x + F(4, 5) * y) / 10


def place(k):
    """Sheep number k on the way from the middle post to the post of the goat."""
    return 60 * (1 - F(1, k + 1)), 80 * (1 - F(1, k + 1))


def endless(x):
    return F(x, 1 + x)


def cone(x, y):
    """A hill with a hole at its top."""
    return 10 - hypot(x, y) / 10 if (x, y) != (0, 0) else 0


def saddle(x, y):
    """The ground on which a small step counts for more, the farther out one stands."""
    return F(x) * F(y) / 100


def stretch(a):
    """The length of the arrow (x + y, y) for the arrow of length 1 in the direction a."""
    return hypot(cos(a) + sin(a), sin(a))


WIDEST = max((k * pi / 180000 for k in range(180000)), key=stretch)
FAR = [(100, F(1)), (1000, F(1, 10)), (10000, F(1, 100))]


if __name__ == '__main__':
    heights = [slope(*place(k)) for k in SHEEP]
    assert heights[:5] == [5, F(20, 3), F(15, 2), 8, 9] and all(h == 10 - F(10, k + 1) for h, k in zip(heights, SHEEP, strict=True))
    assert round(float(heights[5]), 2) == 9.44 and [round(float(c), 1) for c in place(17)] == [56.7, 75.6]
    assert place(1) == (30, 40) and place(3) == (45, 60) and place(4) == (48, 64) and place(9) == (54, 72)
    # all sheep stand outside the thistles of tale 2.6
    assert all(hypot(*map(float, place(k))) > 20 for k in range(1, 18))
    # the highest and the lowest place with the fence
    assert slope(60, 80) == 10 and slope(-60, -80) == -10
    assert all(abs(slope(x, y)) <= F(R, 10) for x in range(-100, 101) for y in range(-100, 101) if x * x + y * y <= R * R)
    assert all(float(slope(F(x), F(y))) <= hypot(x, y) / 10 + 1e-12 for x in range(-30, 31) for y in range(-30, 31))
    # the meadows without a winner
    assert [endless(x) for x in (1, 2, 3, 4)] == [F(1, 2), F(2, 3), F(3, 4), F(4, 5)]
    assert cone(0, 0) == 0 and round(cone(0, 1), 6) == 9.9 and max(cone(x, y) for x in range(-20, 21) for y in range(-20, 21)) < 10
    # the cloth: the golden number
    assert round(stretch(WIDEST), 3) == round((1 + sqrt(5)) / 2, 3) == 1.618
    # one table for the round meadow: a step s changes the height by at most 2 s
    spots = [(x, y) for x in range(-100, 101, 20) for y in range(-100, 101, 20) if x * x + y * y <= R * R]
    for x, y in spots:
        for a in range(24):
            dx, dy = F(round(480 * cos(a * pi / 12)), 1000), F(round(480 * sin(a * pi / 12)), 1000)
            if (x + dx) ** 2 + (y + dy) ** 2 <= R * R:
                assert abs(saddle(x + dx, y + dy) - saddle(x, y)) <= 2 * F(1, 2)
    assert all(saddle(x, d) - saddle(x, 0) == 1 for x, d in FAR)
    print('ok')
