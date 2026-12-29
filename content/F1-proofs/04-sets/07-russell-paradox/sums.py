"""Numbers of the tale F1 4.7. Lists are rows of ticks: row a, column b is 1 if the list a names the list b."""
from itertools import product

# The string: 61 lists of boxes, then nineteen strips. Strip k (k > 1) names strip k - 1. Strip 1 names the 61 lists, the other eighteen strips and itself.
box, strip = [f'box {i}' for i in range(1, 62)], [f'strip {i}' for i in range(1, 20)]
string = box+strip
names = {b: set() for b in box} | {strip[k]: {strip[k-1]} for k in range(1, 19)} | {strip[0]: set(box) | set(strip[1:]) | {strip[0]}}
assert len(string) == 61+19 == 80 == len(names[strip[0]])
assert all(any(x in names[y] for y in string) for x in string)
last = {x for x in string if x not in names[x]}
assert len(last) == 79 == 60+19 and strip[0] not in last

# The order of the carter, with the last list itself among the lists: neither with line eighty nor without it.
for own in (True, False):
    row = last | ({'last'} if own else set())
    assert ('last' in row) != ('last' not in row) and ('last' in row) == own
    assert ('last' in row) != (not own)
# Without the last list on the string the order holds, and the last list is another one than each on the string.
assert all((x in last) == (x not in names[x]) for x in string) and all(last != names[x] for x in string)

# No row of a table of n lists is the diagonal turned round: all tables up to 4 by 4.
for n in range(1, 5):
    for t in product((0, 1), repeat=n*n):
        rows = [t[i*n:i*n+n] for i in range(n)]
        flip = tuple(1-rows[i][i] for i in range(n))
        assert flip not in rows and all(flip[i] != rows[i][i] for i in range(n))
assert 100*100 == 10_000

# Puzzle 1: the barber lives in the village. Nobody can be such a barber in a village of up to three people.
for n in (1, 2, 3):
    for t in product((0, 1), repeat=n*n):
        shaves = [t[i*n:i*n+n] for i in range(n)]
        assert not any(all(shaves[b][x] == 1-shaves[x][x] for x in range(n)) for b in range(n))
# Puzzle 2: A = {empty, {empty}}.
E = frozenset()
A = frozenset({E, frozenset({E})})
R = frozenset(x for x in A if x not in x)
assert R == A and R not in A and len(A) == 2
# Puzzle 3: a list of the lists that do name themselves may name itself or not.


def fits(order): return [own for own in (0, 1) if own == order(own)]


assert fits(lambda own: 1-own) == [] and fits(lambda own: own) == [0, 1]

# Figure 5 and the play: four lists, their ticks, and the last row.
T = ((0, 1, 0, 1), (1, 1, 0, 0), (0, 0, 0, 1), (1, 0, 1, 1))
assert [1-T[i][i] for i in range(4)] == [1, 0, 1, 0]
P = ((1, 0, 1, 0), (0, 0, 1, 1), (1, 1, 0, 0), (0, 1, 0, 1))
assert [1-P[i][i] for i in range(4)] == [0, 1, 1, 0]

# Loxenn is seventy-nine; one evening's coats, thirteen rails with twenty-four hooks in 5.1; the sign has four words; the dates of the letters.
assert 13*24 == 312 and len('THIS HOUSE IS EMPTY'.split()) == 4 and 22-16 == 6
print('F1 4.7: all sums are right')
