"""The numbers of the workshop of N1 Chapter 6: four ropes on four slopes, a rubber band, a table that wobbles, the puzzles and the cork."""
import runpy
from fractions import Fraction as F
from math import sqrt
from pathlib import Path

path = runpy.run_path(str(Path(__file__).parent.parent / '01-int-ivt' / 'sums.py'))
H, height, halve = path['H'], path['height'], path['halve']
ROPES = (100, 30, 10, 1)                                                         # metres


def hut(r):
    """The worst that two walkers find on the path of the hut, if they are one rope apart. The ends of a worst stretch lie at posts."""
    return max(max(abs(height(p + r) - height(p)) for p in range(0, 3201 - r)), max(abs(height(p) - height(p - r)) for p in range(r, 3201, 50)))


def meadow(r):
    """100 times the root of x, with x in kilometres: the worst place is the beginning."""
    return 100 * sqrt(r / 1000)


def row(r, step):
    """The first n for which the two walkers are nearer than the rope. step(n) is their distance in kilometres."""
    return next(n for n in range(1, 5000) if step(n) * 1000 < r)


def wall(r):
    return row(r, lambda n: F(1, n) - F(1, n + 1))


def hill(r):
    return row(r, lambda n: F(1, n))


def stays(left, right, length=10):
    """The mark of the rubber band that does not move, when the ends are pulled out by left and right."""
    return F(length * left, left + right)


# the floor under the four feet, in millimetres, for each 15 degrees of a quarter turn; the foot A ends where B began, and so on
FLOOR = {'A': [0, 1, 2, 3, 3, 4, 4], 'B': [4, 4, 3, 3, 2, 2, 2], 'C': [2, 1, 0, 0, 1, 1, 1], 'D': [1, 1, 2, 2, 1, 1, 0]}
WOBBLE = [a + c - b - d for a, b, c, d in zip(*FLOOR.values(), strict=True)]


def cork(t):
    """Metres from the bridge after t seconds."""
    return F(t) ** 2 / 10


def mean(d):
    """The mean speed from second 10 on, over d seconds."""
    return (cork(10 + F(d)) - cork(10)) / F(d)


if __name__ == '__main__':
    # one rope
    assert [float(hut(r)) for r in ROPES] == [32, 9.6, 3.2, .32], [float(hut(r)) for r in ROPES]
    assert [round(meadow(r), 1) for r in ROPES] == [31.6, 17.3, 10, 3.2]
    assert [wall(r) for r in ROPES] == [3, 6, 10, 32] and [hill(r) for r in ROPES] == [11, 34, 101, 1001]
    assert [round(1000 / (n * (n + 1)), 2) for n in (3, 6, 10, 32)] == [83.33, 23.81, 9.09, .95]
    assert [round(1000 / n, 2) for n in (11, 34, 101, 1001)] == [90.91, 29.41, 9.9, 1.0]
    assert all(20 < 10 * (n + F(1, n))**2 - 10 * n**2 < 20.1 for n in (11, 34, 101, 1001))
    assert [10 * n * n for n in (11, 34, 101, 1001)] == [1210, 11560, 102010, 10020010]
    # the rubber band: from 10 to 20 on the ruler
    for left, right, mark in ((3, 2, 16), (2, 3, 14), (1, 4, 12), (4, 4, 15), (0, 5, 10)):
        x = stays(left, right)
        assert 10 + x == mark and -left + (10 + left + right) * x / 10 == x
    assert (10 + 3 + 2) / 10 == 1.5
    # the table
    f = FLOOR
    assert f['A'][-1] == f['B'][0] and f['B'][-1] == f['C'][0] and f['C'][-1] == f['D'][0] and f['D'][-1] == f['A'][0]
    assert WOBBLE == [-3, -3, -3, -2, 1, 2, 3] and WOBBLE[-1] == -WOBBLE[0] and 45 + 15 * F(2, 3) == 55
    assert [(f['A'][i] + f['C'][i], f['B'][i] + f['D'][i]) for i in (0, 2, 3, 4, 6)] == [(2, 5), (2, 5), (3, 5), (4, 3), (5, 2)]
    # puzzles
    assert 2**9 < 1000 <= 2**10 and 2**18 < 320000 <= 2**19
    rows, a, b = halve(lambda x: x**4 - x - 1, 1, 2, 0, 2)
    assert (a, b) == (1, F(5, 4)) and [float(r[3]) for r in rows] == [2.5625, .19140625]
    assert [2 * x**3 - 7 * x + 30 for x in (-3, -2)] == [-3, 28]
    assert max(1 - abs(F(k, 10)) for k in range(-20, 11)) == 1 and min(1 - abs(F(k, 10)) for k in range(-20, 11)) == -1

    def flat(x):
        return F(x) / (1 + F(x))
    grid = [F(k, 7) for k in range(60)]
    assert all(abs(flat(x) - flat(y)) <= abs(x - y) and flat(x) - flat(y) == (x - y) / ((1 + x) * (1 + y)) for x in grid for y in grid)
    assert flat(9) == F(9, 10) and flat(99) == F(99, 100) and all(flat(x) / (1 - flat(x)) == x for x in grid)
    assert all((n + 1)**2 - n**2 == 2 * n + 1 for n in range(9))
    # up, down, up: each value of the zigzag comes three times

    def zigzag(x):
        n, r = x // 1, x % 1
        return n + (3 * r if 3 * r <= 1 else 2 - 3 * r if 3 * r <= 2 else 3 * r - 2)
    fine = [F(k, 30) for k in range(-150, 151)]
    assert [sum(zigzag(x) == v for x in fine) for v in (0, F(1, 2), 1, F(7, 10))] == [3, 3, 3, 3]
    # the cork
    assert [cork(t) for t in (0, 5, 10, 11)] == [0, 2.5, 10, F('12.1')]
    assert [mean(d) for d in (1, '0.1', '0.01', '0.001')] == [F('2.1'), F('2.01'), F('2.001'), F('2.0001')]
    assert mean(-1) == F('1.9') and all(mean(d) == 2 + F(d) / 10 for d in (3, -4, '0.5'))
    print('ok')
