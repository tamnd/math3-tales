"""The workshop of N1 Chapter 14: every number of the play, the experiments and the puzzles. Run it, and it checks itself."""
from fractions import Fraction as F
from math import factorial, sqrt

# the four boards of the play: height on day n, plan, left end, right end
BOARDS = [
    (lambda n, x: x**n, lambda x: 0 if x < 1 else 1, 0, 1),
    (lambda n, x: sqrt(x * x + 1 / n**2), abs, -1, 1),
    (lambda n, x: n * x / (1 + n * n * x * x), lambda x: 0, 0, 1),
    (lambda n, x: x**n, lambda x: 0, 0, .9),
]
DAYS = (1, 10, 100, 1000)


def late(board, n):
    """The place where Alice looks on day n."""
    return (.5**(1 / n), 0, 1 / n, .9)[board]


def found(board, n):
    f, plan, _, _ = BOARDS[board]
    x = late(board, n)
    return abs(f(n, x) - plan(x))


def hill(n, x):
    """The hill of Tale 14.6 after n evenings."""
    x = F(x)
    return sum((abs(2**k * x - round(2**k * x)) / 2**k for k in range(n)), F(0))


def length(n):
    w = F(1, 2**n)
    return sum(sqrt(float(w)**2 + float(hill(n, (j + 1) * w) - hill(n, j * w))**2) for j in range(2**n))


def area(n):
    w = F(1, 2**n)
    return sum((hill(n, j * w) + hill(n, (j + 1) * w)) / 2 * w for j in range(2**n))


def bend(x, points=((0, 12), (6, 0), (12, 12))):
    """The point of the curve with three handles at the part x."""
    a, b, c = points
    return tuple((1 - x)**2 * p + 2 * x * (1 - x) * q + x * x * r for p, q, r in zip(a, b, c, strict=True))


def shine(n, x):
    """1 + x + ... + x**n"""
    return sum(x**k for k in range(n + 1))


if __name__ == '__main__':
    table = [[found(b, n) for n in DAYS] for b in range(4)]
    assert [round(v, 6) for v in table[0]] == [.5] * 4 and [round(v, 6) for v in table[2]] == [.5] * 4
    assert [round(v, 6) for v in table[1]] == [1, .1, .01, .001]
    assert [round(v, 3) for v in table[3][:2]] == [.9, .349] and round(table[3][2], 6) == .000027
    assert [round(late(0, n), 5) for n in DAYS] == [.5, .93303, .99309, .99931]
    # nothing on the two good boards and on the mole's board is worse than what Alice finds
    for b in (1, 2, 3):
        f, plan, left, right = BOARDS[b]
        for n in DAYS:
            assert max(abs(f(n, x) - plan(x)) for x in (left + (right - left) * i / 5000 for i in range(5001))) <= found(b, n) + 1e-12
    assert .9**21 > .1 > .9**22
    # three handles, measured in centimetres
    assert [bend(x) for x in (.25, .5, .75)] == [(3, 7.5), (6, 6), (9, 7.5)]
    assert bend(.5, ((0, 12), (6, 4), (12, 12))) == (6, 8)
    # the hill on squared paper
    assert [int(16 * hill(4, F(j, 16))) for j in range(17)] == [0, 4, 6, 8, 8, 10, 10, 10, 8, 10, 10, 10, 8, 8, 6, 4, 0]
    assert [round(16 * length(n), 1) for n in (1, 2, 3, 4)] == [22.6, 25.9, 29.6, 32.1]
    assert [float(256 * area(n)) for n in (1, 2, 3, 4)] == [64, 96, 112, 120]
    # puzzles
    assert [int(16 * (hill(4, F(6, 16)) - hill(4, F(5, 16)))), int(8 * (hill(3, F(3, 8)) - hill(3, F(2, 8))))] == [0, 1]
    assert abs(hill(40, F(1, 5)) - F(8, 15)) < F(1, 10**11)
    assert sum(10**k / factorial(k) for k in range(80)) < 22027 and 10**20 / factorial(20) < 42
    for n in (1, 5, 40):
        assert max((i / 4000)**n * (1 - i / 4000) for i in range(4001)) <= 1 / (n + 1)
    assert [round(shine(n, .5), 3) for n in (1, 2, 5, 10)] == [1.5, 1.75, 1.969, 1.999]
    assert [round(shine(n, .9), 2) for n in (1, 2, 5, 10)] == [1.9, 2.71, 4.69, 6.86]
    assert [shine(n, -1) for n in (1, 2, 5, 10)] == [0, 1, 0, 1]
    assert [shine(n, 2) for n in (1, 2, 5, 10)] == [3, 7, 63, 2047]
    print('ok')
