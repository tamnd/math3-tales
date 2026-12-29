"""The numbers of A1 11.6: two threads that hang almost alike, a thumb, and what a small mistake does to the place."""
from fractions import Fraction as F
from math import dist, hypot, isclose, sqrt

NIGHTS = [0, 1, 2, 3, 4]
FIRST = [F(3, 2), F(9, 2), F(5), F(11, 2), F(17, 2)]
TIDY = [v + F(1, 100) for v in FIRST]                      # the second thread as Henry copied it
TRUE = [*TIDY[:2], F(506, 100), *TIDY[3:]]                 # the second thread with the number in Frederick's notes
THUMB = [F(v) for v in (1, 3, 3, 3, 5)]
SLANT = F(1001, 1000)
LIGHT = (F(97, 10), F(103, 10))


def saturday(values, t=12):
    """The middle rule of Thursday: the mean on the middle night, and the step."""
    mean = sum(values) / 5
    step = sum((n - 2) * v for n, v in zip(NIGHTS, values, strict=True)) / 10
    return mean + step * (t - 2), mean, step


def cross(c, d, slant=SLANT):
    """The place with x + y = c and x + slant y = d."""
    y = (d - c) / (slant - 1)
    return c - y, y


def singular(a, b, c, d):
    """The largest and the least stretch of the table with the rows (a, b), (c, d)."""
    s, det = a * a + b * b + c * c + d * d, abs(a * d - b * c)
    top = sqrt((s + sqrt(s * s - 4 * det * det)) / 2)
    return top, det / top


assert saturday(FIRST) == (20, 5, F(3, 2))
assert saturday(TIDY) == (F(2001, 100), F(501, 100), F(3, 2))
assert saturday(TRUE) == (F(2002, 100), F(502, 100), F(3, 2))
assert saturday(THUMB) == (11, 3, F(4, 5))
assert cross(F(20), F(2001, 100)) == (10, 10) and cross(F(20), F(2002, 100)) == (0, 20)
assert (20 - saturday(THUMB)[0], saturday(THUMB)[0]) == (9, 11)
assert round(dist((10, 10), (0, 20))) == 14
assert round(dist((9, 11), LIGHT), 2) == 0.99 and dist((9, 11), LIGHT) < 1.5       # inside the window, one finger from the middle
assert sum(LIGHT) == 20 and round(dist((10, 10), LIGHT), 2) == 0.42                # the tidy copy would have been nearer
assert 5 * F(1, 100) / 5 / F(1, 1000) == 10                                         # five hundredths on one night are ten fingers of height
# what the second thread sees of the height: next to nothing on Friday
assert float((SLANT - 1) * 5) == 0.005
# a thumb that is wrong by a whole finger
for y in (10, 12):
    assert isclose(dist((20 - y, y), (9, 11)), sqrt(2)) and sqrt(2) < 1.5
assert 400 * 9 == 3600

# the condition numbers
top, low = singular(1, 1, 1, 1.001)
assert round(top, 1) == 2.0 and round(low, 4) == 0.0005 and round(top / low, -1) == 4000
top2, low2 = singular(1, 1, 0, 1)
assert round(top2, 2) == 1.62 and round(low2, 2) == 0.62 and round(top2 / low2, 1) == 2.6
rel = 0.01 / hypot(20, 20.01)
assert round(rel, 5) == 0.00035 and round(top / low * rel, 1) == 1.4 and isclose(dist((10, 10), (0, 20)) / hypot(10, 10), 1)
assert 1.5e7 < (top / low) ** 2 < 1.7e7
# the wrong place fails by a hundredth only
assert (0 + 20, 0 + SLANT * 20 - F(2001, 100)) == (20, F(1, 100))

# puzzles
assert cross(F(20), F(20)) == (20, 0) and cross(F(20), F(20005, 1000)) == (15, 5) and cross(F(20), F(2003, 100)) == (-10, 30)
y = F(1, 100) / (F(11, 10) - 1)
assert y == F(1, 10) and round(hypot(y, y), 2) == 0.14
sq = lambda d: ((20 + F(d)) / 2, (20 - F(d)) / 2)          # noqa: E731
assert sq('-0.6') == LIGHT and dist(sq('0.4'), LIGHT) < 0.71 and singular(1, 1, 1, -1)[0] / singular(1, 1, 1, -1)[1] < 1.0001
