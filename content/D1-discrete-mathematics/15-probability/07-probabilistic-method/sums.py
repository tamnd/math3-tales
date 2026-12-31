"""The sums of D1 15.7: quarrels at two tables, and dull groups among 6 and 23 guests."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb

QUARRELS = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3)]
GOOD = (0, 1, 1, 1, 0, 0)  # table of each musician in the plan of the picture


def parted(plan):
    return sum(plan[a] != plan[b] for a, b in QUARRELS)


SPLIT = Counter(parted([m >> i & 1 for i in range(6)]) for m in range(64))


def mean_dull(guests, group):
    """The mean number of groups in which all pairs have one topic."""
    return F(comb(guests, group) * 2, 2 ** comb(group, 2))


def dull_counts():
    """For each of the 2^15 plans of six guests: the number of dull groups of four."""
    pairs = list(combinations(range(6), 2))
    groups = [sum(1 << pairs.index(p) for p in combinations(g, 2)) for g in combinations(range(6), 4)]
    return Counter(sum((m & g) in (0, g) for g in groups) for m in range(1 << 15))


DULL = dull_counts()
SIZES = (4, 5, 6, 7, 8)

def dull_groups(clubs, group):
    """Two guests of one club talk about fish, two of different clubs about the weather. How many groups are dull? Each group is looked at."""
    club = [c for c, n in enumerate(clubs) for _ in range(n)]
    return sum(len(set(g)) in (1, group) for g in combinations(club, group))


CLUBS = (6, 6, 6, 5)

if __name__ == '__main__':
    assert SPLIT == {0: 2, 1: 2, 2: 12, 3: 12, 4: 18, 5: 18} and sum(SPLIT.values()) == 64
    assert F(sum(k * n for k, n in SPLIT.items()), 64) == F(7, 2) and SPLIT[4] + SPLIT[5] == 36
    assert parted(GOOD) == 5
    assert comb(6, 4) == 15 and comb(4, 2) == 6 and F(2, 2 ** 6) == F(1, 32) and mean_dull(6, 4) == F(15, 32)
    assert sum(DULL.values()) == 32768 and F(sum(k * n for k, n in DULL.items()), 32768) == F(15, 32)
    assert DULL[0] == 22484 and round(22484 / 32768, 3) == .686 and DULL[0] / 32768 >= 1 - 15 / 32
    # the plan of the picture: two threes
    side = [0, 0, 0, 1, 1, 1]
    assert all(len({side[a] == side[b] for a, b in combinations(g, 2)}) == 2 for g in combinations(range(6), 4))
    assert comb(23, 2) == 253 and comb(7, 2) == 21 and comb(23, 7) == 245157 and 2 ** 20 == 1048576
    assert mean_dull(23, 7) == F(245157, 1048576) and round(float(mean_dull(23, 7)), 3) == .234 and 1 - mean_dull(23, 7) > F(76, 100)
    assert int(245157 / 3600) == 68 and 6 + 68 == 3 * 24 + 2
    assert [round(float(mean_dull(23, k)), 1) for k in (4, 5, 6)] == [276.7, 65.7, 6.2] and round(float(mean_dull(23, 8)), 4) == .0037
    assert comb(23, 8) == 490314 and 2 ** comb(8, 2) // 2 == 134217728
    # the clubs of the cook: all 245157 groups of seven, and five clubs for all 100947 groups of six
    assert sum(CLUBS) == 23 and dull_groups(CLUBS, 7) == 0
    assert sum((5, 5, 5, 4, 4)) == 23 and dull_groups((5, 5, 5, 4, 4), 6) == 0
    assert dull_groups((3, 3), 4) == 0 and dull_groups((12, 11), 7) > 0
    assert 3 * 7 + 2 == 23 and 19 * 19 == 361
    # questions: ten guests and groups of five
    assert comb(10, 5) == 252 and mean_dull(10, 5) == F(252 * 2, 1024) == F(63, 128) and round(63 / 128, 2) == .49
    # Erdos: 1024 guests and groups of twenty
    assert mean_dull(1024, 20) < F(1, 10 ** 15) and 2 ** 10 == 1024
    print('ok')
