"""The numbers of 5.2: sixteen lists for four faults, one letter at a time, and the numbers with a 1, a 2 and a 3."""
from itertools import chain, combinations, product
from math import comb

FAULTS = 'ABCD'  # wet, torn, paw prints, no stamp
LETTERS = 175
SIZE = {'': 175, 'A': 102, 'B': 88, 'C': 50, 'D': 36, 'AB': 60, 'AC': 32, 'AD': 25, 'BC': 28, 'BD': 23, 'CD': 16,
        'ABC': 20, 'ABD': 18, 'ACD': 12, 'BCD': 10, 'ABCD': 8}


def groups(faults):
    """All groups of the faults, from the empty group to all of them."""
    return [''.join(g) for g in chain.from_iterable(combinations(faults, j) for j in range(len(faults) + 1))]


def exactly(j):
    """The number of letters that have the faults of j and no other fault."""
    return sum((-1) ** (len(k) - len(j)) * SIZE[k] for k in groups(FAULTS) if set(j) <= set(k))


S = [sum(SIZE[g] for g in groups(FAULTS) if len(g) == j) for j in range(5)]
RUNNING = [sum((-1) ** i * S[i] for i in range(j + 1)) for j in range(5)]
BY_NUMBER = [sum(exactly(g) for g in groups(FAULTS) if len(g) == j) for j in range(5)]


def with_all(digits, places):
    """How many numbers with so many places have every one of the first `digits` digits 1, 2, 3."""
    return sum((-1) ** j * comb(digits, j) * (10 - j) ** places for j in range(digits + 1))


if __name__ == '__main__':
    assert len(SIZE) == 16 == 2 ** 4 and set(SIZE) == set(groups(FAULTS))
    assert S == [175, 276, 184, 60, 8] and RUNNING == [175, -101, 83, 23, 31]
    assert all(exactly(g) >= 0 for g in groups(FAULTS)) and BY_NUMBER == [31, 56, 52, 28, 8] and sum(BY_NUMBER) == 175
    # a post of 175 letters with these lists, letter by letter
    post = [g for g in groups(FAULTS) for _ in range(exactly(g))]
    assert len(post) == LETTERS and all(sum(set(g) <= set(x) for x in post) == SIZE[g] for g in SIZE)
    assert sum(not x for x in post) == 31 and sum(len(x) == 1 for x in post) == 56 and sum(len(x) >= 1 for x in post) == 144
    assert 276 - 184 == 92 and 276 - 184 + 60 - 8 == 144
    # one letter: plus and minus lists
    assert [g for g in groups(FAULTS) if set(g) <= set('ACD')] == ['', 'A', 'C', 'D', 'AC', 'AD', 'CD', 'ACD']
    for m in range(1, 12):
        assert sum((-1) ** j * comb(m, j) for j in range(m + 1)) == 0
    # the pairs: put in or take out one chosen fault
    for x in groups(FAULTS)[1:]:
        lists, f = {g for g in groups(FAULTS) if set(g) <= set(x)}, x[0]
        assert {''.join(sorted(set(g) ^ {f})) for g in lists} == lists
    # the parcels, by trying all numbers
    for places, n in ((3, 6), (4, 204), (5, 4350)):
        assert with_all(3, places) == n == sum({0, 1, 2} <= set(p) for p in product(range(10), repeat=places))
    assert 1000 - 3 * 729 + 3 * 512 - 343 == 6 and 3 * 729 == 2187 and 3 * 512 == 1536
    assert 100000 - 3 * 59049 + 3 * 32768 - 16807 == 4350 and 3 * 59049 == 177147 and 3 * 32768 == 98304
    # the questions: 1 to 210 without 2, 3, 5, 7; five faults; a letter with two faults
    assert 2 ** 5 == 32 and 2 ** 10 == 1024 and [comb(5, j) for j in range(6)] == [1, 5, 10, 10, 5, 1]
    # exactly one fault: S1 - 2 S2 + 3 S3 - 4 S4
    assert 276 - 2 * 184 + 3 * 60 - 4 * 8 == 56
    print('ok')
