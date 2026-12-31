"""The sums of the workshop of D1 Chapter 15: three cupboards, lids, a bottle top, the puzzles, and the way to Chapter 16."""
import random
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, sqrt


def cupboards(who):
    """You name cupboard 1. The cases (medal, opened) with their weights. The keeper avoids the medal, the wind does not."""
    cases = {}
    for medal in (1, 2, 3):
        doors = [d for d in (2, 3) if who == 'wind' or d != medal]
        for d in doors:
            cases[medal, d] = F(1, 3) / len(doors)
    return cases


def change_wins(who):
    """The chance that changing finds the medal, if the opened cupboard is empty."""
    left = {(m, d): w for (m, d), w in cupboards(who).items() if m != d}
    return sum(w for (m, d), w in left.items() if m != 1) / sum(left.values())


def right(ways):
    return Counter(sum(lid == jar for jar, lid in enumerate(way)) for way in ways)


ONCE = right(permutations(range(4)))  # each lid is used once
BAG = right(product(range(4), repeat=4))  # each lid goes back into the bag


def mean(count):
    return F(sum(k * n for k, n in count.items()), sum(count.values()))


def variance(count):
    return F(sum(k * k * n for k, n in count.items()), sum(count.values())) - mean(count) ** 2


THROWS = (25, 100, 400, 10000)
TOP = .6  # the chance of the top that the computer throws for the picture


def bound(t, far=F(1, 10)):
    """The most weight for a share of t throws that is wrong by far or more."""
    return min(F(1), F(1, 4 * t) / far ** 2)


def runs(n=400, seeds=(3, 5, 8)):
    """For each seed: the share of hits after 1, 2, ..., n throws."""
    out = []
    for seed in seeds:
        rng, hits, share = random.Random(seed), 0, []
        for t in range(1, n + 1):
            hits += rng.random() < TOP
            share.append(hits / t)
        out.append(share)
    return out


GUESTS = (10, 23, 40, 60)
GROUPS = {n: comb(n, 7) for n in GUESTS}

if __name__ == '__main__':
    # the medal: after one Saturday the share is 0 or 1; one hundred forecasts of one in ten
    assert sqrt(.09 / 100) == .03
    # the cupboards
    assert cupboards('keeper') == {(1, 2): F(1, 6), (1, 3): F(1, 6), (2, 3): F(1, 3), (3, 2): F(1, 3)}
    assert set(cupboards('wind').values()) == {F(1, 6)} and len(cupboards('wind')) == 6
    assert change_wins('keeper') == F(2, 3) and change_wins('wind') == F(1, 2)
    # the lids
    assert ONCE == {0: 9, 1: 8, 2: 6, 4: 1} and sum(ONCE.values()) == 24
    assert BAG == {0: 81, 1: 108, 2: 54, 3: 12, 4: 1} and sum(BAG.values()) == 256
    assert mean(ONCE) == mean(BAG) == 1 and variance(ONCE) == 1 and variance(BAG) == F(3, 4)
    assert round(9 / 24, 3) == .375 and round(81 / 256, 3) == .316
    # the bottle top
    assert [bound(t) for t in THROWS] == [1, F(1, 4), F(1, 16), F(1, 400)]
    assert all(F(q, 100) * (1 - F(q, 100)) == F(1, 4) - (F(q, 100) - F(1, 2)) ** 2 for q in range(101))
    assert [F(q, 10) * (1 - F(q, 10)) * 100 for q in (1, 3, 5, 7, 9)] == [9, 21, 25, 21, 9]
    assert all((1 - q) ** 2 * q + q ** 2 * (1 - q) == q * (1 - q) for q in (F(1, 10), F(3, 10), F(1, 2), F(3, 5)))
    assert round(.8 ** 10, 3) == .107
    # puzzles
    two = list(product('HT', repeat=2))
    some = [w for w in two if 'H' in w]
    assert len(some) == 3 and sum(w == ('H', 'H') for w in some) == 1 and sum(w[0] == 'H' for w in two) == 2
    three = list(product(range(6), repeat=3))
    assert sum(len(set(w)) == 3 for w in three) == 120 and F(120, 216) == F(5, 9)
    larger = Counter(max(w) for w in product(range(1, 7), repeat=2))
    assert larger == {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11} and mean(larger) == F(161, 36) and round(161 / 36, 2) == 4.47
    wet, dry = F(1, 10) * F(9, 10) ** 2, F(9, 10) * F(2, 10) ** 2
    assert (wet, dry) == (F(81, 1000), F(36, 1000)) and wet / (wet + dry) == F(9, 13) and round(9 / 13, 2) == .69
    fall = F(1, 10) * F(9, 10) + F(9, 10) * F(2, 10)
    assert fall == F(27, 100) and wet + dry == F(117, 1000) and round(float(fall ** 2), 3) == .073
    toss = {'H': F(1, 2), 'TH': F(1, 4), 'TTH': F(1, 8), 'TTT': F(1, 8)}
    assert sum(len(w) * p for w, p in toss.items()) == F(7, 4)
    assert sum(w.count('H') * p for w, p in toss.items()) == sum(w.count('T') * p for w, p in toss.items()) == F(7, 8)
    ten = right(permutations(range(8)))  # the mean and the variance do not depend on the number of lids
    assert mean(ten) == 1 and variance(ten) == 1
    wrong = [1, 0]
    for n in range(2, 11):
        wrong.append((n - 1) * (wrong[-1] + wrong[-2]))
    many = F(sum(comb(10, k) * wrong[10 - k] for k in range(5, 11)), sum(comb(10, k) * wrong[10 - k] for k in range(11)))
    assert sum(comb(10, k) * wrong[10 - k] for k in range(11)) == 3628800 and round(float(many), 4) == .0037
    assert F(1, 4 ** 2) == F(1, 16)
    assert 3 * (1 + F(1, 2) + F(1, 3)) == F(11, 2) and F(6, 27) == F(2, 9)
    trios = list(combinations(range(6), 3))
    hats = list(product((0, 1), repeat=6))
    dull = {c: sum(1 << i for i, h in enumerate(hats) if len({h[p] for p in c}) == 1) for c in trios}
    assert all(bin(d).count('1') * 4 == len(hats) for d in dull.values())
    for clubs in combinations(trios, 4):  # four clubs among six people: always some hats without a dull club
        union = 0
        for c in clubs:
            union |= dull[c]
        assert union != (1 << 64) - 1
    # the way to Chapter 16
    assert GROUPS == {10: 120, 23: 245157, 40: 18643560, 60: 386206920}
    assert int(245157 / 3600) == 68 and round(18643560 / 86400) == 216 and round(386206920 / 86400 / 365.25) == 12
    assert 8 * 3600 == 28800 and round(28800 / 245157, 2) == .12
    print('ok')
