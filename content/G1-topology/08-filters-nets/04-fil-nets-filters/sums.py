"""The journals and sieves of G1 8.4: from a journal to its sieve, and from a sieve to its journal."""
from itertools import combinations, product
from math import cos, hypot, sin

STONES = ('a', 'b', 'c')
SHEETS = [frozenset(s) for k in range(4) for s in combinations(STONES, k)]
HUTS = frozenset((0, 1))
JOURNALS = [[0, 1] * 20, [1, 0] * 20, [0, 0, 1, 1] * 10]  # the hut on each evening, three journals
ROUND = [(cos(n) / n, sin(n) / n) for n in range(1, 200)]  # Moore goes round the well, in miles


def built(base, sheets=SHEETS):
    """All sheets that contain a set of the base."""
    return frozenset(s for s in sheets if any(s >= b for b in base))


def pages(sieve):
    """The journal of a sieve: a page for each sheet and each point on it."""
    return [(x, a) for a in sieve for x in sorted(a)]


def later(new, old):
    """A page is later when its sheet lies in the sheet of the other page."""
    return new[1] <= old[1]


def tail(page, book):
    return frozenset(p[0] for p in book if later(p, page))


def is_filter(kept):
    full = SHEETS[-1]
    return (full in kept and frozenset() not in kept and all(a & b in kept for a in kept for b in kept)
            and all(b in kept for a in kept for b in SHEETS if b >= a))


SIEVE = built([frozenset('ab')])
BOOK = sorted(pages(SIEVE), key=lambda p: (-len(p[1]), p[0]))

if __name__ == '__main__':
    # round the well: the ring of 1/5 mile has all evenings from the sixth on, and not the fifth
    far = [hypot(*p) for p in ROUND]
    assert all(d < 1 / 5 - 1e-9 for d in far[5:]) and abs(far[4] - 1 / 5) < 1e-9
    # each tail of the three journals is {0, 1}, so they give one and the same sieve
    for j in JOURNALS:
        assert all(frozenset(j[n:]) == HUTS for n in range(30))
    # the even pages of the first journal have only the hut 0
    assert set(JOURNALS[0][::2]) == {0} and set(JOURNALS[0][1::2]) == {1}
    # five pages for the sieve that keeps {a, b} and {a, b, c}
    assert [(x, len(a)) for x, a in BOOK] == [('a', 3), ('b', 3), ('c', 3), ('a', 2), ('b', 2)]
    # the way back gives the same sieve, for each of the seven sieves on three stones, and the tail from (x, A) is A
    seven = [k for bits in product((0, 1), repeat=8) if is_filter(k := frozenset(s for s, b in zip(SHEETS, bits, strict=True) if b))]
    assert len(seven) == 7
    for k in seven:
        book = pages(k)
        assert all(tail(p, book) == p[1] for p in book)
        assert built([tail(p, book) for p in book]) == k
        # two pages have a common later page
        assert all(any(later(r, p) and later(r, q) for r in book) for p in book for q in book)
    # one point for each sheet is not enough: each such journal gives a larger sieve
    ab, abc = frozenset('ab'), frozenset('abc')
    for x, y in product('ab', 'abc'):
        book = [(x, ab), (y, abc)]
        sieve = built([tail(p, book) for p in book])
        assert sieve > SIEVE and sieve == built([frozenset(x)]) and len(sieve) == 4
    print('ok')
