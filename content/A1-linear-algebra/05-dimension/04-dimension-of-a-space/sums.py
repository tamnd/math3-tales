"""Every number of A1 5.4 that a reader can check. The hill keys have eight teeth; Oliver writes only the last three."""
from fractions import Fraction as F
from itertools import permutations, product

H1, H2, H3 = (1, 3, 0, 2, 1, 1, 0, 0), (1, 3, 0, 2, 1, 0, 1, 0), (-1, -3, 0, -2, -1, 0, 0, 1)   # crossing, field, balloon shed
HENRY, SILVER = (0, 0, 0, 0, 0, 1, 1, 1), (1, 3, 0, 2, 1, 0, 0, 0)


def rank(rows):
    M, r = [[F(x) for x in row] for row in rows], 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            f = M[i][c] / M[r][c]
            M[i] = [x - f * y for x, y in zip(M[i], M[r], strict=True)]
        r += 1
    return r


def mix(a, b, c):
    return tuple(a * x + b * y + c * z for x, y, z in zip(H1, H2, H3, strict=True))


# the velvet keeps the same number in each order
def velvet(keys):
    box = []
    for k in keys:
        if rank([*box, k]) > len(box): box.append(k)
    return len(box)


assert [rank([H1]), rank([H1, H2]), rank([H1, H2, H3]), rank([H1, H2, H3, HENRY])] == [1, 2, 3, 4]
field = [mix(a, b, 0) for a, b in ((1, 0), (0, 1), (1, 1), (2, -1), (3, 1))]
assert {velvet(p) for p in permutations(field)} == {2}
shed = [mix(*t) for t in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (1, 1, 1))]
assert {velvet(p) for p in permutations(shed)} == {3}
# in the railway, the field and the shed the front teeth go along with the back ones
tune = (1, 3, 0, 2, 1)
for a, b, c in product(range(-3, 4), repeat=3): assert mix(a, b, c)[:5] == tuple((a + b - c) * t for t in tune)
# Henry: the back three say (1, 1, 1), but the front bolts are at 1, 3, 0, 2, 1
assert mix(1, 1, 1) == (1, 3, 0, 2, 1, 1, 1, 1) != HENRY
assert tuple(x - y for x, y in zip(mix(1, 1, 1), HENRY, strict=True)) == SILVER
assert 2 + 3 + 4 == 9 and 28 == 1 + 9 + 17 + 1
assert (100 * 100, 1920 * 1080 * 3) == (10_000, 6_220_800)
# the game: a table of 3 by 3 whose rows and columns make nought; a field is free if the others do not fix it
lines = [[int(i // 3 == r) for i in range(9)] for r in range(3)] + [[int(i % 3 == c) for i in range(9)] for c in range(3)]
unit = [[int(i == j) for i in range(9)] for j in range(9)]


def play(order):
    rows, n = list(lines), 0
    for i in order:
        if rank([*rows, unit[i]]) > rank(rows): rows.append(unit[i]); n += 1
    return n


assert 9 - rank(lines) == 4
assert {play(p) for k, p in enumerate(permutations(range(9))) if k % 1777 == 0} == {4}       # each game has four free fields
T = ((2, 3, -5), (-1, 4, -3), (-1, -7, 8))                   # the table of the picture
assert all(sum(r) == 0 for r in T) and all(sum(c) == 0 for c in zip(*T, strict=True))
U = ((4, -6, 2), (1, 5, -6), (-5, 1, 4))
assert all(sum(r) == 0 for r in U) and all(sum(c) == 0 for c in zip(*U, strict=True))
for free in ((0, 1, 3, 4), (0, 4, 7, 8)): assert rank([*lines, *(unit[i] for i in free)]) == 9    # the bright fields fix the grey ones
# puzzles: tables of 2 by 3; symmetric tables of 2 by 2; 4 numbers with sum nought
assert (2 * 3, 3, 4 - 1) == (6, 3, 3)
print('ok')
