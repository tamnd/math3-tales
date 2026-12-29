"""The numbers of A1 7.4: four guests on four chairs, crossings of threads, and the six products of the barn."""
from itertools import combinations, permutations
from math import factorial, prod


def crossings(p):
    """The pairs that stand the wrong way round."""
    return sum(a > b for a, b in combinations(p, 2))


def sign(p):
    return (-1)**crossings(p)


def exchange(p, i, j):
    p = list(p)
    p[i], p[j] = p[j], p[i]
    return tuple(p)


# ---- the supper: Queenie, Alice, Oliver and Gregory sit on the chairs 1 to 4
supper = (3, 1, 4, 2)
assert crossings(supper) == 3
a = exchange(supper, 0, 1)
b = exchange(a, 1, 3)
c = exchange(b, 2, 3)
assert (a, b, c) == ((1, 3, 4, 2), (1, 2, 4, 3), (1, 2, 3, 4)) and [crossings(x) for x in (a, b, c)] == [2, 1, 0]

# ---- each exchange turns odd into even; so an even count of exchanges never seats the four
for n in (2, 3, 4, 5):
    for p in permutations(range(n)):
        for i, j in combinations(range(n), 2):
            assert (crossings(p)+crossings(exchange(p, i, j))) % 2 == 1
reach = {supper}
for _ in range(12):
    reach = {exchange(exchange(p, *s), *t) for p in reach for s in combinations(range(4), 2) for t in combinations(range(4), 2)} | reach
assert len(reach) == 12 and (1, 2, 3, 4) not in reach
# with two equal stools the third exchange and one of the stools make two turns for each
assert sign((*supper, 5, 6)) == -1 and sign((*supper, 6, 5)) == 1

# ---- the six products of the barn
barn = [[2, 1, 1], [2, 3, 1], [2, 2, 4]]
six = {p: sign(p)*prod(barn[i][p[i]] for i in range(3)) for p in permutations(range(3))}
assert six == {(0, 1, 2): 24, (0, 2, 1): -4, (1, 0, 2): -8, (1, 2, 0): 2, (2, 0, 1): 4, (2, 1, 0): -6}
assert sum(six.values()) == 12 and 24+2+4 == 30 and 4+8+6 == 18
assert 3**3 == 27 and factorial(3) == 6 and factorial(4) == 24 and factorial(5) == 120

# ---- the table lying on its side gives the same number
side = [list(r) for r in zip(*barn, strict=True)]
assert sum(sign(p)*prod(side[i][p[i]] for i in range(3)) for p in permutations(range(3))) == 12


def det(m):
    n = len(m)
    return sum(sign(p)*prod(m[i][p[i]] for i in range(n)) for p in permutations(range(n)))


# ---- the slanted lines on a table of four: eight products, and the wrong number
def slanted(m):
    n = len(m)
    return sum(prod(m[i][(i+k) % n] for i in range(n))-prod(m[i][(k-i) % n] for i in range(n)) for k in range(n))


assert slanted(barn) == 12
two = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
assert det(two) == -1 and slanted(two) == 0

# ---- the puzzles
assert crossings((2, 4, 1, 3)) == 3 and crossings((4, 3, 2, 1)) == 6 and crossings((2, 3, 4, 1)) == 3
m = [[1, 0, 2], [0, 3, 1], [2, 1, 0]]
assert [prod(m[i][p[i]] for i in range(3)) for p in permutations(range(3))] == [0, 1, 0, 0, 0, 12] and det(m) == -13

# ---- the trick with the hidden cards: 4 5 ? 1 ? after four exchanges
fits = [p for p in permutations(range(1, 6)) if p[0] == 4 and p[1] == 5 and p[3] == 1 and sign(p) == 1]
assert fits == [(4, 5, 3, 1, 2)] and crossings(fits[0]) == 8
