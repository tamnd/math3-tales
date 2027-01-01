"""All numbers of D11 12.4. Three heaps, the last pebble wins, and each position is marked from the end."""
from functools import cache
from itertools import combinations_with_replacement, product

START = (3, 4, 5)
SIZES = (4, 2, 1)
LINES = (1, 4, 5)       # what Alice leaves after her first move
GAME = [(3, 4, 5), (1, 4, 5), (1, 4, 3), (1, 2, 3), (1, 2, 0), (1, 1, 0), (0, 1, 0), (0, 0, 0)]


def moves(p, limit=99):
    """Each position that one move can leave; limit is the most that one may take."""
    return [p[:i] + (n,) + p[i + 1:] for i, h in enumerate(p) for n in range(h - 1, max(h - limit, 0) - 1, -1)]


@cache
def bad(p, limit=99):
    """True if the person who has to move can't force a win."""
    return all(not bad(tuple(sorted(q)), limit) for q in moves(p, limit))


def groups(n, sizes=SIZES):
    """The heap n laid in groups, the largest first, each size at most once."""
    out = []
    for g in sizes:
        if n >= g:
            out.append(g)
            n -= g
    assert n == 0
    return out


def single(p, sizes=SIZES):
    """The sizes that an odd number of heaps have."""
    return [g for g in sizes if sum(g in groups(h, sizes) for h in p) % 2]


def mend(p, sizes=SIZES):
    """The move of the tale: the largest single size, a heap that has it, and there each single size is turned round."""
    odd = single(p, sizes)
    i = next(i for i, h in enumerate(p) if odd[0] in groups(h, sizes))
    new = sum(g for g in sizes if (g in groups(p[i], sizes)) != (g in odd))
    return p[:i] + (new,) + p[i + 1:]


def wins(p, limit=99):
    return [q for q in moves(p, limit) if bad(tuple(sorted(q)), limit)]


if __name__ == '__main__':
    assert wins(START) == [LINES]
    assert wins((3, 4, 4)) == [(0, 4, 4)] and wins((0, 4, 5)) == [(0, 4, 4)]
    assert bad((1, 2, 3)) and len(moves((1, 2, 3))) == 6
    assert [groups(n) for n in range(1, 8)] == [[1], [2], [2, 1], [4], [4, 1], [4, 2], [4, 2, 1]]
    for p in product(range(8), repeat=3):
        q = tuple(sorted(p))
        assert bad(q) == (not single(p)) == (p[0] ^ p[1] ^ p[2] == 0)
        if single(p):
            assert mend(p) in moves(p) and not single(mend(p))
        else:
            assert all(single(r) for r in moves(p))
    assert single(START) == [2] and mend(START) == LINES
    assert len(moves(LINES)) == 10
    for p in moves(LINES):
        assert wins(p) == [mend(p)] or len(wins(p)) > 1
    assert all(b in moves(a) for a, b in zip(GAME, GAME[1:], strict=False)) and all(bad(tuple(sorted(p))) for p in GAME[1::2])
    assert mend((1, 2, 5)) == (1, 2, 3) and single((1, 2, 5)) == [4, 2]
    assert mend((7, 9, 12), (8, 4, 2, 1)) == (5, 9, 12) and single((7, 9, 12), (8, 4, 2, 1)) == [2] and wins((7, 9, 12)) == [(5, 9, 12)]
    some = list(combinations_with_replacement(range(1, 8), 3))
    assert len(some) == 84 and sum(bad(p) for p in some) == 7
    # questions of the tale
    assert wins((1, 2, 6)) == [(1, 2, 3)] and sorted(wins((1, 1, 1))) == [(0, 1, 1), (1, 0, 1), (1, 1, 0)]
    # at most two pebbles in one move
    assert bad((1, 1, 3), 2) and single((1, 1, 3)) == [2, 1] and mend((1, 1, 3)) == (1, 1, 0)
    assert LINES not in wins(START, 2) and sorted(wins(START, 2)) == [(3, 2, 5), (3, 4, 4)]
    print('12.4 ok')
