"""Check the numbers of tale 2.1: sixty holes, twenty shadows, and the slats of the signal table."""

HOLES = [(x, y) for x in range(10) for y in range(6)]


def mark(p):
    """The mark on which the pin p throws its shadow. The light goes two to the left for each row forward."""
    x, y = p
    return x-2*y


slat = {}
for p in HOLES:
    slat.setdefault(mark(p), []).append(p)

# the order is four, and the pin stands on three
assert mark((5, 1)) == 3 and mark((7, 2)) == 3 and mark((9, 3)) == 3 and mark((3, 0)) == 3
assert slat[3] == [(3, 0), (5, 1), (7, 2), (9, 3)]
assert mark((6, 1)) == 4 and mark((6, 2)) == 2 and mark((5, 2)) == 1
assert slat[4] == [(4, 0), (6, 1), (8, 2)]

# the question to the reader
assert slat[2] == [(2, 0), (4, 1), (6, 2), (8, 3)]

# the slats: each hole on exactly one, twenty of them, from -10 to 9
assert len(HOLES) == 60 == sum(map(len, slat.values()))
assert sorted(slat) == list(range(-10, 10)) and len(slat) == 20
assert slat[0] == [(0, 0), (2, 1), (4, 2), (6, 3), (8, 4)]
assert max(map(len, slat.values())) == 5 and slat[-10] == [(0, 5)] and slat[9] == [(9, 0)]

# same shadow exactly if the walk from one hole to the other goes along the light
assert all((mark(p) == mark(q)) == (p[0]-q[0] == 2*(p[1]-q[1])) for p in HOLES for q in HOLES)

# the slat of nought holds the zero and is closed. The slat of three is not
nought = set(slat[0])
assert (0, 0) in nought and (0, 0) not in slat[3]
assert all(mark((p[0]+q[0], p[1]+q[1])) == 0 for p in nought for q in nought)
assert mark((3+5, 0+1)) == 6

# the other lamp of the play: one to the left for each row, mark x-y; and puzzle 2: straight on, mark x
assert sorted(p for p in HOLES if p[0]-p[1] == 3) == [(3, 0), (4, 1), (5, 2), (6, 3), (7, 4), (8, 5)]
assert len({x-y for x, y in HOLES}) == 15 and len({x for x, _ in HOLES}) == 10

# puzzle 1: the slat of minus one
assert slat[-1] == [(1, 1), (3, 2), (5, 3), (7, 4), (9, 5)] and mark((9, 4)) == 1 and mark((9, 5)) == -1
# puzzle 3: x + y = 7 has the solution (7, 0), and the others differ by a step (-1, 1)
assert all(a+b == 7 for a, b in [(7-t, t) for t in range(6)])
print('sums of 2.1: ok')
