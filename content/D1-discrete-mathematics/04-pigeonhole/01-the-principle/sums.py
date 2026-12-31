"""The numbers of D1 4.1: ten pigeons, nine holes, five attempts, and six rings from ten."""
from itertools import combinations, product

NAMES = 'Ada Bix Coro Dot Elma Fitz Gus Hob Ivy Juno'.split()
# five attempts: the number of pigeons in the holes 1 to 9
ATTEMPTS = [
    [1, 1, 1, 1, 1, 1, 1, 1, 2],
    [1, 1, 1, 2, 1, 1, 1, 1, 1],
    [2, 1, 1, 1, 1, 1, 1, 1, 1],
    [2, 2, 2, 2, 2, 0, 0, 0, 0],
    [1, 0, 1, 1, 1, 1, 3, 1, 1],
]
WAYS = 9 ** 10
YEARS = WAYS / (60 * 24 * 365.25)
PAIRS = [(k, k + 1) for k in range(1, 10, 2)]
ODD = [1, 3, 5, 7, 9]
SIX = [1, 3, 4, 6, 8, 10]


def neighbours(chosen):
    return [(a, b) for a, b in combinations(sorted(chosen), 2) if b == a + 1]


if __name__ == '__main__':
    assert len(NAMES) == 10 and [n[0] for n in NAMES] == list('ABCDEFGHIJ')
    assert all(sum(a) == 10 and len(a) == 9 and max(a) >= 2 for a in ATTEMPTS)
    assert [[k + 1 for k, v in enumerate(a) if v > 1] for a in ATTEMPTS] == [[9], [4], [1], [1, 2, 3, 4, 5], [7]]
    assert ATTEMPTS[4][6] == 3 and ATTEMPTS[4][1] == 0
    assert WAYS == 3486784401 and 6600 < YEARS < 6700
    # the principle on small walls, all ways: four pigeons and three holes; with three pigeons it can be avoided
    assert all(max(w.count(h) for h in range(3)) >= 2 for w in product(range(3), repeat=4))
    assert any(max(w.count(h) for h in range(3)) == 1 for w in product(range(3), repeat=3))
    # six numbers from 1 to 10 always contain two neighbours in one of the five pairs, and five numbers need not
    assert len(PAIRS) == 5 and sorted(x for p in PAIRS for x in p) == list(range(1, 11))
    assert all(any(set(p) <= set(c) for p in PAIRS) for c in combinations(range(1, 11), 6))
    assert neighbours(ODD) == [] and neighbours(SIX) == [(3, 4)] and (3, 4) in PAIRS
    assert all(any(a + b == 11 for a, b in combinations(c, 2)) for c in combinations(range(1, 11), 6))
    # the questions
    assert len({x for x in range(1, 11) if x % 2}) == 5 and 367 > 366
    print('ok')
