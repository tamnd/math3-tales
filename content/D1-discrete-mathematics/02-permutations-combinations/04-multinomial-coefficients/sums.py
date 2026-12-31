"""The numbers of D1 2.4: hoists of flags with like letters, watches of sailors, and the coefficients of a power of a sum."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial

SHIP = 'BANANA'
SMALL = 'ANNA'


def multi(*sizes):
    """The multinomial coefficient of the given sizes."""
    n = factorial(sum(sizes))
    for k in sizes:
        n //= factorial(k)
    return n


def marked(word):
    """The letters with a small number on each, so that like letters can be told apart: A1, A2, A3, ..."""
    seen = Counter()
    out = []
    for c in word:
        seen[c] += 1
        out.append((c, seen[c]))
    return out


def readings(word):
    """Each word that can be read, with all orders of the marked letters that show it."""
    piles = {}
    for p in permutations(marked(word)):
        piles.setdefault(''.join(c for c, _ in p), []).append(p)
    return piles


ANNAS = readings(SMALL)
BANANAS = readings(SHIP)[SHIP]  # the 12 hoists that read BANANA
POWER = Counter(''.join(sorted(p)) for p in product('abc', repeat=4))  # the products in (a + b + c)^4

if __name__ == '__main__':
    all_words = readings(SHIP)
    assert factorial(6) == 720 and {len(p) for p in all_words.values()} == {12} and len(all_words) == 720 // 12 == 60 == multi(3, 2, 1)
    assert len(BANANAS) == factorial(3) * factorial(2) == 12 and 60 - 1 == 59
    assert sorted(ANNAS) == ['AANN', 'ANAN', 'ANNA', 'NAAN', 'NANA', 'NNAA'] and {len(p) for p in ANNAS.values()} == {4} and 24 // 4 == 6 == multi(2, 2)
    assert comb(6, 3) * comb(3, 2) * comb(1, 1) == 20 * 3 * 1 == 60
    assert comb(6, 1) * comb(5, 2) * comb(3, 3) == 6 * 10 * 1 == 60  # another order of the letters
    assert multi(4, 4) == 70 == comb(8, 4) and multi(7, 2) == 36 == comb(9, 2)
    watches = {(a, b) for a in combinations(range(6), 3) for b in combinations([x for x in range(6) if x not in a], 2)}
    assert len(watches) == 60
    named = [(a, b) for a in combinations(range(6), 2) for b in combinations([x for x in range(6) if x not in a], 2)]
    unnamed = Counter(frozenset([frozenset(a), frozenset(b), frozenset(set(range(6)) - set(a) - set(b))]) for a, b in named)
    assert len(named) == 90 == multi(2, 2, 2) and set(unnamed.values()) == {6} and len(unnamed) == 15 == 90 // 6 == 5 * 3
    assert POWER['aabc'] == 12 == multi(2, 1, 1) and sum(POWER.values()) == 3 ** 4 == 81 and len(POWER) == 15
    assert all(n == multi(*(m.count(c) for c in 'abc')) for m, n in POWER.items())
    assert multi(1, 1, 1, 1) == 24 and multi(3, 3, 3) == 1680 and factorial(9) == 362880
    assert len(readings('LEVEL')) == 30 == multi(2, 2, 1) == 120 // 4
    kinds = Counter(tuple(sorted((m.count(c) for c in 'abc'), reverse=True)) for m in POWER)  # contents of the signals with four places
    assert kinds == {(4, 0, 0): 3, (3, 1, 0): 6, (2, 2, 0): 3, (2, 1, 1): 3}
    assert [multi(*k) for k in ((4, 0, 0), (3, 1, 0), (2, 2, 0), (2, 1, 1))] == [1, 4, 6, 12] and 3 * 1 + 6 * 4 + 3 * 6 + 3 * 12 == 3 + 24 + 18 + 36 == 81
    fours = {frozenset([frozenset(a), frozenset(set(range(8)) - set(a))]) for a in combinations(range(8), 4)}
    assert comb(8, 4) == 70 and len(fours) == 35 and comb(8, 5) == 56 == multi(5, 3)
    print('ok')
