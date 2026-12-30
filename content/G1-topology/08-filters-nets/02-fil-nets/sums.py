"""The numbers of G1 8.2: a journal with two clocks, a committee, a copied journal and a bag of bills."""
from fractions import Fraction as F
from itertools import combinations

RING = F(1, 10)  # the ring round the lake, in miles
START = (21, 21)  # from this page on, each page is in the ring
PILE = [(1, 1), (1, 2), (1, 3), (1, 4)]  # the pages in Oliver's pile
WALK = [F(1) if n % 2 == 0 else F(1, 2 ** ((n + 1) // 2)) for n in range(16)]  # the forgetful ant of 8.1
POINTERS = [3, 1, 7, 5, 11, 9, 15, 13]  # the old pages that the new pages 1 to 8 point to
BILLS = [F(1, 2**k) for k in range(1, 11)]  # the bills in the first bag
MIXED = [F((-1) ** (k + 1), k) for k in range(1, 11)]  # bills and refunds: 1, -1/2, 1/3, up to -1/10


def error(page):
    return F(1, page[0]) + F(1, page[1])


def later(q, p):
    return q[0] >= p[0] and q[1] >= p[1]


def directed(d, after):
    """Reflexive, transitive, and each two have a common later one."""
    return (all(after(a, a) for a in d) and all(after(c, a) for a in d for b in d for c in d if after(b, a) and after(c, b))
            and all(any(after(c, a) and after(c, b) for c in d) for a in d for b in d))


def groups(most):
    return [frozenset(g) for k in range(most + 1) for g in combinations((1, 2, 3), k)]


def contains(b, a):
    return b >= a


def extra():
    """The bills 1/11, 1/13, 1/15 and so on, until they are more than 1 together."""
    total, k, count = F(0), 11, 0
    while total <= 1:
        total, k, count = total + F(1, k), k + 2, count + 1
    return total, k - 2, count


if __name__ == '__main__':
    pages = [(m, n) for m in range(1, 8) for n in range(1, 8)]
    assert directed(pages, later)
    assert not later((2, 5), (5, 2)) and not later((5, 2), (2, 5)) and later((5, 5), (2, 5)) and later((5, 5), (5, 2))
    assert all(later(q, (2, 3)) for q in ((3, 3), (2, 4), (5, 7)))
    # all groups of three members are a directed set, the groups with at most two are not
    assert directed(groups(3), contains) and not directed(groups(2), contains)
    assert not any(g >= {1, 2} and g >= {3} for g in groups(2))
    # and there a journal is in the end in two places at once: from {1, 2} on the soup is pea, from {3} on it is bean
    soup = {g: 'pea' if g == {1, 2} else 'bean' for g in groups(2)}
    assert all(soup[g] == 'pea' for g in groups(2) if g >= {1, 2}) and all(soup[g] == 'bean' for g in groups(2) if g >= {3})
    # the error of Moore's pages
    assert (error((1, 1)), error((2, 3)), error((5, 5)), error((20, 20))) == (2, F(5, 6), F(2, 5), RING)
    assert error(START) == F(2, 21) < RING and round(float(F(2, 21)), 3) == .095
    assert all(error((m, n)) < RING for m in range(21, 200) for n in range(21, 200))
    assert all(error((1, n)) > 1 for n in range(1, 5000)) and [error(p) for p in PILE] == [2, F(3, 2), F(4, 3), F(5, 4)]
    # the copied journal: the old pages 0, 1, 2 have the distances 1, 1/2, 1 and so on
    copied = [WALK[p] for p in POINTERS]
    assert copied == [F(1, 4), F(1, 2), F(1, 16), F(1, 8), F(1, 64), F(1, 32), F(1, 256), F(1, 128)]
    assert all(POINTERS[k] >= 10 for k in (6, 7)) and POINTERS[5] == 9 and POINTERS[4] == 11
    assert WALK[::2] == [1] * 8  # the even pages stay at the start
    # the first bag: once the first four bills are out, the sum stays between 15/16 and 1
    assert sum(BILLS[:4]) == F(15, 16) and all(F(15, 16) <= sum(BILLS[:4]) + sum(c) < 1 for k in range(7) for c in combinations(BILLS[4:], k))
    # the second bag: after the first ten papers the sum is 0.646, and bills alone lift it by more than 1
    assert round(float(sum(MIXED)), 3) == .646
    total, last, count = extra()
    assert (last, count) == (75, 33) and 1 < total < F(102, 100)
    # not checked by a program: the theorems on closure, continuity, Hausdorff spaces and cluster points (handbook, section 8.2)
    print('ok')
