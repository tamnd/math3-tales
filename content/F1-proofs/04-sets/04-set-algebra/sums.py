"""The twelve cups of F1 4.4: every number of the tale, and each law tested on all small sets."""
from itertools import chain, combinations, product

# a cup is (broken, blue, gold rim, number)
KINDS = {(True, True, False): 1, (True, False, False): 1, (True, False, True): 1, (False, True, False): 3,
         (False, True, True): 1, (False, False, False): 3, (False, False, True): 2}
CUPS = {(*k, i) for k, n in KINDS.items() for i in range(n)}
A, B, C = ({c for c in CUPS if c[i]} for i in range(3))


def inv(s):
    return CUPS - s


def subsets(u):
    return [set(s) for s in chain.from_iterable(combinations(sorted(u), k) for k in range(len(u) + 1))]


if __name__ == '__main__':
    assert len(CUPS) == 12 and (len(A), len(B), len(A & B), len(A | B)) == (3, 5, 1, 7)
    assert (len(A - B), len(B - A), len(inv(A | B))) == (2, 4, 5) and 1 + 2 + 4 + 5 == 12
    # the note, the two ways, and the short label
    assert inv(A | B) == inv(A) & inv(B) and (len(inv(A)), len(inv(B))) == (9, 7)
    assert len(inv(A) | inv(B)) == 11 == 9 + 7 - 5 and inv(A) | inv(B) == inv(A & B) and len(inv(A & B)) == 11
    assert len((inv(A) | inv(B)) & A) == 2
    # the woman with the pictures of broken china
    assert len(C) == 4 and len(A & (B | C)) == 2 and A & (B | C) == (A & B) | (A & C) and len(A & B) == len(A & C) == 1
    assert len(A | (B & C)) == 4 and (len(A | B), len(A | C)) == (7, 6) and A | (B & C) == (A | B) & (A | C)
    # numbers have only one of the two laws
    assert 2 * (3 + 4) == 14 == 2 * 3 + 2 * 4 and 2 + 3 * 4 == 14 and (2 + 3) * (2 + 4) == 30
    # the tray
    assert (A | B) - B == A - B and len((A | B) - B) == 2 != len(A)
    # every law on all subsets of {1, 2, 3}
    u = {1, 2, 3}
    for a, b in product(subsets(u), repeat=2):
        assert u - (a | b) == (u - a) & (u - b) and u - (a & b) == (u - a) | (u - b)
        assert (a <= b) == (a & b == a) == (a | b == b) and (a | b) - b == a - b and (((a | b) - b == a) == (not a & b))
        assert a & b <= a <= a | b and a | a == a == a & a and a | set() == a and a & set() == set()
        for c in subsets(u):
            assert a & (b | c) == (a & b) | (a & c) and a | (b & c) == (a | b) & (a | c)
            assert c - (a | b) == (c - a) & (c - b)
    # a fourth circle: at most 6 cuts, 6 arcs, 6 new places
    assert 8 + 2 * 3 == 14 < 2 ** 4 == 16
    # question 3
    a = {1}
    assert a - (a - a) == {1} and (a - a) - a == set()
