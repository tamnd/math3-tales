"""The numbers of tale 10.1: the snow of the height xy on a floor of 1 by 1, its lower sums and its upper sums."""
from fractions import Fraction as F


def snow(x, y):
    return x * y


def nets(n, m=None):
    """The fields of the net with n strips to the east and m strips to the north."""
    m = m or n
    return [(F(i, n), F(j, m), F(i + 1, n), F(j + 1, m)) for i in range(n) for j in range(m)]


def lowest(a, b, c, d):
    return snow(a, b)


def highest(a, b, c, d):
    return snow(c, d)


def total(rule, n, m=None):
    return sum(rule(*q) * (q[2] - q[0]) * (q[3] - q[1]) for q in nets(n, m))


def lower(n):
    return total(lowest, n)


def upper(n):
    return total(highest, n)


LOW, HIGH = lower(4), upper(4)
ROWS = (1, 2, 4, 8, 100)
BRACKET = {n: (lower(n), upper(n)) for n in ROWS}

if __name__ == '__main__':
    assert (LOW, HIGH) == (F(9, 64), F(25, 64))
    assert [[int(16 * lowest(*q)) for q in nets(4) if q[1] == F(j, 4)] for j in (3, 2, 1, 0)] == [[0, 3, 6, 9], [0, 2, 4, 6], [0, 1, 2, 3], [0, 0, 0, 0]]
    assert [[int(16 * highest(*q)) for q in nets(4) if q[1] == F(j, 4)] for j in (3, 2, 1, 0)] == [[4, 8, 12, 16], [3, 6, 9, 12], [2, 4, 6, 8], [1, 2, 3, 4]]
    assert sum(16 * lowest(*q) for q in nets(4)) == 36 == (0 + 1 + 2 + 3)**2
    assert sum(16 * highest(*q) for q in nets(4)) == 100 == (1 + 2 + 3 + 4)**2
    assert 1000 * LOW == F(140625, 1000) and 1000 * HIGH == F(390625, 1000)  # litres: 14 full glasses, and 39
    for n in range(1, 101):  # the two formulas, and the gap
        if n <= 20 or n == 100:
            assert lower(n) == F(n - 1, 2 * n)**2 and upper(n) == F(n + 1, 2 * n)**2
        assert F(n + 1, 2 * n)**2 - F(n - 1, 2 * n)**2 == F(1, n)
        assert F(n - 1, 2 * n)**2 < F(1, 4) < F(n + 1, 2 * n)**2
    assert BRACKET[1] == (0, 1) and BRACKET[2] == (F(1, 16), F(9, 16)) and BRACKET[8] == (F(49, 256), F(81, 256))
    assert [float(round(v, 4)) for v in BRACKET[8]] == [.1914, .3164] and [float(v) for v in BRACKET[100]] == [.245025, .255025]
    # one field, from 1/2 to 3/4 both ways, is cut into four: heights in sixty-fourths of a metre
    small = [q for q in nets(8) if q[0] >= F(1, 2) and q[2] <= F(3, 4) and q[1] >= F(1, 2) and q[3] <= F(3, 4)]
    assert [64 * lowest(*q) for q in small] == [16, 20, 20, 25] and 64 * lowest(F(1, 2), F(1, 2), 0, 0) == 16
    assert [64 * highest(*q) for q in small] == [25, 30, 30, 36]
    # two different nets: the milkman has 4 by 4, Oliver has 3 by 3, and the lines of both together
    lines = sorted({F(i, 4) for i in range(5)} | {F(i, 3) for i in range(4)})
    both = [(a, b, c, d) for a, c in zip(lines, lines[1:], strict=False) for b, d in zip(lines, lines[1:], strict=False)]
    low = sum(lowest(*q) * (q[2] - q[0]) * (q[3] - q[1]) for q in both)
    high = sum(highest(*q) * (q[2] - q[0]) * (q[3] - q[1]) for q in both)
    assert len(both) == 36 and LOW < low < high < upper(3) == F(4, 9)
    assert (round(float(low), 3), round(float(high), 3)) == (.162, .357)
    # the cat of 4 litres
    assert 1000 * (upper(20) - lower(20)) == 50 and F(1000, 250) == 4
    # the middle of each field gives the volume, here without a mistake
    assert sum(snow((a + c) / 2, (b + d) / 2) * (c - a) * (d - b) for a, b, c, d in nets(4)) == F(1, 4)
    # a chest of 2 by 1 by 1 cut into 8 crates, each with its own weight for one unit of volume
    assert 2 * 1 * 1 == 8 * F(1, 2)**2 * 1
    print('ok')
