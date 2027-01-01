"""The numbers of N2 6.3: four runs, each the slope of the next, a path that trembles, and the strange ground of 6.2."""
from fractions import Fraction as F
from math import cos, pi, sin

HALF = F(1, 2)
# a run is level before the joint at 0. Behind it, the run is a polynomial, written as the list of its numbers: [0, 1/2] is x/2
RUNS = [[HALF], [0, HALF], [0, 0, F(1, 4)], [0, 0, 0, F(1, 12)]]


def value(p, x):
    return sum(c * x**k for k, c in enumerate(p))


def slope(p):
    return [k * c for k, c in enumerate(p)][1:] or [0]


def behind(p, times):
    """The derivative of the given order just behind the joint."""
    for _ in range(times):
        p = slope(p)
    return value(p, 0)


def tremble(x):
    return x * x * sin(1 / x) if x else 0.0


def tremble_slope(x):
    return 2 * x * sin(1 / x) - cos(1 / x) if x else 0.0


def g(x, y):
    return x * y * (x * x - y * y) / (x * x + y * y) if x or y else 0.0


def g_east(x, y):
    return y * (x**4 + 4 * x * x * y * y - y**4) / (x * x + y * y) ** 2


def g_mixed(x, y):
    return (x * x - y * y) * (x**4 + 10 * x * x * y * y + y**4) / (x * x + y * y) ** 3


if __name__ == '__main__':
    assert [slope(p) for p in RUNS[1:]] == [[HALF], [0, HALF], [0, 0, F(1, 4)]]
    table = [[behind(p, k) for k in range(4)] for p in RUNS]
    assert table == [[HALF, 0, 0, 0], [0, HALF, 0, 0], [0, 0, HALF, 0], [0, 0, 0, HALF]]
    s = F(1, 1000)  # the same bends from three heights behind the joint
    for p, bend in ((RUNS[2], HALF), (RUNS[3], s / 2)):
        assert (value(p, 2 * s) - 2 * value(p, s) + value(p, 0)) / s**2 == bend
    assert [value(p, F(1, 10)) for p in RUNS[2:]] == [F(1, 400), F(1, 12000)]  # 2.5 mm and about 0.08 mm after 10 cm
    both = [a + b for a, b in zip(RUNS[2] + [0], RUNS[3], strict=True)]
    assert behind(both, 1) == 0 and behind(both, 2) == HALF
    # the trembling path
    assert all(abs(tremble(x) / x) <= abs(x) for x in (.1, .01, -.003))
    for n in (1, 10, 100):
        assert abs(tremble_slope(1 / (2 * pi * n)) + 1) < 1e-9 and abs(tremble_slope(1 / (2 * pi * n + pi)) - 1) < 1e-9
    assert abs((tremble(.2 + 1e-7) - tremble(.2 - 1e-7)) / 2e-7 - tremble_slope(.2)) < 1e-5
    # the strange ground: the rules for the slope and for the mixed derivative against small steps
    d = 1e-5
    for x, y in ((.3, .7), (-.5, .2), (.9, -.4)):
        assert abs((g(x + d, y) - g(x - d, y)) / 2 / d - g_east(x, y)) < 1e-7
        assert abs((g_east(x, y + d) - g_east(x, y - d)) / 2 / d - g_mixed(x, y)) < 1e-6
    ring = [(cos(k * pi / 500), sin(k * pi / 500)) for k in range(1000)]
    assert max(abs(g_east(x, y)) for x, y in ring) <= 1 and g_east(0, 1) == -1 and g_mixed(1, 0) == 1 and g_mixed(0, 1) == -1 and g_mixed(1, 1) == 0
    assert abs(g_mixed(.001, .0005) - g_mixed(2, 1)) < 1e-12
    # the table: twice as far from the middle in the direction 2 : 1
    near, far = ([h(x, y) for h in (g, g_east, g_mixed)] for x, y in ((1, .5), (2, 1)))
    assert [round(v, 2) for v in near] == [.3, .62, 1.37] and [round(v, 2) for v in far] == [1.2, 1.24, 1.37]
    # answer: |x| x / 2 has the bend -1 before the joint and 1 behind it
    w = lambda x: abs(x) * x / 2
    assert [(w(t + .01) - 2 * w(t) + w(t - .01)) / 1e-4 // .999 for t in (.5,)] == [1] and (w(-.5 + .01) - 2 * w(-.5) + w(-.5 - .01)) / 1e-4 < -.999
