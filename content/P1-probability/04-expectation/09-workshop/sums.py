"""The numbers of the workshop of P1 4: a ruler on two fingers, ten shuffled cards, eight slips with a promise, and eight puzzles."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations
from math import factorial
from random import Random

RULER = 6                                               # the ruler of our kitchen weighs as much as 6 coins
RODS = {'A': {15: RULER}, 'B': {0: 3, 15: RULER}, 'C': {3: 2, 15: RULER, 30: 4}}
ROW = (3, 2, 7, 1, 5, 9, 4, 8, 10, 6)                   # one shuffled row of ten cards
MARKS = (0, 10, 20, 30, 40, 50)
WILD = (0, 20, 20, 20, 20, 20, 20, 40)                  # eight slips, two of them far away
SEED, ROUNDS = 4, 20
GRIP = F(3, 2)                                          # a resting finger holds this much better than a sliding one


def balance(rod):
    return F(sum(x * w for x, w in rod.items()), sum(rod.values()))


def loads(m, a, b, total=1):
    """What the finger at a and the finger at b carry if the rod balances at m."""
    return F(total * (b - m), b - a), F(total * (m - a), b - a)


def slides(m, a, b, gap=1):
    """The places of the two fingers after each slide: the finger that is farther from m moves."""
    way = [(F(a), F(b))]
    while way[-1][1] - way[-1][0] >= gap:
        a, b = way[-1]
        way.append((m - (b - m) / GRIP, b) if m - a > b - m else (a, m + (m - a) / GRIP))
    return way


def matches(row):
    return sum(c == i for i, c in enumerate(row, 1))


def records(row):
    return sum(c > max(row[:i], default=0) for i, c in enumerate(row))


def rounds(seed=SEED, n=ROUNDS):
    """n shuffled rows from a fixed start: matches and records of each."""
    rng, out = Random(seed), []
    for _ in range(n):
        row = list(range(1, 11))
        rng.shuffle(row)
        out.append((matches(row), records(row)))
    return out


def mean(values):
    return F(sum(values), len(values))


def var(values):
    return mean([v * v for v in values]) - mean(values) ** 2


if __name__ == '__main__':
    # the ruler: 3 coins at one end move the balance point from 15 to 10, so the ruler weighs 6 coins
    assert [balance(RODS[k]) for k in 'ABC'] == [15, 10, 18]
    assert 3 * 10 == 5 * RULER and balance({0: 9, 15: RULER}) == 6 and 9 * 6 == 6 * 9 == 54
    assert loads(12, 2, 17) == (F(1, 3), F(2, 3)) and loads(18, 2, 26, 12) == (4, 8)
    for k, rod in RODS.items():
        way = slides(balance(rod), 2, 28)
        assert all(a < balance(rod) < b for a, b in way) and way[-1][1] - way[-1][0] < 1
        print(k, len(way) - 1, [(round(float(a), 1), round(float(b), 1)) for a, b in way])
    # the cards
    assert sorted(ROW) == list(range(1, 11)) and matches(ROW) == 3 and records(ROW) == 4
    small = list(permutations(range(1, 6)))
    assert mean([matches(r) for r in small]) == 1 and mean([records(r) for r in small]) == sum(F(1, k) for k in range(1, 6))
    tenth = sum(F(1, k) for k in range(1, 11))
    assert tenth == F(7381, 2520) and round(float(tenth), 2) == 2.93
    seen = rounds()
    print(seen, sum(a for a, _ in seen), sum(b for _, b in seen))
    none = sum(F((-1) ** k, factorial(k)) for k in range(11))
    print('no match', float(none))
    # the slips
    assert mean(WILD) == 20 and var(WILD) == 100 and F(2, 8) == F(1, 4)
    best = {}
    for slips in combinations_with_replacement(MARKS, 8):
        if mean(slips) == 20 and var(slips) <= 100:
            for d in (10, 20, 30):
                best[d] = max(best.get(d, 0), sum(abs(x - 20) >= d for x in slips))
    assert best == {10: 8, 20: 2, 30: 0} and 8 * 100 == 800 == 2 * 20 ** 2 and 30 ** 2 == 900
    assert var((10,) * 4 + (30,) * 4) == 100
    # puzzles
    assert F(60 + 3 * 8, 40) == F(21, 10) and 60 + 24 == 84 == 40 * F(21, 10)
    assert mean([0] * 99 + [100]) == 1
    assert 5 * F(2, 9) == F(10, 9)
    seats = [r for r in permutations(range(6))]         # the same with 3 couples: chairs 0 to 5 in a ring
    assert mean([sum(abs(r[2 * i] - r[2 * i + 1]) in (1, 5) for i in range(3)) for r in seats]) == 3 * F(2, 5)
    assert var((0, 12)) == 36 and F(12 ** 2, 12) == 12
    assert F(5, 12) < F(1, 2)
    assert 3 ** 2 + 1 == 10 and mean([4, 16]) == 10 and mean([2, 4]) == 3 and var([2, 4]) == 1
    assert 1 + F(4, 3) + 2 + 4 == F(25, 3) and round(25 / 3, 2) == 8.33
    game = {('H',): F(1, 2), ('T', 'H'): F(1, 4), ('T', 'T', 'H'): F(1, 8), ('T', 'T', 'T'): F(1, 8)}
    assert sum(p * len(g) for g, p in game.items()) == F(7, 4)
    assert sum(p * g.count('H') for g, p in game.items()) == F(7, 8) == sum(p * g.count('T') for g, p in game.items())
    print('ok')
