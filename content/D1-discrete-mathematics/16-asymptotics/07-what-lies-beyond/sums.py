"""The numbers of D1 16.7: a round trip to twenty islands, and the least number of looks for sorting."""
from itertools import permutations
from math import ceil, comb, factorial, log2

# The harbour is 1. Outer ring 1 to 5, middle ring 6 to 15, inner ring 16 to 20.
WAYS = [(k + 1, (k + 1) % 5 + 1) for k in range(5)] + [(6 + k, 6 + (k + 1) % 10) for k in range(10)]
WAYS += [(16 + k, 16 + (k + 1) % 5) for k in range(5)] + [(1 + k, 6 + 2 * k) for k in range(5)] + [(16 + k, 7 + 2 * k) for k in range(5)]
NEXT = {v: sorted({a + b - v for a, b in WAYS if v in (a, b)}) for v in range(1, 21)}

OLIVER = [1, 2, 8, 7, 16, 20, 15, 14, 5, 4, 12, 13, 19, 18, 17, 9, 10, 3]
FIRST = [1, 2, 3, 4, 5, 14, 13, 12, 11, 10, 9, 8, 7, 6, 15, 20, 19, 18, 17, 16]
SECOND = [1, 2, 8, 9, 10, 3, 4, 12, 11, 18, 17, 16, 7, 6, 15, 20, 19, 13, 14, 5]


WRONG = [1, 6, 7, 16, 20, 19, 13, 12, 11, 18, 17, 9, 8, 2, 3, 4, 5, 14, 15, 6]  # question 1


def check(trip):
    """The faults of a list: islands that are missing, and steps for which there is no way."""
    steps = list(zip(trip, trip[1:] + trip[:1], strict=True))
    return set(NEXT) - set(trip), [s for s in steps if s[1] not in NEXT[s[0]]]


def walks(walk=(1,)):
    """All walks from the harbour that visit no island twice and cannot go on."""
    on = [v for v in NEXT[walk[-1]] if v not in walk]
    if not on:
        yield walk
    for v in on:
        yield from walks((*walk, v))


def merge_worst(n):
    return 0 if n == 1 else merge_worst(n // 2) + merge_worst(n - n // 2) + n - 1


def looks(row):
    """Insertion sort with three slips a, b, c: the answers to 'is the left one smaller?'."""
    a, b, c = row
    if a < b:
        return ('ab',) + (('bc',) if b < c else ('bc', 'ac'))
    return ('ab',) + (('ac',) if a < c else ('ac', 'bc'))


if __name__ == '__main__':
    assert len(WAYS) == 30 and all(len(x) == 3 for x in NEXT.values())
    ends = list(walks())
    full = [w for w in ends if len(w) == 20]
    home = [w for w in full if 1 in NEXT[w[-1]]]
    print('walks that cannot go on', len(ends), 'all twenty', len(full), 'and home', len(home))
    print('stuck lengths', {n: sum(len(w) == n for w in ends) for n in range(1, 21)})
    for name, w in (('Oliver', OLIVER), ('first', FIRST), ('second', SECOND)):
        print(name, len(w), check(w), [v for v in NEXT[w[-1]] if v in w])
    assert (len(full), len(home)) == (162, 60) and check(WRONG) == ({10}, []) and check(SECOND) == (set(), [])
    assert check(OLIVER) == ({6, 11}, [(3, 1)]) and check(FIRST) == (set(), [(16, 1)])
    print('19! =', factorial(19), factorial(19) / 1e9 / 86400 / 365.25, 'years')
    for n in (20, 21, 50, 100):
        print(n, 3 * 2**(n - 2), 3 * 2**(n - 2) / 1e9, 's', 3 * 2**(n - 2) / 1e9 / 86400 / 365.25, 'years')
    print('days at one a second', 3 * 2**18 / 86400)
    for n in (3, 4, 5, 6, 8, 1000):
        print(n, factorial(n) if n < 9 else '', ceil(log2(factorial(n))), merge_worst(n))
    assert 2**8529 < factorial(1000) < 2**8530
    assert max(len(looks(p)) for p in permutations((1, 2, 3))) == 3
    print('100 of 400:', len(str(comb(400, 100))), 'digits')
