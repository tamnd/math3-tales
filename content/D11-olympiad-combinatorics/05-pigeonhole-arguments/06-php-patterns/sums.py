"""The numbers of D11 5.6. Each nail in the text and in the pictures comes from here."""
from itertools import combinations, product

WIDE, HIGH = 12, 7  # the board
A, B, C = (2.4, 5.4), (9.6, 4.9), (5.4, 1.6)  # three corners
P, Q = (4.9, 3.7), (6.8, 3.4)  # two nails inside
FIVE = [(2.2, 1.6), (6.4, .8), (10, 2.8), (8.2, 6), (3, 5.4)]  # the string touches all
FOUR = [(1.8, 1.4), (9.6, 1), (10.2, 5.6), (2.8, 6), (6.6, 3)]  # the string touches four
EIGHT = [(2, 3), (8, 2), (12, 7), (0, 1), (8, 3), (10, 0), (2, 4), (0, 6)]  # no frame with five corners


def turn(a, b, c):
    """Larger than 0 if the way a, b, c turns to one side, smaller than 0 if to the other, 0 on one line."""
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def string(nails):
    """The nails at which a tight string round all nails has its corners."""
    out = []
    for line in (sorted(nails), sorted(nails, reverse=True)):
        half = []
        for p in line:
            while len(half) > 1 and turn(half[-2], half[-1], p) <= 1e-9:
                half.pop()
            half.append(p)
        out += half[:-1]
    return out


def frame(nails):
    """Is each of the nails a corner of the string round them?"""
    return len(string(nails)) == len(nails)


def rooms(step=.05):
    """The rooms into which the six lines through A, B, C, P cut the board: signs of the turns, and the grid nails in it."""
    found = {}
    for i, j in product(range(1, round(WIDE / step)), range(1, round(HIGH / step))):
        x = (i * step, j * step)
        turns = [turn(a, b, x) for a, b in combinations((A, B, C, P), 2)]
        if min(map(abs, turns)) > 1e-9:
            found.setdefault(tuple(t > 0 for t in turns), []).append(x)
    return found


def inside(x):
    return len({turn(a, b, x) > 0 for a, b in ((A, B), (B, C), (C, A))}) == 1


if __name__ == '__main__':
    assert [len(string(n)) for n in (FIVE, FOUR, [A, B, C, P, Q])] == [5, 4, 3]
    assert not frame([A, B, C, P]) and not frame([A, B, C, Q])
    # the line through P and Q: A and B on one side, C on the other
    assert turn(P, Q, A) * turn(P, Q, B) > 0 > turn(P, Q, A) * turn(P, Q, C)
    assert [f for f in combinations((A, B, C, P, Q), 4) if frame(f)] == [(A, B, P, Q)]
    assert all(frame([n for n in FIVE if n != out]) for out in FIVE)
    # Oliver's rooms: 6 inside the triangle, 6 behind a corner, 6 beyond a side, and a frame in each
    kinds = []
    for nails in rooms().values():
        x = nails[len(nails) // 2]
        kinds.append((inside(x), len(string([A, B, C, P, x]))))
        for y in nails[::40]:
            assert any(frame(f) for f in combinations((A, B, C, P, y), 4))
    assert len(kinds) == 18 and [kinds.count(k) for k in ((True, 3), (False, 3), (False, 4))] == [6, 6, 6]
    # the theorem on a small grid: all five nails of 4 by 4 places with no three in one line
    grid = list(product(range(4), repeat=2))
    for five in combinations(grid, 5):
        if all(turn(*t) for t in combinations(five, 3)):
            assert any(frame(f) for f in combinations(five, 4))
    # eight nails without a frame of five
    assert len(EIGHT) == 8 and all(turn(*t) for t in combinations(EIGHT, 3)) and len(list(combinations(EIGHT, 5))) == 56
    assert not any(frame(f) for f in combinations(EIGHT, 5))
    assert string(EIGHT) == [(0, 1), (10, 0), (12, 7), (0, 6)] and (8, 3) in EIGHT  # the frame in the picture
    print('ok')
