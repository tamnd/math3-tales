"""The cuts, the shop, the two names and the equations of F1 tale 2.5."""
from itertools import product

CUTS = list(product((1, 2, 3, 4), repeat=3))
SEVEN = (3, 1, 4)
WANTS = {'7': {1: 3, 2: 1, 3: 4}, '12': {2: 3, 3: 1}, '9': {2: 3}, 'shed': {}}   # which tooth, and which height it must have


def turns(cut, lock):
    return all(cut[tooth - 1] == height for tooth, height in WANTS[lock].items())


def opening(lock):
    return [c for c in CUTS if turns(c, lock)]


NAIL = [(2, 3, 4), (4, 3, 1), (2, 1, 1), (4, 2, 2), (2, 3, 1)]                   # the five keys of Thursday hang in the shop too
SHOP = NAIL + [c for i, c in enumerate(CUTS) if i % 4 == (i // 8 * 3 + 1) % 4 and c != SEVEN and c not in NAIL][:15]


def solutions(p, domain):
    return [x for x in domain if p(x)]


if __name__ == '__main__':
    assert [len(opening(k)) for k in ('7', '12', '9', 'shed')] == [1, 4, 16, 64]
    assert opening('7') == [SEVEN] and opening('12') == [(1, 3, 1), (2, 3, 1), (3, 3, 1), (4, 3, 1)]
    assert len(SHOP) == len(set(SHOP)) == 20 and set(NAIL) < set(SHOP) and SEVEN not in SHOP and 64 - 1 - 20 == 43
    assert not any(turns(c, '7') for c in SHOP)
    # exactly one is the same as at least one and at most one, on every truth set in a domain of five
    for bits in product((False, True), repeat=5):
        s = [i for i, b in enumerate(bits) if b]
        assert (len(s) == 1) == (bool(s) and all(b == c for b in s for c in s))
        assert (len(s) != 1) == (not s or any(b != c for b in s for c in s))
    whole, natural = range(-60, 61), range(61)
    assert solutions(lambda x: 2 * x + 1 == 7, whole) == [3]
    assert solutions(lambda x: x * x == 4, whole) == [-2, 2] and solutions(lambda x: x * x == 4, natural) == [2]
    assert solutions(lambda x: x * x == -1, whole) == []
    # the questions
    assert solutions(lambda x: 5 * x - 2 == 13, whole) == [3]
    assert solutions(lambda x: x * x < 1, whole) == [0] and solutions(lambda x: x * x < 2, whole) == [-1, 0, 1]
    assert solutions(lambda x: x * x == x, natural) == [0, 1]
    print('ok')
