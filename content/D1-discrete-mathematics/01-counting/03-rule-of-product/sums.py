"""The numbers of D1 1.3: coats, hats and boots, and a lock with three wheels."""
from itertools import permutations, product

COATS, HATS, BOOTS = 3, 4, 2
WHEELS = 3
SECONDS = 5


def numbers(test):
    """The numbers from 100 to 999 that pass the test. The test gets the three digits as a text."""
    return [k for k in range(100, 1000) if test(str(k))]


if __name__ == '__main__':
    coats, hats, boots = ['red', 'green', 'grey'], ['top', 'straw', 'cap', 'rain'], ['short', 'long']
    ways = list(product(coats, hats))
    assert len(ways) == COATS * HATS == 4 + 4 + 4 == 12 and COATS + HATS == 7
    assert len(list(product(coats, hats, boots))) == 12 * BOOTS == 24
    good = [w for w in ways if w != ('red', 'top')]
    assert [sum(c == x for c, _ in good) for x in coats] == [3, 4, 4] and len(good) == 11
    assert len(list(permutations(coats, 2))) == 3 * 2 == 6
    # the lock
    settings = list(product(range(10), repeat=WHEELS))
    different = [w for w in settings if len(set(w)) == 3]
    assert len(settings) == 1000 and len(different) == 10 * 9 * 8 == 720
    assert sum(w[0] == 0 for w in different) == 9 * 8 == 72
    assert sum(w[0] > 0 for w in different) == 9 * 9 * 8 == 648 == 720 - 72
    assert min(numbers(lambda d: len(set(d)) == 3)) == 102
    # from the right: with the last two digits 2 7 the first wheel has 7 choices, with 0 7 it has 8
    first = {end: [w[0] for w in different if w[1:] == end and w[0]] for end in ((2, 7), (0, 7))}
    assert first == {(2, 7): [1, 3, 4, 5, 6, 8, 9], (0, 7): [1, 2, 3, 4, 5, 6, 8, 9]}
    # all endings: 18 with a 0, and 72 without
    ends = [len([w for w in different if w[1:] == e and w[0]]) for e in permutations(range(10), 2)]
    assert (ends.count(8), ends.count(7), len(ends)) == (18, 72, 90) and 18 * 8 + 72 * 7 == 144 + 504 == 648
    assert len(numbers(lambda d: len(set(d)) < 3)) == 900 - 648 == 252
    assert 648 * SECONDS == 3240 == 54 * 60
    # questions
    even = numbers(lambda d: len(set(d)) == 3 and int(d) % 2 == 0)
    assert sum(k % 10 == 0 for k in even) == 9 * 8 == 72 and sum(k % 10 > 0 for k in even) == 4 * 8 * 8 == 256 and len(even) == 328
    assert len({frozenset(p) for p in permutations(coats, 2)}) == 3 and len({frozenset(p) for p in permutations(hats, 2)}) == 4 * 3 // 2 == 6
    assert len(list(product(range(9), 'ab', range(3)))) == 9 * 2 * 3 == 54
