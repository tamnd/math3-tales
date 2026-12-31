"""The numbers of D1 9.2: five islands, their neighbours, all graphs with few dots, and the contest for the bells."""
from collections import Counter
from itertools import combinations

ISLES = 'abcde'
LINES = ['ab', 'ac', 'bc', 'cd', 'de']                  # who is joined to whom
OLD = ['ab', 'ab', 'ab', 'ac', 'bc', 'cd', 'de', 'ee']  # all bridges, with the three of the brothers and the one that comes back
BEST = ['ab', 'ac', 'ad', 'ae', 'bc', 'bd']             # Oliver's plan with three bells
SQUARE = ['ab', 'bc', 'cd', 'ad', 'de']                 # another graph with the list 3, 2, 2, 2, 1
SIZES = [2, 3, 4, 5, 10, 100]


def neighbours(lines, v):
    return {a if b == v else b for a, b in lines if v in (a, b)}


def degrees(lines, dots):
    return {v: len(neighbours(lines, v)) for v in dots}


def bells(numbers):
    """How many numbers in the list are there once only."""
    return sum(k == 1 for k in Counter(numbers).values())


def graphs(dots):
    pairs = [a + b for a, b in combinations(dots, 2)]
    for r in range(len(pairs) + 1):
        yield from combinations(pairs, r)


if __name__ == '__main__':
    assert set(OLD) - {'ee'} == set(LINES) and len(OLD) == 8 and len(LINES) == 5
    assert degrees(LINES, ISLES) == dict(a=2, b=2, c=3, d=2, e=1) and neighbours(LINES, 'c') == set('abd')
    assert 'ad' not in LINES                                                                # a and c, c and d, but not a and d
    assert [n * (n - 1) // 2 for n in SIZES] == [1, 3, 6, 10, 45, 4950]
    assert all(len(list(combinations(range(n), 2))) == n * (n - 1) // 2 for n in SIZES)
    # the contest: with 2 to 6 dots two of them always share a number
    for n in range(2, 7):
        most = max(bells(degrees(g, range(n)).values()) if n < 6 else 0 for g in graphs('abcdef'[:n]) for g in [[(ord(x) - 97, ord(y) - 97) for x, y in g]])
        assert most < n
        if n == 5:
            assert most == 3
    assert not any(len(set(degrees(g, 'abcdef').values())) == 6 for g in graphs('abcdef'))
    assert sorted(degrees(BEST, ISLES).values()) == [1, 2, 2, 3, 4] and bells(degrees(BEST, ISLES).values()) == 3
    assert bells(degrees(LINES, ISLES).values()) == 2
    # the same list, but one has a ring of three and the other has none
    assert sorted(degrees(SQUARE, ISLES).values()) == sorted(degrees(LINES, ISLES).values()) == [1, 2, 2, 2, 3]
    ring3 = [any({x + y, y + z, x + z} <= set(g) for x, y, z in combinations(ISLES, 3)) for g in (LINES, SQUARE)]
    assert ring3 == [True, False]
    print('ok')
