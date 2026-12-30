"""The numbers of A1 13.5: a press that forgets the height, the way back, apples, two scales and a speck of dust."""
from math import hypot, isclose, sqrt

PRESS = ((1, 0, 0), (0, 1, 0))
STALL, STALL_BACK = ((3, 0), (4, 0)), ((3 / 25, 4 / 25), (0, 0))
WIDE, WIDE_BACK = ((5, 0, 0), (0, 2, 0)), ((1 / 5, 0), (0, 1 / 2), (0, 0))
APPLES = ((6, 0), (5, 1), (3, 3), (10, -4))
SUM, SUM_BACK = ((1, 1),), ((.5,), (.5,))
C, READ = ((1, 2), (2, 4)), (3, 1)              # one small and two large pears, and then twice as many
C_BACK = tuple(tuple(v / 25 for v in row) for row in C)
NEAREST, SHORTEST = (1, 2), (.2, .4)
DUST = .000001


def mul(p, q):
    return tuple(tuple(sum(a * b for a, b in zip(row, col, strict=True)) for col in zip(*q, strict=True)) for row in p)


def go(m, p):
    return tuple(sum(a * x for a, x in zip(row, p, strict=True)) for row in m)


def near(p, q):
    return all(isclose(a, b, abs_tol=1e-12) for r, s in zip(p, q, strict=True) for a, b in zip(r, s, strict=True))


def laws(a, b):
    """The four laws of Penrose."""
    there, back = mul(a, b), mul(b, a)
    return near(mul(there, a), a) and near(mul(back, b), b) and near(there, tuple(zip(*there, strict=True))) and near(back, tuple(zip(*back, strict=True)))


if __name__ == '__main__':
    # the height is lost
    assert go(PRESS, (.6, .3, .7)) == go(PRESS, (.6, .3, -2)) == (.6, .3)
    assert laws(PRESS, tuple(zip(*PRESS, strict=True)))
    # the stall: out came (3, 4)
    assert near([go(STALL_BACK, (3, 4))], [(1, 0)]) and laws(STALL, STALL_BACK)
    assert hypot(3, 4) == 5 and near(mul(STALL_BACK, STALL), ((1, 0), (0, 0)))
    assert near([go(mul(STALL_BACK, STALL), (1, 3))], [(1, 0)])
    assert laws(WIDE, WIDE_BACK)
    # apples
    assert all(x + y == 6 for x, y in APPLES) and [round(hypot(*p), 2) for p in APPLES] == [6, 5.1, 4.24, 10.77]
    assert near([go(SUM_BACK, (6,))], [(3, 3)]) and laws(SUM, SUM_BACK)
    assert 5 * 5 + 1 == 26 and 3 * 3 + 3 * 3 + 2 * 2 + 2 * 2 == 26      # (5, 1) is (3, 3) and (2, -2), at a right angle
    # two scales
    misses = {w: hypot(w - 3, 2 * w - 1) for w in (3, .5, 1)}
    assert {w: round(m, 2) for w, m in misses.items()} == {3: 5, .5: 2.5, 1: 2.24}
    assert min(misses.values()) == min(hypot(k / 1000 - 3, 2 * k / 1000 - 1) for k in range(4001))
    assert (3 - 1) * 1 + (1 - 2) * 2 == 0       # the miss is at a right angle to (1, 2)
    assert near([go(C_BACK, READ)], [SHORTEST]) and near([go(C, SHORTEST)], [NEAREST]) and laws(C, C_BACK)
    assert .2 + 2 * .4 == 1 and round(hypot(*SHORTEST), 2) == .45 and hypot(1, 0) == 1 and hypot(0, .5) == .5
    # the four laws and the scales: (1, 0) also gives (1, 2), and its shadow on the row space is the shortest answer
    assert go(C, (1, 0)) == (1, 2) and near([go(mul(C_BACK, C), (1, 0))], [SHORTEST])
    # dust
    assert round(1 / DUST) == 1000000 and round(.01 / DUST) == 10000
    # think about it
    assert laws(((2, 0), (0, 0)), ((.5, 0), (0, 0))) and near([go(((.5, 0), (0, 0)), (6, 4))], [(3, 0)]) and go(((2, 0), (0, 0)), (3, 0)) == (6, 0)
    assert near([go(((1 / 5,), (2 / 5,)), (10,))], [(2, 4)]) and laws(((1, 2),), ((1 / 5,), (2 / 5,))) and 2 + 2 * 4 == 10
    assert isclose(sqrt(2) ** 2, 2)
