"""The numbers of F1 6.1: the page of the Book for the first five houses, and the relation "divides" on 1 to 6."""
from itertools import combinations, product

BAKER, DOCTOR, TAILOR, WATCHMAN, SMITH = HOUSES = (1, 2, 3, 4, 5)
BOOK = {(1, 1), (1, 2), (2, 1), (3, 2), (4, 1), (4, 2), (4, 3), (4, 5), (5, 2), (5, 3)}  # the first knows the second
CAN = {(1, 'trumpet'), (1, 'drum'), (2, 'drum'), (4, 'triangle'), (5, 'triangle')}
SUNDAY = {(1, 'trumpet'), (2, 'drum'), (3, 'triangle'), (4, 'triangle'), (5, 'drum')}
TOOLS = ('trumpet', 'drum', 'triangle')
DIVIDES = {(a, b) for a in range(1, 7) for b in range(1, 7) if b % a == 0}


def inverse(pairs):
    return {(b, a) for a, b in pairs}


def is_function(pairs, start, end):
    return all(sum((a, b) in pairs for b in end) == 1 for a in start)


if __name__ == '__main__':
    everything = set(product(HOUSES, HOUSES))
    assert len(BOOK) == 10 and everything >= BOOK and len(everything) == 25
    assert (TAILOR, DOCTOR) in BOOK and (DOCTOR, TAILOR) not in BOOK
    assert [b for a, b in BOOK if a == DOCTOR] == [BAKER]  # the doctor opens only to the baker
    assert [a for a, b in BOOK if a == b] == [BAKER]
    assert sorted(b for a, b in BOOK if a == WATCHMAN) == [1, 2, 3, 5] and not [a for a, b in BOOK if b == WATCHMAN]
    may_knock = inverse(BOOK)
    assert sorted(b for a, b in may_knock if a == DOCTOR) == [1, 3, 4, 5]
    assert sorted(b for a, b in may_knock if a == BAKER) == [1, 2, 4]
    assert inverse(may_knock) == BOOK and len(may_knock) == 10
    pairs = list(product((0, 1), (0, 1)))
    assert sum(1 for k in range(5) for _ in combinations(pairs, k)) == 2 ** 4 == 16
    assert 2 ** 25 == 33554432 and 2 ** 9 == 512
    assert not is_function(CAN, HOUSES, TOOLS) and is_function(SUNDAY, HOUSES, TOOLS) and not is_function(inverse(SUNDAY), TOOLS, HOUSES)
    assert len(DIVIDES) == 14 and [sum(a == n for a, _ in DIVIDES) for n in range(1, 7)] == [6, 3, 2, 1, 1, 1]
    groups = {a: {a} | {b for x, b in BOOK if x == a} for a in HOUSES}
    assert all(DOCTOR in g for g in groups.values()) and groups[WATCHMAN] == set(HOUSES)
    assert {(a, b) for a in (1, 2, 3) for b in (1, 2, 3) if a < b} == {(1, 2), (1, 3), (2, 3)}
    print('ok')
