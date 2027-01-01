"""The numbers of the workshop of A2 6: the coins on books, the five curtains of the first play, the beans, the bell of the second play, and the puzzles."""
import sys
from fractions import Fraction as F
from math import comb
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, beside, block, left, less, mul, named, parts, power, rank, ranks

CURTAINS = ((3, 3, 2), (4, 2, 1, 1), (5, 3), (7, 1), (2, 2, 2, 2))
BELL = 10
HALF, THIRDS = F(1, 2), F(2, 3)
MAP = (4, 2, 1)


def fitting(calls):
    """All sets of stairs whose first calls are these."""
    return [p for p in parts(calls[0]) if left(p, len(calls) - 1) == list(calls)]


def enough(sizes):
    """After how many beats only one set fits what was called."""
    return next(k for k in range(sum(sizes) + 1) if len(fitting(left(sizes, k))) == 1)


def noise(m, falls, r):
    """What a 1 on step falls + 1 has brought to step 1 after m beats."""
    return comb(m, falls) * r ** (m - falls) if m >= falls else 0 * r


def cups(k, r, start, beats):
    """The beans on step 1, 2, ..., k, beginning with all of them on the top step."""
    v, out = (0,) * (k - 1) + (start,), []
    for _ in range(beats + 1):
        out.append(v)
        v = at(block(k, r), v)
    return out


def loudest(falls, r):
    return max(noise(m, falls, r) for m in range(1, 400))


def rings(falls):
    """The smallest number with two digits after the point at which the noise reaches the bell."""
    return next(F(c, 100) for c in range(50, 100) if loudest(falls, F(c, 100)) >= BELL)


if __name__ == '__main__':
    # the books: eight coins on a set of 3, 2, 2 and 1, and every other set is named from its calls too
    assert left((3, 2, 2, 1), 3) == [8, 4, 1, 0] == ranks(beside(block(3), block(2), block(2), block(1)), 3)
    assert fitting((8, 4, 1)) == [(3, 2, 2, 1)] and len(fitting((8, 4))) > 1
    for n in range(1, 9):
        for p in parts(n):
            assert tuple(named(left(p, n + 1))) == p and ranks(beside(*[block(k) for k in p]), n) == left(p, n)
    assert len(parts(8)) == 22
    # the curtains
    assert [left(c, max(c)) for c in CURTAINS] == [[8, 5, 2, 0], [8, 4, 2, 1, 0], [8, 6, 4, 2, 1, 0], [8, 6, 5, 4, 3, 2, 1, 0], [8, 4, 0]]
    assert [enough(c) for c in CURTAINS] == [3, 3, 4, 2, 2]
    assert fitting((8, 5, 2)) == [(4, 2, 2), (3, 3, 2)] and fitting((8, 4, 2)) == [(4, 2, 1, 1), (3, 3, 1, 1)] and fitting((8, 6, 4, 2)) == [(5, 3), (4, 4)]
    assert fitting((8, 6, 5)) == [(7, 1)] and fitting((8, 4, 0)) == [(2, 2, 2, 2)]
    # four claps for eight coins, and three are not enough
    assert max(enough(p) for p in parts(8)) == 4 == enough((4, 4))
    assert [max(enough(p) for p in parts(n)) for n in range(2, 13)] == [n // 2 for n in range(2, 13)]
    # the beans with halves and with two thirds
    half, third = cups(2, HALF, 64, 7), cups(2, THIRDS, 81, 5)
    assert [v[0] for v in half] == [0, 64, 64, 48, 32, 20, 12, 7] and [v[1] for v in half] == [64, 32, 16, 8, 4, 2, 1, HALF]
    assert [v[0] for v in third] == [0, 81, 108, 108, 96, 80] and [v[1] for v in third[:5]] == [81, 54, 36, 24, 16]
    assert all(x.denominator == 1 for v in third[:5] for x in map(F, v)) and third[5][1].denominator == 3
    assert all(half[m][0] == 64 * noise(m, 1, HALF) for m in range(8)) and all(third[m][0] == 81 * noise(m, 1, THIRDS) for m in range(6))
    assert max(a + b for a, b in half) == 96 and max(a + b for a, b in third) == 144
    # the bell
    assert rings(1) == F(97, 100) and rings(2) == F(83, 100)
    words = {(1, 96): '9.39', (1, 97): '12.45', (2, 82): '9.22', (2, 83): '10.28', (1, 90): '3.87', (1, 99): '36.97'}
    for (falls, c), word in words.items():
        assert F(round(loudest(falls, F(c, 100)) * 100), 100) == F(word), (falls, c)
    assert next(m for m in range(1, 99) if noise(m, 1, F(97, 100)) >= BELL) == 16 and next(m for m in range(1, 99) if noise(m, 2, F(83, 100)) >= BELL) == 10
    for falls, c, beats in ((1, 95, {19, 20}), (1, 96, {24, 25}), (1, 97, {33}), (1, 98, {49, 50}), (2, 81, {10}), (2, 82, {11}), (2, 83, {11}), (2, 84, {12})):
        assert {m for m in range(1, 400) if noise(m, falls, F(c, 100)) == loudest(falls, F(c, 100))} == beats, (falls, c)
    # puzzle 1 and 2
    assert [p for p in parts(6) if p[0] <= 3] == [(3, 3), (3, 2, 1), (3, 1, 1, 1), (2, 2, 2), (2, 2, 1, 1), (2, 1, 1, 1, 1), (1,) * 6]
    assert len(parts(4)) * len(parts(2)) == 10
    # puzzle 3
    good = beside(block(3), block(1), block(2, 5))
    assert ranks(good, 4) == [6, 4, 3, 2, 2] and not fitting((6, 3, 2, 0)) and not fitting((6, 5, 3))
    assert ranks(less(good, 1), 1) == [6, 6]
    # puzzle 4
    a, b = ((3, 1, 0), (-1, 1, 0), (1, 1, 2)), ((3, 1, 0), (-1, 1, 0), (1, 0, 2))
    assert ranks(less(a, 2), 2) == [3, 1, 0] and ranks(less(b, 2), 3) == [3, 2, 1, 0]
    assert at(less(b, 2), (1, 0, 0)) == (1, -1, 1) and at(less(b, 2), (1, -1, 1)) == (0, 0, 1) and at(less(b, 2), (0, 0, 1)) == (0, 0, 0)
    assert all(at(less(a, 2), (x, y, z)) == (x + y, -x - y, x + y) for x in range(-2, 3) for y in range(-2, 3) for z in range(-2, 3))
    # puzzle 5: three cups
    assert [v[0] for v in cups(3, HALF, 64, 8)] == [0, 0, 64, 96, 96, 80, 60, 42, 28] == [64 * noise(m, 2, HALF) for m in range(9)]
    # puzzle 6: every second beat, every third beat
    for k in range(1, 9):
        for d in (2, 3, 4):
            p = tuple(sorted((len(range(j, k, d)) for j in range(d) if j < k), reverse=True))
            assert tuple(named(ranks(power(block(k), d), k + 1))) == p
    assert named(ranks(power(block(5), 2), 6)) == [3, 2] and named(ranks(power(block(7), 3), 8)) == [3, 2, 2]
    # puzzle 7: no square root of one stair of two steps, but one with a single step beside it
    assert named(ranks(mul(block(3), block(3)), 4)) == [2, 1]
    small = [((w, x), (y, z)) for w in range(-4, 5) for x in range(-4, 5) for y in range(-4, 5) for z in range(-4, 5)]
    assert not [m for m in small if mul(m, m) == block(2)]
    # puzzle 8
    for m in (a, b, good):
        for c in (0, 2, 5):
            assert ranks(less(m, c), 6) == ranks(less(tuple(zip(*m, strict=True)), c), 6)
    # puzzle 9
    assert power(block(2, 1), 5) == ((1, 5), (0, 1))
    # the map in the notebook
    assert left(MAP, 4) == [7, 4, 2, 1, 0] and rank(beside(*[block(k) for k in MAP])) == 4
    # the next door: a quarter turn
    q = ((0, -1), (1, 0))
    assert mul(q, q) == ((-1, 0), (0, -1)) and at(q, (1, 0)) == (0, 1)
    print('ok')
