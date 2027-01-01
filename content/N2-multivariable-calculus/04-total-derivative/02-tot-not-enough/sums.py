"""The numbers of tale 4.2: two plaster models with the height 0 in the middle. One unit is 10 cm, to the side and upwards."""
from fractions import Fraction as F
from math import cos, pi, sin


def first(x, y):
    """The first model: level to the east and to the north, and 1/2 on the diagonal."""
    return x * y / (x * x + y * y) if x or y else F(0)


def second(x, y):
    """The second model: a slope along each straight line, and 1/2 on the parabola y = x^2."""
    return x * x * y / (x ** 4 + y * y) if x or y else F(0)


STEPS = [F(1), F(1, 10), F(1, 100)]
WAYS = {'E': (1, 0), 'N': (0, 1), 'NE': (1, 1), 'SE': (1, -1)}
HEIGHTS = {k: [10 * first(s * u, s * v) for s in STEPS] for k, (u, v) in WAYS.items()}  # in cm
# the rise is 5 cm after each way from the middle along the diagonal
GROWING = [(way, F(5) / way) for way in (F(1), F(1, 2), F(1, 10))]
LINE = [(t, second(t, t), second(t, t) / t) for t in STEPS]
ANT = [(t, second(t, t * t)) for t in STEPS]


def slope(u, v):
    """The slope of the second model at the middle for the step (u, v), by the formula."""
    return F(u * u, v) if v else F(0)


if __name__ == '__main__':
    assert HEIGHTS == {'E': [0, 0, 0], 'N': [0, 0, 0], 'NE': [5, 5, 5], 'SE': [-5, -5, -5]}
    assert [q[1] for q in GROWING] == [5, 10, 50]
    # on each ray the height does not depend on the distance
    for i in range(16):
        a = 2 * pi * i / 16
        assert all(abs(first(r * cos(a), r * sin(a)) - sin(2 * a) / 2) < 1e-12 for r in (1, .1, .001))
    assert LINE[0][1:] == (F(1, 2), F(1, 2)) and [round(float(q[1]), 6) for q in LINE] == [.5, .09901, .009999]
    assert [round(float(q[2]), 4) for q in LINE] == [.5, .9901, .9999]
    assert all(second(t, t) == t / (t * t + 1) for t in STEPS) and all(second(t, 2 * t) == 2 * t / (t * t + 4) for t in STEPS)
    assert all(q[1] == F(1, 2) for q in ANT)
    # the slope for the step (u, v) in two ways
    e = F(1, 10 ** 5)
    for u, v in ((1, 0), (0, 1), (1, 1), (1, 2), (1, -1), (2, 1), (3, -2)):
        assert abs(second(e * u, e * v) / e - slope(u, v)) < F(1, 10 ** 6)
        assert abs(second(-e * u, -e * v) / -e - slope(u, v)) < F(1, 10 ** 6)
    assert slope(1, 1) == 1 and slope(1, 2) == F(1, 2) and slope(1, 0) == slope(0, 1) == 0 and slope(1, -1) == -1 and slope(2, 1) == 4
    # a line y = mx has the height mx / (x^2 + m^2), which is largest at x = m, where it crosses the parabola
    for m in (F(1), F(3, 10), F(1, 10)):
        assert second(m, m * m) == F(1, 2) and all(second(x, m * x) == m * x / (x * x + m * m) for x in STEPS)
        assert max(second(m * i / 20, m * m * i / 20) for i in range(1, 200)) == F(1, 2)
    # a line that is flat enough stands at 5 cm within each distance
    assert second(F(1, 100), F(1, 10000)) == F(1, 2)
    for u, v, t in ((1, 2, F(1, 10)), (3, -2, F(1, 7)), (2, 1, F(1, 100))):
        assert second(t * u, t * v) / t == F(u * u * v) / (t * t * u ** 4 + v * v)
    # question 3: the root of |xy|
    assert all(abs((float(t) * float(t)) ** .5 / float(t) - 1) < 1e-12 for t in STEPS)
