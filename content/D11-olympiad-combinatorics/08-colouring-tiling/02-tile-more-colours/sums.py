"""The numbers of D11 8.2: 21 boards of three squares and one small tile on a floor of 8 x 8.

A square is a pair (row, column), both from 1, and row 1 is on top."""
from itertools import product

N = 8
SQUARES = [(r, c) for r in range(1, N + 1) for c in range(1, N + 1)]


def word(r, c, k=3):
    """What one says on a square if one counts to k and begins with 1 in the left upper corner."""
    return (r + c - 2) % k + 1


def mirror_word(r, c, k=3, n=N):
    """The same, but the count begins in the right upper corner."""
    return word(r, n + 1 - c, k)


def count(cells, f=word, k=3):
    return [sum(1 for q in cells if f(*q, k) == w) for w in range(1, k + 1)]


def floor(a, b):
    return [(r, c) for r in range(1, a + 1) for c in range(1, b + 1)]


def bars(a, b, k):
    """All places of a board of k squares on a x b."""
    flat = [tuple((r, c + i) for i in range(k)) for r in range(1, a + 1) for c in range(1, b - k + 2)]
    tall = [tuple((r + i, c) for i in range(k)) for r in range(1, a - k + 2) for c in range(1, b + 1)]
    return flat + tall


def cover(free, k):
    """One covering of a set of squares by boards of k squares, or None. Goes through all cases."""
    free = frozenset(free)
    if not free:
        return []
    r, c = min(free)
    for bar in (tuple((r, c + i) for i in range(k)), tuple((r + i, c) for i in range(k))):
        if all(q in free for q in bar):
            rest = cover(free - set(bar), k)
            if rest is not None:
                return [bar, *rest]
    return None


SLASH = {q for q in SQUARES if word(*q) == 2}            # marked with / : the tile may lie here, says the first count
BACK = {q for q in SQUARES if mirror_word(*q) == 2}      # marked with \ : says the count from the other corner
PLACES = sorted(SLASH & BACK)

FOUND = (6, 3)        # the place of the small tile in the first covering


def _b(r, c, way):
    return tuple((r, c + i) if way == '-' else (r + i, c) for i in range(3))


COVERING = [_b(*x) for x in (
    (1, 1, '|'), (1, 2, '|'), (1, 3, '-'), (1, 6, '|'), (1, 7, '|'), (1, 8, '|'), (2, 3, '-'), (3, 3, '-'), (4, 1, '-'), (4, 4, '-'), (4, 7, '|'), (4, 8, '|'),
    (5, 1, '-'), (5, 4, '-'), (6, 1, '|'), (6, 2, '|'), (6, 4, '-'), (7, 3, '-'), (7, 6, '-'), (8, 3, '-'), (8, 6, '-'))]


def turned(cells, n=N):
    """A quarter turn to the right."""
    return [tuple(sorted((c, n + 1 - r) for r, c in b)) for b in cells]


def most(hole):
    """At most this many boards fit beside the small tile, by the two counts: each board needs each word once."""
    rest = [q for q in SQUARES if q != hole]
    return min(count(rest) + count(rest, mirror_word))


# A try with the tile in the corner: twenty boards, and three squares stay open.
CORNER = [_b(*x) for x in (
    (1, 2, '-'), (1, 5, '-'), (1, 8, '|'), (2, 1, '-'), (2, 4, '-'), (2, 7, '|'), (3, 1, '-'), (3, 4, '-'), (4, 1, '-'), (4, 4, '-'), (4, 8, '|'),
    (5, 1, '-'), (5, 4, '-'), (5, 7, '|'), (6, 1, '-'), (6, 4, '-'), (7, 1, '-'), (7, 4, '-'), (8, 1, '-'), (8, 4, '-'))]


TRIES = {(1, 1): CORNER,
         (1, 2): [_b(*x) for x in (
             (1, 1, '|'), (1, 4, '-'), (1, 7, '|'), (1, 8, '|'), (2, 2, '|'), (2, 3, '-'), (2, 6, '|'), (3, 3, '-'), (4, 1, '|'), (4, 3, '-'), (4, 7, '|'),
             (4, 8, '|'), (5, 2, '|'), (5, 3, '|'), (5, 4, '-'), (6, 4, '|'), (6, 5, '|'), (7, 6, '-'), (8, 1, '-'), (8, 6, '-'))],
         (4, 5): [_b(*x) for x in (
             (1, 1, '-'), (1, 5, '-'), (1, 8, '|'), (2, 1, '-'), (2, 4, '|'), (2, 5, '-'), (3, 1, '-'), (3, 5, '-'), (4, 1, '|'), (4, 2, '|'), (4, 3, '|'),
             (4, 7, '|'), (4, 8, '|'), (5, 4, '-'), (6, 4, '|'), (6, 5, '|'), (7, 1, '-'), (7, 6, '-'), (8, 1, '-'), (8, 6, '-'))]}


def left_open(boards, hole):
    return [q for q in SQUARES if q != hole and not any(q in b for b in boards)]


def chess(cells):
    return [sum(1 for r, c in cells if (r + c) % 2 == p) for p in (0, 1)]


if __name__ == '__main__':
    assert 64 == 21 * 3 + 1
    assert all(len({word(*q) for q in b}) == 3 and len({mirror_word(*q) for q in b}) == 3 for b in bars(8, 8, 3))
    assert count(SQUARES) == count(SQUARES, mirror_word) == [21, 22, 21]
    diagonals = [sum(1 for r, c in SQUARES if r + c == s) for s in range(2, 17)]
    assert diagonals == [1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 1]
    assert diagonals[1::3] == [2, 5, 8, 5, 2] and sum(diagonals[1::3]) == 22
    assert diagonals[0::3] == [1, 4, 7, 6, 3] and diagonals[2::3] == [3, 6, 7, 4, 1]
    assert all((q in SLASH) == ((q[0] + q[1]) % 3 == 0) and (q in BACK) == ((q[0] - q[1]) % 3 == 0) for q in SQUARES)
    assert PLACES == [(3, 3), (3, 6), (6, 3), (6, 6)]
    assert len(SLASH) == len(BACK) == 22 and len(SLASH | BACK) == 40
    # the covering of the picture and its turns
    for turn, hole in ((COVERING, (6, 3)), (turned(COVERING), (3, 3)), (turned(turned(COVERING)), (3, 6)), (turned(turned(turned(COVERING))), (6, 6))):
        assert sorted([q for b in turn for q in b] + [hole]) == SQUARES and all(tuple(sorted(b)) in bars(8, 8, 3) for b in turn)
    # all 64 places of the tile, by trying everything
    good = [q for q in SQUARES if count([p for p in SQUARES if p != q]) == [21, 21, 21] and cover(set(SQUARES) - {q}, 3)]
    assert good == PLACES
    # the try with the tile in the corner
    opened = left_open(CORNER, (1, 1))
    assert len({q for b in CORNER for q in b}) == 60 and len(CORNER) == 20 and all(b in bars(8, 8, 3) for b in CORNER), opened
    assert most((1, 1)) == 20 and sorted(word(*q) for q in opened) == [2, 2, 3], opened
    opens = {(1, 1): [(7, 8), (8, 7), (8, 8)], (1, 2): [(1, 3), (6, 6), (7, 1)], (4, 5): [(1, 4), (4, 6), (6, 6)]}
    for hole, boards in TRIES.items():
        assert len(boards) == 20 and len({q for b in boards for q in b} - {hole}) == 60 and left_open(boards, hole) == opens[hole]
    assert all(most(q) == (21 if q in PLACES else 20) for q in SQUARES)
    # black and white: eleven boards of one kind and ten of the other, for each place of the tile
    for q in SQUARES:
        b, w = chess([p for p in SQUARES if p != q])
        assert {b, w} == {31, 32} and {2 * 10 + 11, 2 * 11 + 10} == {31, 32}
    # boards of k squares on a x b: the rule, by trying everything on small floors
    for k, a, b in product((2, 3, 4), range(1, 8), range(1, 8)):
        if a * b <= 36 and a <= b:
            assert (cover(floor(a, b), k) is not None) == (a % k == 0 or b % k == 0), (a, b, k)
    assert chess(floor(6, 6)) == [18, 18] and count(floor(6, 6), k=4) == [9, 10, 9, 8]
    assert count(floor(2, 2), k=4) == [1, 2, 1, 0]
    for k in range(2, 13):           # the corner: one word stands in each of its r rows
        for r in range(1, k):
            for s in range(r, k):
                n = count(floor(r, s), k=k)
                assert n[word(1, s, k) - 1] == r and r * k > r * s
    assert count(floor(10, 10), k=4) == [25, 26, 25, 24]
    # boards of six on eight by nine: the corner has two "threes", the floor thirteen
    assert count(floor(2, 3), k=6) == [1, 2, 2, 1, 0, 0] and 8 * 9 == 12 * 6 and count(floor(8, 9), k=6)[2] == 13
    # question 3: the area is right, and no side can be divided by 8
    assert 12 * 20 == 15 * 2 * 8 and 12 % 8 and 20 % 8
    print('8.2: all sums are right', opened)
