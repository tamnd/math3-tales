"""The numbers of N2 6.6: the ice with its 25 poles, the mean of the four neighbours, the sum of the two bends, and the warmest place."""
from fractions import Fraction as F
from math import cos, exp


def ice(x, y):
    return x * x - y * y


def bowl(x, y):
    return x * x + y * y


def near(f, x, y, s=1):
    """The four neighbours: east, west, north, south."""
    return f(x + s, y), f(x - s, y), f(x, y + s), f(x, y - s)


def mean(f, x, y, s=1):
    return sum(near(f, x, y, s)) / 4 if isinstance(s, float) else F(sum(near(f, x, y, s))) / 4


def five(f, x, y, s):
    """The sum of the neighbours without four times the middle, divided by the square of the step."""
    return (sum(near(f, x, y, s)) - 4 * f(x, y)) / (s * s)


def wave(x, y):
    return exp(x) * cos(y)


XS, YS = range(1, 6), range(5)
POLE = (3, 2)
GRID = {(x, y): ice(x, y) for x in XS for y in YS}
INSIDE = [(x, y) for x, y in GRID if 1 < x < 5 and 0 < y < 4]
EDGE = [p for p in GRID if p not in INSIDE]


def settle(edge, rounds=400):
    """Start with 0 inside and let each inner pole take the mean of its neighbours again and again."""
    t = {p: float(edge[p]) if p in EDGE else 0.0 for p in GRID}
    for _ in range(rounds):
        for x, y in INSIDE:
            t[x, y] = (t[x + 1, y] + t[x - 1, y] + t[x, y + 1] + t[x, y - 1]) / 4
    return t


if __name__ == '__main__':
    assert near(ice, *POLE) == (12, 0, 0, 8) and mean(ice, *POLE) == 5 == ice(*POLE)
    assert near(bowl, *POLE) == (20, 8, 18, 10) and mean(bowl, *POLE) == 14 and bowl(*POLE) == 13
    half = F(1, 2)
    assert near(ice, *POLE, half) == (F(33, 4), F(9, 4), F(11, 4), F(27, 4)) and mean(ice, *POLE, half) == 5
    assert mean(bowl, *POLE, half) == 13 + F(1, 4)
    for x, y in GRID:
        for s in (1, 2, half, F(1, 10)):
            assert mean(ice, x, y, s) == ice(x, y) and mean(bowl, x, y, s) == bowl(x, y) + s * s
            assert five(ice, x, y, s) == 0 and five(bowl, x, y, s) == 4
    assert len(GRID) == 25 and len(INSIDE) == 9 and len(EDGE) == 16
    assert max(GRID, key=GRID.get) == (5, 0) and GRID[5, 0] == 25 and min(GRID, key=GRID.get) == (1, 4) and GRID[1, 4] == -15
    assert all(abs(settle(GRID)[p] - GRID[p]) < 1e-9 for p in GRID)
    # the four corner poles are neighbours of no inner pole, and the tenths above -3 stay below 0 degrees
    asked = {(x + a, y + b) for x, y in INSIDE for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))} - set(INSIDE)
    assert len(asked) == 12 and set(EDGE) - asked == {(1, 0), (5, 0), (1, 4), (5, 4)}
    assert -3 + max(GRID.values()) / 10 == -.5 and -3 + min(GRID.values()) / 10 == -4.5
    # e^x cos y at (0, 0)
    assert abs(mean(wave, 0, 0, 1.0) - 1.041691) < 1e-6 and abs(mean(wave, 0, 0, .1) - 1.0000041667) < 1e-9
    assert abs(mean(wave, 0, 0, .5) - 1.002604) < 1e-6
    assert abs(five(wave, 0, 0, .1) - .0016667) < 1e-6
    # x^3 - 3 x y^2 is harmonic, x^3 + y^3 is not: bends 6x, -6x and 6x, 6y
    assert abs(five(lambda x, y: x**3 - 3 * x * y * y, 2, 1, 1)) < 1e-12 and five(lambda x, y: x**3 + y**3, 2, 1, 1) == 18
    # 1/r in space at (1, 0, 0) and at (1, 2, 2), where r = 3: second derivative -1/r^3 + 3 x^2/r^5
    for p, r in (((1, 0, 0), 1), ((1, 2, 2), 3)):
        bends = [F(-1, r**3) + F(3 * c * c, r**5) for c in p]
        assert sum(bends) == 0
    assert [F(-1) + 3 * c * c for c in (1, 0, 0)] == [2, -1, -1]
    # question 1: 7, 3, 2 and a stain, with 4 in the middle
    assert 4 * 4 - 7 - 3 - 2 == 4
    print('ok')
