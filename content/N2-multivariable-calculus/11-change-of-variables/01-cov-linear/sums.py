"""The numbers of N2 11.1: the leaning field between four cracks, the three steps, the pond and the snow on the field."""
from fractions import Fraction as F
from math import floor, pi

RULE = ((1, 1), (1, -2))                                   # u = x + y, v = x - 2y
BACK = ((F(2, 3), F(1, 3)), (F(1, 3), F(-1, 3)))           # x = (2u + v)/3, y = (u - v)/3
PAPER = [(0, 0), (0, 3), (1, 3), (1, 0)]                   # the corners A, B, C, D on the paper
HALF_AXES = (3, 2)


def go(m, p):
    return tuple(r[0] * p[0] + r[1] * p[1] for r in m)


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def area(points):
    """The area of a figure with straight sides from its corners, with a sign for the way round."""
    return sum(F(a[0]) * b[1] - F(b[0]) * a[1] for a, b in zip(points, points[1:] + points[:1], strict=True)) / 2


ICE = [go(BACK, p) for p in PAPER]
SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]
STEPS = [lambda p: (p[0] + p[1], p[1]), lambda p: (p[0], -3 * p[1]), lambda p: (p[0], p[1] + p[0])]
STAGES = [SQUARE]
for step in STEPS:
    STAGES.append([step(p) for p in STAGES[-1]])


def boards(n):
    """Squares with side 1/n over the disc of radius 1: how many lie inside, and how many lie inside or touch it. Whole numbers only."""
    inside = touch = 0
    for i in range(n):
        for j in range(n):
            inside += (i + 1) ** 2 + (j + 1) ** 2 <= n * n
            touch += i * i + j * j < n * n
    return 4 * inside, 4 * touch


if __name__ == '__main__':
    assert ICE == [(0, 0), (1, -1), (F(5, 3), F(-2, 3)), (F(2, 3), F(1, 3))]
    assert [go(RULE, p) for p in ICE] == PAPER
    assert abs(area(PAPER)) == 3 and abs(area(ICE)) == 1
    # a second way: the length of one side squared times the width squared is 2 * 1/2
    along, across = (1, -1), (F(1, 2), F(1, 2))
    assert along[0] * across[0] + along[1] * across[1] == 0 and go(RULE, across)[0] == 1
    assert (along[0] ** 2 + along[1] ** 2) * (across[0] ** 2 + across[1] ** 2) == 1
    assert round(2 ** .5, 2) == 1.41 and round(.5 ** .5, 2) == .71
    # the three steps give the rule, and the areas are 1, 1, 3, 3
    assert STAGES[3] == [go(RULE, p) for p in SQUARE] == [(0, 0), (1, 1), (2, -1), (1, -2)]
    assert [area(s) for s in STAGES] == [1, 1, -3, -3] and det(RULE) == -3 and det(BACK) == F(-1, 3)
    assert go(BACK, go(RULE, (5, 7))) == (5, 7)
    # the boards under the disc
    assert [boards(n) for n in (2, 10, 100)] == [(4, 16), (276, 344), (31016, 31796)]
    for n in (2, 10, 100):
        a, b = boards(n)
        assert a / n ** 2 < pi < b / n ** 2
    assert round(6 * pi, 2) == 18.85
    assert round(sum(2 * 2 * (1 - ((k + .5) / 10000 * 6 - 3) ** 2 / 9) ** .5 * 6 / 10000 for k in range(10000)), 2) == 18.85
    # the snow of depth (x + y)^2: on the paper, and a second time on the ice with small squares
    assert sum(F(2 * k + 1, 2000) ** 2 for k in range(1000)) * F(3, 1000) - 1 < F(1, 10 ** 5)
    n, total = 600, 0.0
    for i in range(2 * n):
        for j in range(-n - 50, n):
            x, y = (i + .5) / n, (j + .5) / n
            if 0 <= x + y <= 1 and 0 <= x - 2 * y <= 3:
                total += (x + y) ** 2 / n ** 2
    assert abs(total - 1 / 3) < 2e-3, total
    # the apprentice: two families that are parallel
    assert det(((1, 1), (2, 2))) == 0 and go(((1, 1), (2, 2)), (1, 0)) == go(((1, 1), (2, 2)), (0, 1)) == (1, 2)
    # think about it: x - y from 0 to 2 and x + 3y from 0 to 4
    assert abs(det(((1, -1), (1, 3)))) == 4 and F(2 * 4, 4) == 2
    assert floor(boards(100)[0] / 100) == 310
    print('ok')
