"""The five locks, the five keys, the two papers and the two games of F1 tale 2.4."""
from fractions import Fraction as F
from itertools import product

DOORS = [8, 9, 10, 11, 12]
LOCKS = {8: {1: 2}, 9: {2: 3}, 10: {3: 1}, 11: {1: 4}, 12: {2: 3, 3: 1}}       # which tooth, and which height it must have
NEW = {**LOCKS, 11: {1: 2}}                                                    # after Kennax has changed the lock of door 11
KEYS = {'A': (2, 3, 4), 'B': (4, 3, 1), 'C': (2, 1, 1), 'D': (4, 2, 2), 'E': (2, 3, 1)}
CUTS = list(product((1, 2, 3, 4), repeat=3))


def opens(cut, door, locks):
    return all(cut[tooth - 1] == height for tooth, height in locks[door].items())


def table(locks):
    """For each key the doors that it opens."""
    return {k: [d for d in DOORS if opens(cut, d, locks)] for k, cut in KEYS.items()}


def each_door_a_key(locks):
    return all(any(opens(cut, d, locks) for cut in KEYS.values()) for d in DOORS)


def one_key_each_door(locks):
    return any(all(opens(cut, d, locks) for d in DOORS) for cut in KEYS.values())


if __name__ == '__main__':
    assert table(LOCKS) == {'A': [8, 9], 'B': [9, 10, 11, 12], 'C': [8, 10], 'D': [11], 'E': [8, 9, 10, 12]}
    assert each_door_a_key(LOCKS) and not one_key_each_door(LOCKS)
    assert len(CUTS) == 64 and not any(opens(c, 8, LOCKS) and opens(c, 11, LOCKS) for c in CUTS)
    assert table(NEW) == {'A': [8, 9, 11], 'B': [9, 10, 12], 'C': [8, 10, 11], 'D': [], 'E': DOORS}
    assert each_door_a_key(NEW) and one_key_each_door(NEW)
    assert [c for c in CUTS if all(opens(c, d, NEW) for d in DOORS)] == [(2, 3, 1)]
    # the opposite of the second paper: each key has a door that it does not open
    assert all(any(not opens(cut, d, LOCKS) for d in DOORS) for cut in KEYS.values())
    # the strong paper gives the weak one, on every table of three keys and three doors
    for bits in product((False, True), repeat=9):
        g = [bits[i:i + 3] for i in (0, 3, 6)]
        full_row, marks = any(all(r) for r in g), all(any(r[c] for r in g) for c in range(3))
        assert marks or not full_row
    # the games with numbers
    assert all(x < x + 1 for x in range(-50, 50)) and not any(y < y for y in range(-50, 50))
    # the crumbs
    assert F(1, 11) < F(1, 10) and F(1, 101) < F(1, 100) and F(1, 1001) < F(1, 1000) and all(F(1, n) < F(1, 100) for n in range(101, 500))
    # the questions, tested on the numbers up to 40
    n = range(41)
    assert all(0 <= y for y in n) and not any(x < 0 for x in n)
    print('ok')
