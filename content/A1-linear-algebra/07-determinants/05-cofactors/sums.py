"""The numbers of A1 7.5: the barn with its lease, 24 cupboards, and the table of the hill with ten rows."""
from fractions import Fraction as F
from math import factorial


def minor(m, i, j):
    """The table without row i and column j."""
    return [[x for t, x in enumerate(r) if t != j] for s, r in enumerate(m) if s != i]


def doors(m, row=0):
    """The determinant by the doors along one row."""
    if not m:
        return 1
    return sum((-1)**(row+j)*x*doors(minor(m, row, j)) for j, x in enumerate(m[row]) if x)


def pulls(m):
    """The determinant by elimination, and how many multiplications and divisions it takes."""
    m, d, n, ops = [[F(x) for x in r] for r in m], F(1), len(m), 0
    for k in range(n):
        p = next((i for i in range(k, n) if m[i][k]), None)
        if p is None:
            return F(0), ops
        if p != k:
            m[k], m[p], d = m[p], m[k], -d
        d *= m[k][k]
        for i in range(k+1, n):
            c = m[i][k]/m[k][k]
            m[i] = [x-c*y for x, y in zip(m[i], m[k], strict=True)]
            ops += n-k
    return d, ops+n-1


# ---- the barn with its lease: years, east, north, up
lease = [[0, 2, 1, 1], [0, 2, 3, 1], [0, 2, 2, 4], [5, 3, 1, 2]]
barn = [[2, 1, 1], [2, 3, 1], [2, 2, 4]]
assert minor(lease, 3, 0) == barn and doors(barn) == 12 and (-1)**(3+0) == -1
assert doors(lease) == pulls(lease)[0] == -60 == -5*12
assert all(doors(lease, r) == -60 for r in range(4))
# three exchanges bring the last row to the top
top = [lease[3], lease[0], lease[1], lease[2]]
assert doors(top) == 60
assert 4*3*2*1 == factorial(4) == 24

# ---- the table of the hill
hill = [[-5, -4, 1, -2, -1, 2, -4, 1, -1, -1], [4, 5, 2, -2, -1, -3, 3, -2, 4, -2], [5, 5, 3, -3, -1, -4, 3, -2, 5, -3],
        [-4, -6, -2, 4, 3, 4, 1, -1, -5, 4], [3, 2, 1, -2, -1, -3, -2, 1, 1, -3], [-2, -6, -2, 2, 2, 2, -4, 3, -4, 1],
        [2, -2, 1, 3, 3, -1, 3, -3, -2, -1], [-2, 1, 1, -1, -1, 2, 3, -1, 4, 2], [1, -2, -2, 1, 3, 1, 2, -1, -2, 4],
        [-5, -4, -3, 4, 2, 5, 2, F(-3, 2), -5, 6]]
assert all(x for r in hill for x in r) and sum(len(r) for r in hill) == 100
assert pulls(hill) == (-3, 339)
assert factorial(10) == 3628800 == 42*24*3600

# ---- the table of the experiment: each row and each column gives 42
small = [[2, 0, 1], [3, 4, 0], [1, 2, 5]]
side = [list(c) for c in zip(*small, strict=True)]
assert {doors(small, r) for r in range(3)} == {doors(side, r) for r in range(3)} == {42}
assert [doors(minor(small, 0, j)) for j in range(3)] == [20, 15, 2] and 2*20+1*2 == 42

# ---- the puzzles
p = [[1, 2, 7], [0, 3, 0], [2, 5, 4]]
assert doors(p) == 3*(1*4-7*2) == -30
q = [[2, 1, 0, 0], [5, 3, 0, 0], [9, 8, 1, 2], [7, 7, 3, 4]]
assert doors(q) == (2*3-1*5)*(1*4-2*3) == -2
assert factorial(5) == 120 and factorial(6) == 720

# ---- the tables of the play
assert doors([[1, 2, 0, 3], [0, 1, 0, 2], [4, 1, 2, 1], [2, 0, 0, 1]]) == 2*doors([[1, 2, 3], [0, 1, 2], [2, 0, 1]]) == 6
