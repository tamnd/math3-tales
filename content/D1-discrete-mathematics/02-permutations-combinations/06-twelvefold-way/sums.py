"""The numbers of D1 2.6: things in boxes, twelve cases, each tried out for small numbers."""
from itertools import permutations, product
from math import comb, factorial, perm

RULES = ('any', 'most', 'least')
KINDS = ((True, True), (False, True), (True, False), (False, False))  # (are the things different, do the boxes have names)


def allowed(sizes, rule):
    return rule == 'any' or (rule == 'most' and max(sizes) <= 1) or (rule == 'least' and min(sizes) >= 1)


def packings(k, n, different, names, rule='any'):
    """All ways to put k things into n boxes, as a sorted list. The things are numbers from 1, and like things are written as 0."""
    out = set()
    for f in product(range(n), repeat=k):
        boxes = [tuple(i + 1 for i in range(k) if f[i] == b) for b in range(n)]
        if not allowed([len(b) for b in boxes], rule):
            continue
        if not different:
            boxes = [(0,) * len(b) for b in boxes]
        if not names:
            boxes = sorted(boxes, key=lambda b: (-len(b), b))
        out.add(tuple(boxes))
    return sorted(out, key=lambda p: ([-len(b) for b in p], p))


def table(k, n):
    return [[len(packings(k, n, d, b, rule)) for rule in RULES] for d, b in KINDS]


HATS = table(3, 2)
SPARE = table(2, 3)
QUESTIONS = [(3, 6, 0, 'any', 216), (3, 6, 0, 'most', 120), (4, 10, 1, 'most', 210), (7, 3, 1, 'any', 36), (7, 3, 1, 'least', 15)]
WRONG = 3**6


def pairs():
    """The six packings of three different hats in two boxes with names and no empty box, in piles that differ only in the names."""
    piles = {}
    for p in packings(3, 2, True, True, 'least'):
        piles.setdefault(tuple(sorted(p, key=lambda b: (-len(b), b))), []).append(p)
    return piles


def spare():
    """The nine packings of two different hats in three boxes with names, in piles that differ only in the names."""
    piles = {}
    for p in packings(2, 3, True, True):
        piles.setdefault(tuple(sorted(p, key=lambda b: (-len(b), b))), []).append(p)
    return piles


if __name__ == '__main__':
    assert HATS == [[8, 0, 6], [4, 0, 2], [4, 0, 3], [2, 0, 1]]
    assert [row[1] for row in SPARE] == [6, 3, 1, 1]
    assert SPARE[0][0] == 9 and SPARE[2][0] == 2
    assert sorted(len(p) for p in spare().values()) == [3, 6]
    assert [len(p) for p in pairs().values()] == [2, 2, 2]
    for k in range(1, 6):
        for n in range(1, 5):
            t = table(k, n)
            assert t[0][:2] == [n**k, perm(n, k)]
            assert t[1] == [comb(n + k - 1, k), comb(n, k), comb(k - 1, n - 1)]
            assert t[2][1] == t[3][1] == (1 if k <= n else 0)
            assert t[0][2] == factorial(n) * t[2][2]
            for row, (d, b) in zip(t[2:], KINDS[2:], strict=True):
                assert row[0] == sum(len(packings(k, j, d, b, 'least')) for j in range(1, n + 1))
    for k, n, kind, rule, number in QUESTIONS:
        if n**k <= 10000:
            assert len(packings(k, n, *KINDS[kind], rule)) == number
    assert 6**3 == 216 and 6 * 5 * 4 == 120 and comb(10, 4) == 210 and comb(9, 7) == 36 and comb(6, 2) == 15
    assert WRONG == 729
    assert len(set(permutations('123'))) == 6
    # like hats in boxes without names: the piles are not equal even if no box is empty
    assert (len(packings(4, 2, False, True, 'least')), len(packings(4, 2, False, False, 'least'))) == (3, 2)
    # the questions
    assert len(packings(8, 3, False, True)) == comb(10, 2) == 45
    assert len(packings(4, 3, True, True, 'least')) == 36
    assert len(packings(3, 3, True, False)) == 5
    assert len(packings(6, 3, False, True)) == comb(8, 2) == 28
    print('ok')
