"""Checks each number of P1 3.4: 256 shells in nine bowls, bars and stairs, the wrong pour, the puzzles and the play."""
from fractions import Fraction as F
from itertools import product
from math import comb

PEOPLE = 8


def pour(heaps, share=F(1, 2), right_first=True):
    """One more person: the share of each heap moves one bowl to the right."""
    h = [F(x) for x in heaps] + [F(0)]
    for k in (reversed(range(len(heaps))) if right_first else range(len(heaps))):
        moved = h[k] * share
        h[k] -= moved
        h[k + 1] += moved
    return h


def rows(n, start=256):
    out = [[F(start)]]
    for _ in range(n):
        out.append(pour(out[-1]))
    return out


ROWS = rows(PEOPLE)
BARS = [int(x) for x in ROWS[-1]]
STAIRS = [sum(BARS[:k + 1]) for k in range(9)]
GAME = [(1, 2), (1, 2), (1, 4), (1, 1)]          # the four people of the play


if __name__ == '__main__':
    assert BARS == [1, 8, 28, 56, 70, 56, 28, 8, 1] == [comb(8, k) for k in range(9)] and sum(BARS) == 256 == 2 ** 8
    assert BARS == [sum(sum(s) == k for s in product((0, 1), repeat=8)) for k in range(9)]
    assert all(x.denominator == 1 for r in ROWS for x in r)
    assert ROWS[1] == [128, 128] and ROWS[2] == [64, 128, 64] and ROWS[3] == [32, 96, 96, 32] and ROWS[4] == [16, 64, 96, 64, 16]
    assert ROWS[7] == [2, 14, 42, 70, 70, 42, 14, 2]
    # the noon queue of 3.1
    assert [x / 256 for x in ROWS[3]] == [F(1, 8), F(3, 8), F(3, 8), F(1, 8)]
    # from the wrong end
    assert pour([128, 128], right_first=False) == [64, 96, 96]
    # one shell is under the cat
    assert sum(BARS[1:]) == 255
    # the stairs
    assert STAIRS == [1, 9, 37, 93, 163, 219, 247, 255, 256]
    assert STAIRS[3] == 93 and BARS[3] == 56 and STAIRS[2] == 37 and 37 + 56 == 93 and 256 - STAIRS[4] == 93 and 256 - STAIRS[3] == 163
    assert F(1, 3) < F(93, 256) < F(3, 8) and round(93 / 256, 2) == .36 and round(56 / 256, 2) == .22
    assert F(37 + 93, 2) == 65                       # Alice's rope at two and a half
    # five friends, 32 beans
    assert rows(5, 32)[-1] == [1, 5, 10, 10, 5, 1]
    # puzzles
    four = rows(4, 16)[-1]
    assert four == [1, 4, 6, 4, 1] and sum(four[:3]) == 11
    w = {1: F(2, 10), 4: F(5, 10), 6: F(3, 10)}
    assert [sum(p for x, p in w.items() if x <= t) for t in (1, 4, 5, 6)] == [F(2, 10), F(7, 10), F(7, 10), 1]
    assert sum(F(1, 2 ** k) for k in range(1, 5)) == F(15, 16) and F(1, 2 ** 5) == F(1, 32)
    # the card: fourteen corps in twenty years
    kicks = [144, 91, 32, 11, 2]
    assert sum(kicks) == 280 == 14 * 20 and sum(k * n for k, n in enumerate(kicks)) == 196 and F(196, 280) == F(7, 10)
    # the play: 64 shells
    h, seen = [F(64)], []
    for a, b in GAME:
        h = pour(h, F(a, b))
        seen.append([int(x) for x in h])
        assert all(x.denominator == 1 for x in h)
    assert seen == [[32, 32], [16, 32, 16], [12, 28, 20, 4], [0, 12, 28, 20, 4]]
    print('P1 3.4: all numbers agree')
