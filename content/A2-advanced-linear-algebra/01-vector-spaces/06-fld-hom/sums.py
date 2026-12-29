"""The numbers of A2 1.6: plates with two rows and three columns, Forsolk's five, the closed box, the home trick, the puzzles and the play."""
from itertools import combinations, product


def lin(cs, ps):
    """The sum of the plates ps, each taken as often as cs says."""
    return tuple(sum(c*p[i] for c, p in zip(cs, ps, strict=True)) for i in range(len(ps[0])))


def rank(rows, p=10007):
    """The rank, counted with a clock of p hours; the entries are small, so it is the rank with plain numbers."""
    m = [[x % p for x in r] for r in rows]; k = 0
    for j in range(len(m[0])):
        s = next((i for i in range(k, len(m)) if m[i][j]), None)
        if s is None: continue
        m[k], m[s] = m[s], m[k]; inv = pow(m[k][j], -1, p); m[k] = [x*inv % p for x in m[k]]
        for i in range(len(m)):
            if i != k: m[i] = [(a-m[i][j]*b) % p for a, b in zip(m[i], m[k], strict=True)]
        k += 1
    return k


def push(plate, levers):
    """What the two hands show."""
    return tuple(sum(plate[3*i+j]*levers[j] for j in range(3)) for i in range(2))


# The plate that fell on the foot, the frame, and the sum of two plates.
A, B = (1, 2, 0, 0, -1, 3), (0, 1, 1, 2, 1, -1)
assert [push(A, v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0))] == [(1, 0), (2, -1), (0, 3), (3, -1)]
S = lin((1, 1), (A, B)); assert S == (1, 3, 1, 2, 0, 2)
assert all(push(S, v) == tuple(a+b for a, b in zip(push(A, v), push(B, v), strict=True)) for v in product(range(-2, 3), repeat=3))

# Forsolk's five: upper row, lower row, three columns. One of them is a double, and the corner is out of reach.
FIVE = R1, R2, C1, C2, C3 = (1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 1), (1, 0, 0, 1, 0, 0), (0, 1, 0, 0, 1, 0), (0, 0, 1, 0, 0, 1)
corner = (1, 0, 0, 0, 0, 0)
assert lin((1, 1), (R1, C2)) == (1, 2, 1, 0, 1, 0) and lin((1, -1, -1), (R1, C2, C3)) == (1, 0, 0, 0, -1, -1)
assert lin((1, 1, -1, -1), (R1, R2, C2, C3)) == C1 and lin((1, 1), (R1, R2)) == lin((1, 1, 1), (C1, C2, C3)) == (1,)*6
assert rank(FIVE) == 4 and rank((*FIVE, corner)) == 5


def fits(p):
    """The test at home: in each rectangle both crosswise sums are the same."""
    return all(p[a]+p[3+b] == p[b]+p[3+a] for a, b in combinations(range(3), 2))


assert all(fits(lin(c, FIVE)) for c in product(range(-1, 2), repeat=5)) and not fits(corner)

# The six plain plates.
E = [tuple(int(k == i) for k in range(6)) for i in range(6)]
assert rank(E) == 6 and lin(A, E) == A and [i+1 for i, x in enumerate(A) if x] == [1, 2, 5, 6]

# The closed box: 2 and 5 give 7, with the nail 6.
assert 2+5 == 7 != 6

# Three rows and three columns: the rectangles that differ are the ones with the changed number in them, and they find it.
row, col = (4, -1, 7), (2, 0, 5)
for r, c in product(range(3), repeat=2):
    T = {(i, j): row[i]+col[j]+(3 if (i, j) == (r, c) else 0) for i in range(3) for j in range(3)}
    rect = [((a, d), (b, e)) for a, b in combinations(range(3), 2) for d, e in combinations(range(3), 2)]
    wrong = [{(a, d), (b, e), (a, e), (b, d)} for (a, d), (b, e) in rect if T[a, d]+T[b, e] != T[a, e]+T[b, d]]
    assert len(wrong) == 4 and set.intersection(*wrong) == {(r, c)}

# The puzzles.
assert 3*4 == 12 and 3+4 == 7 and 2*3+5*(-1) == 1
assert lin((3, 1, 1, 2), (R1, R2, C2, C3)) == (3, 4, 5, 1, 2, 3) and fits((3, 4, 5, 1, 2, 3))
assert not fits((3, 4, 5, 1, 2, 4)) and 4+4 == 8 and 5+2 == 7

# The play: job 3 can be done with the five, and job 5 cannot be done with the six.
assert lin((1, 1, -1, -1, -1), FIVE) == (0,)*6 and rank(E) == len(E)

# The cards: three inputs and two loudspeakers.
assert 3*2 == 6
