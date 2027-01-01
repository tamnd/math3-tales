"""The numbers of P1 13.1: a machine with eight numbers, its period, stripes in the pairs, and the large machine."""
from fractions import Fraction

BIG, TIMES, GONG = 2_147_483_647, 16_807, 2100   # the large wheel, its multiplier, and the start on the wall
SMALL = 1021                                     # the wheel of the two rules that are compared by pairs
RULES = [(5, 1), (5, 2), (3, 1), (4, 1)]         # times, plus: four rules on eight numbers


def row(times, plus, wheel, start, turns):
    """The start and the next states."""
    out = [start]
    for _ in range(turns):
        out.append((times * out[-1] + plus) % wheel)
    return out


def tail_and_ring(times, plus, wheel, start):
    """How many states come before the ring, and how many states the ring has."""
    seen, x = {}, start
    while x not in seen:
        seen[x] = len(seen)
        x = (times * x + plus) % wheel
    return seen[x], len(seen) - seen[x]


def fair(start, turns):
    """The numbers between 0 and 1 of the large machine, without the start."""
    return [x / BIG for x in row(TIMES, 0, BIG, start, turns)[1:]]


CHAIRS = row(5, 1, 8, 0, 8)

if __name__ == '__main__':
    assert CHAIRS == [0, 1, 6, 7, 4, 5, 2, 3, 0] and CHAIRS[5] == 5         # the fifth guest gets chair 5
    assert 5 * 6 + 1 == 31 == 3 * 8 + 7 and 5 * 7 + 1 == 36 == 4 * 8 + 4 and 5 * 4 + 1 == 21 == 2 * 8 + 5
    assert [tail_and_ring(a, c, 8, 0) for a, c in RULES] == [(0, 8), (0, 4), (0, 4), (2, 1)]
    assert row(5, 2, 8, 0, 4) == [0, 2, 4, 6, 0] and row(3, 1, 8, 0, 4) == [0, 1, 4, 5, 0] and row(4, 1, 8, 0, 3) == [0, 1, 5, 5]
    assert all(sum(tail_and_ring(a, c, 8, s)) <= 8 for a in range(8) for c in range(8) for s in range(8))
    # the start that Oliver finds: 0, 1, ..., 7, and who then gets chair 5
    turn = [row(5, 1, 8, s, 8).index(5, 1) for s in range(8)]
    assert turn == [5, 4, 7, 6, 1, 8, 3, 2]
    # the large machine
    assert row(TIMES, 0, BIG, GONG, 3)[1:] == [35_294_700, 492_536_328, 1_656_089_158]
    assert [round(u, 4) for u in fair(GONG, 6)] == [0.0164, 0.2294, 0.7712, 0.1653, 0.8112, 0.8143]
    assert row(TIMES, 0, BIG, 1, 10_000)[-1] == 1_043_618_065               # the test number of Park and Miller, 1988
    left, primes = BIG - 1, [2, 3, 7, 11, 31, 151, 331]                      # 16 807 is a primitive root, so the ring has all BIG - 1 states
    for q in primes:
        while left % q == 0:
            left //= q
    assert left == 1 and all(pow(TIMES, (BIG - 1) // q, BIG) != 1 for q in primes)
    assert 68 < (BIG - 1) / (365.25 * 24 * 3600) < 68.1
    assert TIMES * GONG == 35_294_700 < BIG
    # two rules on 1021 with the same long ring
    assert tail_and_ring(10, 0, SMALL, 37) == (0, 1020) == tail_and_ring(65, 0, SMALL, 37)
    assert row(10, 0, SMALL, 37, 3) == [37, 370, 637, 244] and row(65, 0, SMALL, 37, 3) == [37, 363, 112, 133]
    assert [round(x / SMALL, 5) for x in (37, 370, 637, 244)] == [0.03624, 0.36239, 0.6239, 0.23898]
    for a in (10, 65):
        assert len({(a * x - a * x % SMALL) // SMALL for x in range(1, SMALL)}) == a      # so many lines
        assert all(Fraction(a * x % SMALL, SMALL) == a * Fraction(x, SMALL) - a * x // SMALL for x in range(1, SMALL))
    print('ok')
