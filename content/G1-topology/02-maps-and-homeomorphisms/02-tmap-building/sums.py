"""The numbers of tale 2.2: two machines in a row, a bridge from two sides, and a roof that is the lower of two slopes."""
from fractions import Fraction as F
from itertools import product

GAP = F(54, 100)   # the two halves miss each other by 54 centimetres


def double(x):
    return 2 * x


def plus(x):
    return x + 3


def left(x):
    """The height of the left half of the bridge over the place x, for x from 0 to 2."""
    return 1 + F(x) / 2


def right(x):
    """The height of the right half after the repair, for x from 2 to 4."""
    return 3 - F(x) / 2


def wrong(x):
    """The right half before the repair."""
    return right(x) + GAP


def back_plus(a, b):
    return a - 3, b - 3


def back_double(a, b):
    return F(a) / 2, F(b) / 2


HOUSE = [set(), {'a'}, {'a', 'b'}, {'a', 'b', 'c'}]

if __name__ == '__main__':
    assert (double(3), plus(double(3)), double(plus(3))) == (6, 9, 12)
    assert back_plus(7, 11) == (4, 8) and back_double(4, 8) == (2, 4)
    grid = [F(k, 100) for k in range(-1000, 1000)]
    assert all((7 < plus(double(x)) < 11) == (2 < x < 4) for x in grid)
    # the bridge
    assert left(0) == 1 == right(4) and left(2) == right(2) == 2
    assert wrong(2) - left(2) == GAP and wrong(2) == F(254, 100)
    walk = [F(k, 100) for k in range(0, 401)]
    # the closed set F of the heights from 1.5 to 1.8
    assert [x for x in walk if x <= 2 and F(3, 2) <= left(x) <= F(9, 5)] == [x for x in walk if 1 <= x <= F(8, 5)]
    assert [x for x in walk if x >= 2 and F(3, 2) <= right(x) <= F(9, 5)] == [x for x in walk if F(12, 5) <= x <= 3]
    # the roof: the lower of the two slopes is the bridge
    assert all(min(left(x), right(x)) == (left(x) if x <= 2 else right(x)) for x in walk)
    a = F(3, 2)
    for x in walk:
        assert (min(left(x), right(x)) > a) == (left(x) > a and right(x) > a) == (1 < x < 3)
        assert (min(left(x), right(x)) < a) == (left(x) < a or right(x) < a) == (x < 1 or x > 3)
        assert (max(left(x), right(x)) > a) == (left(x) > a or right(x) > a)
        assert (max(left(x), right(x)) < a) == (left(x) < a and right(x) < a)
    # question 1: x for x <= 0 and x*x for x >= 0 agree at 0. Question 2: the open sets of the part {b, c} of the doll's house
    assert 0 == 0 * 0
    part = [u & {'b', 'c'} for u in HOUSE]
    assert {frozenset(p) for p in part} == {frozenset(), frozenset('b'), frozenset('bc')}
    # The three parts of the pasting lemma are thm:tmap-pasting of the handbook, and the rays are prop:tmap-subbasis-test.
    # On finite spaces with two or three points the lemma is checked here in full: two closed parts, or any open parts.
    def spaces(points):
        sets = [frozenset(p for p, k in zip(points, bits, strict=True) if k) for bits in product((0, 1), repeat=len(points))]
        for keep in product((0, 1), repeat=len(sets)):
            t = {s for s, k in zip(sets, keep, strict=True) if k}
            if frozenset() in t and frozenset(points) in t and all(u | v in t and u & v in t for u in t for v in t):
                yield t, sets
    seen = broken = 0
    lamp = [frozenset(), frozenset({1}), frozenset({0, 1})]
    for t, sets in spaces((0, 1, 2)):
        whole = frozenset((0, 1, 2))
        for A, B in product(sets, repeat=2):
            if A | B != whole:
                continue
            for h in product((0, 1), repeat=3):
                def good(part, h=h, t=t):
                    return all(any(frozenset(x for x in part if h[x] in v) == u & part for u in t) for v in lamp)
                if good(A) and good(B):
                    if (whole - A in t and whole - B in t) or (A in t and B in t):
                        assert good(whole)
                        seen += 1
                    elif not good(whole):
                        broken += 1
    assert seen > 0 and broken > 0
    print('ok')
