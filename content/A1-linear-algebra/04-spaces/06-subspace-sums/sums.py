"""Check the two lamplighters of A1 4.6: streets plus alleys, the bill, the closed alley, and the trick at home."""
from itertools import permutations, product
from random import Random


def cloth(r, c): return tuple(tuple(a + b for b in c) for a in r)
def square(p): return all(p[i][j] + p[k][m] == p[i][m] + p[k][j] for i in range(len(p)) for k in range(len(p)) for j in range(len(p)) for m in range(len(p)))


# the maps: the tall one goes along the street, the short one through the alley
assert tuple(a + b for a, b in zip((2, 0), (0, 3), strict=True)) == (2, 3)

# one tablecloth on nine lamps, in three ways, and with the last alley closed
P = ((5, 3, 5), (2, 0, 2), (5, 3, 5))
assert cloth((3, 0, 3), (2, 0, 2)) == cloth((4, 1, 4), (1, -1, 1)) == cloth((5, 2, 5), (0, -2, 0)) == P
# the last alley is closed: exactly one way is left
assert [(r, c) for r in product(range(-6, 7), repeat=3) for c in product(range(-6, 7), repeat=2) if cloth(r, (*c, 0)) == P] == [((5, 2, 5), (0, -2))]
rng = Random(6)
for _ in range(200):
    r, c = ([rng.randint(-5, 9) for _ in range(10)] for _ in range(2))
    assert cloth(r, c) == cloth([a + c[-1] for a in r], [b - c[-1] for b in c])

# the bill: a hundred lamps at two cost twenty pennies, whoever has done it
full = tuple((2,) * 10 for _ in range(10))
for a in range(3):
    assert cloth((a,) * 10, (2 - a,) * 10) == full and 10 * a + 10 * (2 - a) == 20

# what both can do alone: all lamps equal, and nothing else (three streets, three alleys)
across = {tuple((a,) * 3 for a in r) for r in product(range(4), repeat=3)}
down = {(c,) * 3 for c in product(range(4), repeat=3)}
assert across & down == {((k,) * 3,) * 3 for k in range(4)}

# one lamp alone cannot be made: the corners of a square do not agree
ONE = ((0, 0, 0), (0, 1, 0), (0, 0, 0))
assert not square(ONE) and square(P) and ONE[0][0] + ONE[1][1] == 1 and ONE[0][1] + ONE[1][0] == 0

# at home: 1 4 6 and 2 5 8; three numbers from different rows and columns always add up to 26
T = cloth((1, 4, 6), (2, 5, 8))
assert T == ((3, 6, 9), (6, 9, 12), (8, 11, 14)) and {sum(T[i][p[i]] for i in range(3)) for p in permutations(range(3))} == {26}

# puzzles: the two planes, and three lines in one plane
assert tuple(a + b for a, b in zip((1, 2, 0), (0, 0, 3), strict=True)) == tuple(a + b for a, b in zip((0, 2, 0), (1, 0, 3), strict=True)) == (1, 2, 3)
assert 2 * 3 + 3 * 1 == 9 and cloth((3, 1), (4, 0)) == ((7, 3), (5, 1)) and 7 + 1 == 3 + 5
