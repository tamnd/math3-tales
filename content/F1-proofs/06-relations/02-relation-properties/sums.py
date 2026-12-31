"""The numbers of F1 6.2: the six rules at the door of the town hall, each tested on every pair and every triple."""
from itertools import product

HOUSES = range(1, 13)
BOOK = {(1, 1), (1, 2), (2, 1), (3, 2), (4, 1), (4, 2), (4, 3), (4, 5), (5, 2), (5, 3)}  # the page of 6.1, houses 1 to 5
HATS = list(range(52, 61))  # the nine heads on the bench, in centimetres
TABLES = [{1, 2, 7}, {3, 5}, {6, 8, 9, 10}, {11, 12}]  # who sat where at the inn. House 4, the watchman, sat nowhere


def pairs(items, rule):
    return {(a, b) for a in items for b in items if rule(a, b)}


def reflexive(items, R):
    return all((a, a) in R for a in items)


def symmetric(R):
    return all((b, a) in R for a, b in R)


def transitive(R):
    return all((a, d) in R for a, b in R for c, d in R if b == c)


def antisymmetric(R):
    return all(a == b for a, b in R if (b, a) in R)


def answers(items, R):
    items = list(items)
    return reflexive(items, R), symmetric(R), transitive(R), antisymmetric(R)


SMALLER = pairs(HOUSES, lambda a, b: a < b)
DIVIDES = pairs(HOUSES, lambda a, b: b % a == 0)
SAME_TABLE = pairs(HOUSES, lambda a, b: any(a in t and b in t for t in TABLES))
SAME_HAT = pairs(HATS, lambda a, b: abs(a - b) <= 1)

if __name__ == '__main__':
    assert answers(range(1, 6), BOOK) == (False, False, False, False)
    assert (3, 2) in BOOK and (2, 1) in BOOK and (3, 1) not in BOOK and (3, 3) not in BOOK
    assert answers(HOUSES, SMALLER) == (False, False, True, True)
    assert answers(HATS, SAME_HAT) == (True, True, False, False) and HATS[-1] - HATS[0] == 8 and len(HATS) == 9
    assert answers(HOUSES, SAME_TABLE) == (False, True, True, False) and sum(map(len, TABLES)) == 11
    assert [a for a in HOUSES if (a, a) not in SAME_TABLE] == [4]
    assert answers(HOUSES, DIVIDES) == (True, False, True, True)
    assert 12 == 3 * 4 and 60 == 12 * 5 == 3 * 20
    month = pairs(HOUSES, lambda a, b: a % 5 == b % 5)  # any "the same ..." has three yes answers
    assert answers(HOUSES, month)[:3] == (True, True, True)
    equal = pairs(HOUSES, lambda a, b: a == b)
    assert answers(HOUSES, equal) == (True, True, True, True)
    whole = pairs(range(-6, 7), lambda a, b: (b % a == 0) if a else b == 0)
    assert answers(range(-6, 7), whole) == (True, False, True, False) and (2, -2) in whole and (-2, 2) in whole
    empty = set()
    assert answers([1], empty) == (False, True, True, True)
    assert answers([1, 2, 3], {(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)}) == (True, True, True, False)
    even = pairs(range(-9, 10), lambda a, b: (a + b) % 2 == 0)
    assert answers(range(-9, 10), even)[:3] == (True, True, True)
    assert all((a == b) for a, b in product(HOUSES, HOUSES) if b % a == 0 and a % b == 0)
    print('ok')
