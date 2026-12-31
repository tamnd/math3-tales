"""The numbers of the workshop of N1 Chapter 15: rows of biscuits, the hill lamp near mark 0, a lamp with three handles, and the puzzles."""
from fractions import Fraction as F
from itertools import product
from math import factorial, log, pi, sqrt


def rows(length, kinds=(1, 2)):
    """All rows of biscuits with these lengths that fill the length exactly."""
    return [()] if length == 0 else [(k, *r) for k in kinds if k <= length for r in rows(length - k, kinds)]


def times(a, b):
    """The labels of the product of two lamps with finitely many wicks."""
    return [sum(a[k] * b[n - k] for k in range(len(a)) if 0 <= n - k < len(b)) for n in range(len(a) + len(b) - 1)]


def area(x, wicks):
    """The area under the hill 1/(1 + x^2) from 0 to x, with so many burning wicks of its lamp."""
    return sum((-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(wicks))


def far(a, b, c, end=1, parts=2000):
    """The largest distance of a + bx + cx^2 from the hill on -end <= x <= end, and the mark where it is."""
    return max((abs(a + b * x + c * x * x - 1 / (1 + x * x)), -abs(x)) for x in (end * (2 * k / parts - 1) for k in range(parts + 1)))


SHORT = [0, 1, 1]
HANDLES = [(1, 0, 0), (1, 0, -1), (1, 0, -.5), (.95, 0, -.5)]
NEAR = [4 * area(F(1, 5), k) - F(1, 239) for k in (1, 2, 3, 4)]
EDGE = [area(F(1), k) for k in (1, 2, 3, 4)]
DIE = [0, 1, 1, 1, 1, 1, 1]
ODD = ([0, 1, 2, 2, 1], [0, 1, 0, 1, 1, 1, 1, 0, 1])

if __name__ == '__main__':
    # the biscuits
    assert [len(rows(n)) for n in range(1, 9)] == [1, 2, 3, 5, 8, 13, 21, 34]
    assert [len(rows(n, (1, 2, 3))) for n in range(8)] == [1, 1, 2, 4, 7, 13, 24, 44]
    power, table = [1], []
    for _ in range(5):
        power = times(power, SHORT)
        table.append((power + [0] * 6)[1:6])
    assert table == [[1, 1, 0, 0, 0], [0, 1, 2, 1, 0], [0, 0, 1, 3, 3], [0, 0, 0, 1, 4], [0, 0, 0, 0, 1]]
    assert [sum(c) for c in zip(*table, strict=True)] == [1, 2, 3, 5, 8]
    assert str(10 ** 27 // 998998999)[:19] == '1001002004007013024'
    # the hill lamp near mark 0 and at the edge
    assert [f'{float(4 * v):.6f}' for v in NEAR] == ['3.183264', '3.140597', '3.141621', '3.141592']
    assert [f'{float(4 * v):.3f}' for v in EDGE] == ['4.000', '2.667', '3.467', '2.895']
    assert f'{pi:.6f}' == '3.141593' and abs(float(4 * NEAR[3]) - pi) < 1.2e-6
    assert [f'{float(x):.7f}' for x in (F(1, 5), F(1, 375), F(1, 15625), F(1, 546875), F(1, 239))] == [
        '0.2000000', '0.0026667', '0.0000640', '0.0000018', '0.0041841']
    assert F(1, 3 * 239 ** 3) < F(1, 40 * 10 ** 6)
    # at the edge pi has an error of about 1/n after n wicks, so a millionth needs about a million
    assert abs(abs(4 * area(1., 10000) - pi) * 10000 - 1) < 1e-3
    assert f'{4 * (.2 - 1 / 375):.7f}' == '0.7893333' and f'{4 * .1973333 - .0041841:.7f}' == '0.7851491' and f'{4 * .7851491:.6f}' == '3.140596'
    assert 24 * 3.125 == 75 and round(76 / 24, 2) == 3.17 and round(75 / 24, 2) == 3.12
    # the lamp with handles
    assert [round(far(*h)[0], 3) for h in HANDLES] == [.5, .5, .086, .05] and [round(far(*h, .3)[0], 3) for h in HANDLES] == [.083, .007, .038, .05]
    assert [round(-far(*h)[1], 2) for h in HANDLES[:3]] == [1, 1, .64]
    assert round(max(abs(1 - x * x / 2 - 1 / (1 + x * x)) for x in (0, .25, .5, .75, 1)), 3) == .079
    best = [(a / 20, b / 20, c / 20) for a, b, c in product(range(14, 27), range(-4, 5), range(-24, 5)) if far(a / 20, b / 20, c / 20, 1, 200)[0] < .0501]
    assert best == [(.95, 0, -.5)], best
    # the puzzles
    assert F(4, 5) ** 38 * 5 > F(1, 1000) > F(4, 5) ** 39 * 5
    assert factorial(8) == 40320
    assert 10 * (1 - F(1, 200) - F(1, 80000)) == F(9949875, 10 ** 6) and 0 < 9.949875 - sqrt(99) < 1e-6
    assert abs(float(sum(F(n * n, 3 ** n) for n in range(80))) - 1.5) < 1e-12 and F(1, 3) * F(4, 3) / F(2, 3) ** 3 == F(3, 2)
    signs = [1, 1, -1, -1]
    assert abs(sum(signs[k % 4] / (k + 1) for k in range(400000)) - (pi / 4 + log(2) / 2)) < 1e-5 and f'{pi / 4 + log(2) / 2:.3f}' == '1.132'
    assert times(DIE, DIE)[2:] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1] and times(*ODD)[2:] == times(DIE, DIE)[2:]
    print('ok')
