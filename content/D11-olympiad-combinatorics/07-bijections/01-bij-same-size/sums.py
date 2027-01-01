"""The numbers of 7.1: a plank of six metres, its five marks, and the boxes in which the order is lost."""
from itertools import product
from math import comb

LENGTH = 6
SHOWN = (2, 1, 3)
# the lines of the first list, sorted by the number of pieces, with one line twice
OLIVER = ([(6,)] + [(a, 6 - a) for a in range(1, 6)] + [(1,) * 6] + [tuple(2 if i == k else 1 for i in range(5)) for k in range(5)]
          + [(1, 1, 4), (1, 4, 1), (4, 1, 1), (2, 2, 2), (1, 2, 3), (3, 2, 1), (2, 1, 3), (3, 1, 2), (1, 2, 3)])


def planks(n):
    """All ways to cut n metres into whole metres, found without the marks: choose the first piece, then cut the rest."""
    return [()] if n == 0 else [(a,) + rest for a in range(1, n + 1) for rest in planks(n - a)]


def there(plank):
    """At each mark: True if there is a cut."""
    cuts, at = set(), 0
    for piece in plank[:-1]:
        at += piece
        cuts.add(at)
    return tuple(k in cuts for k in range(1, sum(plank)))


def back(row):
    out, piece = [], 1
    for cut in row:
        if cut:
            out.append(piece)
            piece = 1
        else:
            piece += 1
    return tuple(out + [piece])


def rows(n):
    return list(product((False, True), repeat=n - 1))


BY_PIECES = [sum(len(p) == k for p in planks(LENGTH)) for k in range(1, LENGTH + 1)]
BOXES = sorted({tuple(sorted(p, reverse=True)) for p in planks(LENGTH)}, reverse=True)
SHARE = {b: sum(tuple(sorted(p, reverse=True)) == b for p in planks(LENGTH)) for b in BOXES}

if __name__ == '__main__':
    assert [len(planks(n)) for n in (1, 2, 3, 4, 5, 6)] == [1, 2, 4, 8, 16, 32]
    for n in range(1, 11):
        assert len(planks(n)) == 2 ** (n - 1) and len(set(planks(n))) == len(planks(n))
        assert all(back(there(p)) == p for p in planks(n)) and all(there(back(r)) == r for r in rows(n))
        assert all(sum(there(p)) == len(p) - 1 for p in planks(n))
    assert there(SHOWN) == (False, True, True, False, False)
    assert len(OLIVER) == 21 and len(set(OLIVER)) == 20
    three = {p for p in planks(6) if len(p) == 3}
    assert three - set(OLIVER) == {(1, 3, 2), (2, 3, 1)} and not any(len(p) == 4 for p in OLIVER)
    assert BY_PIECES == [1, 5, 10, 10, 5, 1] == [comb(5, k) for k in range(6)]
    assert len(BOXES) == 11 and SHARE[(3, 2, 1)] == 6 and SHARE[(6,)] == 1 and SHARE[(3, 3)] == 1 and sum(SHARE.values()) == 32
    assert sum(len(p) == 3 for p in planks(5)) == 6 == comb(4, 2)
    assert 2 ** 4 == 16 and 2 ** 9 == 512 == len(planks(10))
    print('7.1: all sums are right')
