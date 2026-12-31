"""The numbers of D1 2.3: ways to share sweets that look alike, rows of sweets and matchsticks, and throws of three dice."""
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial

SWEETS, CHILDREN = 7, 3


def shares(k, n):
    """All lists of n whole numbers from 0 on with the sum k: what each child gets."""
    if n == 1:
        return [(k,)]
    return [(first, *rest) for first in range(k, -1, -1) for rest in shares(k - first, n - 1)]


def row(share):
    """The row of sweets (o) and matchsticks (|) that belongs to a share."""
    return '|'.join('o' * s for s in share)


def answers(share):
    """In how many of the lists 'which sweet goes to whom' this share appears."""
    n = factorial(sum(share))
    for s in share:
        n //= factorial(s)
    return n


ALL = shares(SWEETS, CHILDREN)
SMALL = shares(2, 3)
EXAMPLES = [(7, 0, 0), (6, 1, 0), (5, 1, 1), (3, 2, 2)]
DICE = {kinds: len({p for p in product(range(1, 7), repeat=3) if tuple(sorted(p)) == kinds}) for kinds in combinations_with_replacement(range(1, 7), 3)}

if __name__ == '__main__':
    assert 3 ** 7 == 2187 and factorial(7) == 5040 and .43 < 2187 / 5040 < .44
    count = {}
    for who in product(range(3), repeat=7):  # each sweet says who gets it
        share = tuple(who.count(c) for c in range(3))
        count[share] = count.get(share, 0) + 1
    assert set(count) == set(ALL) and len(ALL) == 36 == comb(9, 2) == comb(9, 7) and sum(count.values()) == 2187
    assert all(answers(s) == n for s, n in count.items())
    assert [answers(s) for s in EXAMPLES] == [1, 7, 42, 210]
    assert len({row(s) for s in ALL}) == 36 and all(len(row(s)) == 9 and row(s).count('|') == 2 for s in ALL)
    assert {row(s) for s in ALL} == {''.join('|' if i in two else 'o' for i in range(9)) for two in combinations(range(9), 2)}
    assert row((3, 2, 2)) == 'ooo|oo|oo' and row((4, 0, 3)) == 'oooo||ooo' and row((0, 7, 0)) == '|ooooooo|'
    assert len(SMALL) == 6 == comb(4, 2) and 3 ** 2 == 9
    assert all(len(shares(k, n)) == comb(n + k - 1, k) == comb(n + k - 1, n - 1) for k in range(8) for n in range(1, 6))
    assert sum(min(s) >= 1 for s in ALL) == 15 == comb(6, 2)  # one for each child first
    assert sum(s[0] >= 3 for s in ALL) == 15 == comb(6, 2)  # three for the big child first
    assert sum(s[2] <= 2 for s in ALL) == 21 == 36 - 15 == 8 + 7 + 6
    assert all(sum(min(s) >= 1 for s in shares(k, n)) == comb(k - 1, n - 1) for k in range(1, 9) for n in range(1, k + 1))
    assert len(DICE) == 56 == comb(8, 3) and sum(DICE.values()) == 216 and 216 / 6 == 36
    assert sorted(set(DICE.values())) == [1, 3, 6] and [list(DICE.values()).count(v) for v in (1, 3, 6)] == [6, 30, 20]
    assert len(shares(3, 12)) == 364 == comb(14, 3)
    assert sum(min(s) >= 2 for s in shares(11, 3)) == 21 == comb(7, 2)
    assert len(shares(6, 4)) == 84 == comb(9, 3) == 9 * 8 * 7 // 6
    print('ok')
