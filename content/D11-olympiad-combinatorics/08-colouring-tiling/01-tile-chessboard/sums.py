"""The numbers of D11 8.1: a floor of 6 by 6 squares with two iron posts, and boards of two squares.

A square is (row, column), both from 1, and row 1 is at the top. A board is a pair of neighbouring squares.
"""
from itertools import combinations

N = 6
SQUARES = [(r, c) for r in range(1, N + 1) for c in range(1, N + 1)]
POSTS = ((1, 1), (6, 6))
FLOOR = [s for s in SQUARES if s not in POSTS]
NEED = 17


def flat(r, *columns):
    return [((r, c), (r, c + 1)) for c in columns]


def tall(c, *rows):
    return [((r, c), (r + 1, c)) for r in rows]


# Oliver's first try, and the same try after two boards slid by one square, and after two more
FIRST = flat(1, 2, 4) + tall(6, 1) + flat(2, 1, 3) + tall(5, 2) + flat(3, 1, 3) + tall(6, 3) + flat(4, 1, 3) + tall(5, 4) + flat(5, 1, 3) + flat(6, 1, 3)


def slide(boards, old, new):
    assert old in boards
    return [new if b == old else b for b in boards]


SECOND = slide(slide(FIRST, ((3, 6), (4, 6)), ((4, 6), (5, 6))), ((6, 3), (6, 4)), ((6, 4), (6, 5)))
THIRD = slide(slide(SECOND, ((1, 6), (2, 6)), ((2, 6), (3, 6))), ((6, 1), (6, 2)), ((6, 2), (6, 3)))
# two new beginnings: from the middle, and round the edge
MIDDLE = (flat(3, 3) + flat(4, 3) + tall(2, 3) + tall(5, 3) + flat(2, 2, 4) + flat(5, 2, 4) + flat(1, 3, 5) + flat(6, 3, 1)
          + tall(1, 4) + tall(6, 2) + tall(1, 2) + tall(6, 4))
EDGE = (flat(1, 2, 4) + tall(6, 1, 3) + flat(6, 4, 2) + tall(1, 5, 3) + flat(2, 1, 4) + tall(5, 3) + flat(5, 4) + flat(5, 2)
        + flat(4, 3) + tall(2, 3) + flat(3, 3))
TRIES = dict(first=FIRST, second=SECOND, third=THIRD, middle=MIDDLE, edge=EDGE)
# the floor of six squares: four in a row, one above the second and one below the third
SIX = [(1, 2), (2, 1), (2, 2), (2, 3), (2, 4), (3, 3)]
# one closed walk through all 36 squares: row 1 to the right, then to and fro, and home through column 1
WALK = ([(1, c) for c in range(1, 7)] + [(2, c) for c in range(6, 1, -1)] + [(3, c) for c in range(2, 7)] + [(4, c) for c in range(6, 1, -1)]
        + [(5, c) for c in range(2, 7)] + [(6, c) for c in range(6, 0, -1)] + [(r, 1) for r in range(5, 1, -1)])
OTHER = ((1, 1), (4, 5))  # one black and one white square for the posts


def black(s):
    return (s[0] + s[1]) % 2 == 0


def near(a, b):
    """Neighbours share a side. A corner is not enough."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def left_open(boards, floor=FLOOR):
    """The open squares of a try. It fails if a board lies outside or on another board."""
    used = [s for b in boards for s in b]
    assert all(near(*b) for b in boards) and len(used) == len(set(used)) and set(used) <= set(floor), boards
    return sorted(set(floor) - set(used))


def most(floor):
    """The largest number of boards that fit on a floor: each board joins a black and a white square."""
    partner = {}

    def find(s, seen):
        for t in floor:
            if near(s, t) and t not in seen:
                seen.add(t)
                if t not in partner or find(partner[t], seen):
                    partner[t] = s
                    return True
        return False
    return sum(find(s, set()) for s in floor if black(s))


def along(walk, posts):
    """Boards laid along a closed walk that two posts cut into two pieces."""
    i, j = sorted(walk.index(p) for p in posts)
    parts = (walk[i + 1:j], walk[j + 1:] + walk[:i])
    assert all(len(p) % 2 == 0 for p in parts)
    return [(p[k], p[k + 1]) for p in parts for k in range(0, len(p), 2)], parts


if __name__ == '__main__':
    assert len(SQUARES) == 36 and len(FLOOR) == 34 == 2 * NEED
    gaps = {k: left_open(b) for k, b in TRIES.items()}
    assert all(len(b) == 16 for b in TRIES.values()) and all(len(g) == 2 for g in gaps.values())
    assert gaps['first'] == [(5, 6), (6, 5)] and gaps['second'] == [(3, 6), (6, 3)] and gaps['third'] == [(1, 6), (6, 1)]
    print(gaps)
    assert all(not black(s) for g in gaps.values() for s in g)
    assert sum(map(black, SQUARES)) == 18 and all(map(black, POSTS))
    assert sum(map(black, FLOOR)) == 16 and sum(not black(s) for s in FLOOR) == 18
    assert all(black(a) != black(b) for a in SQUARES for b in SQUARES if near(a, b))
    assert most(FLOOR) == 16
    # the floor of six: as many black as white squares, two boards at most, and the reason of the text
    assert sum(map(black, SIX)) == 3 and most(SIX) == 2
    assert [t for t in SIX if near(t, (1, 2))] == [(2, 2)] and [t for t in SIX if near(t, (2, 1))] == [(2, 2)]
    # the closed walk, and the two posts on squares of different colours: all 18 times 18 pairs
    assert sorted(WALK) == SQUARES and all(near(a, b) for a, b in zip(WALK, WALK[1:] + WALK[:1], strict=True))
    for a, b in combinations(SQUARES, 2):
        floor = [s for s in SQUARES if s not in (a, b)]
        if black(a) != black(b):
            assert left_open(along(WALK, (a, b))[0], floor) == []
        else:
            assert most(floor) == 16
    assert black(OTHER[0]) and not black(OTHER[1])
    print([len(p) for p in along(WALK, OTHER)[1]])
    # questions at the end: the floor of 5 by 5 without its middle, and the floor of 6 by 6 without two neighbouring corners
    five = [(r, c) for r in range(1, 6) for c in range(1, 6)]
    assert sum(map(black, five)) == 13
    for gone in five:
        assert (most([s for s in five if s != gone]) == 12) == black(gone)
