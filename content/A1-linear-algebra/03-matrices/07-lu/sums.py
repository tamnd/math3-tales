"""Every number of A1 3.7 that a reader can check. The left side of each load is 2 1 over 4 5."""
from fractions import Fraction as F


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)] for r in a]


def lu(a):
    """The two triangles, and the number of steps with numbers that they cost."""
    n, u, steps = len(a), [[F(x) for x in r] for r in a], 0
    low = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(k+1, n):
            low[i][k] = u[i][k]/u[k][k]
            u[i] = [x-low[i][k]*y for x, y in zip(u[i], u[k], strict=True)]
            steps += 1+2*(n-1-k)
    return low, u, steps


def down(low, b):
    """The first room: from the top line down."""
    z = []
    for r, v in zip(low, b, strict=True): z.append(v-sum(x*y for x, y in zip(r, z, strict=False)))
    return z


def up(u, z):
    """The second room: from the bottom line up."""
    n = len(u)
    x = [F(0)]*n
    for i in reversed(range(n)): x[i] = (z[i]-sum(u[i][j]*x[j] for j in range(i+1, n)))/u[i][i]
    return x


A = [[2, 1], [4, 5]]
LOADS = [(3, 9), (4, 14), (5, 13), (8, 22), (7, 20)]
LOW, UP, STEPS = lu(A)

if __name__ == '__main__':
    assert LOW == [[1, 0], [2, 1]] and UP == [[2, 1], [0, 3]] and mul(LOW, UP) == A
    # Oliver's plate with the minus sign makes something else
    assert mul([[1, 0], [-2, 1]], UP) == [[2, 1], [-4, 1]] and mul([[1, 0], [-2, 1]], A) == UP
    rooms = [(down(LOW, b), up(UP, down(LOW, b))) for b in LOADS]
    assert rooms == [([3, 3], [1, 1]), ([4, 6], [1, 2]), ([5, 3], [2, 1]), ([8, 6], [3, 2]), ([7, 6], [F(5, 2), 2])]
    for b, (_, x) in zip(LOADS, rooms, strict=True): assert mul(A, [[v] for v in x]) == [[v] for v in b]

    # the hours of Mr Edmund: ninety-six loads, three times each, twenty minutes each time
    assert 96*3*20 == 5760 and 5760/60 == 96
    # from seven o'clock until twenty to twelve
    assert 280/96 < 3

    # steps with numbers for two unknowns: three to make the triangles, six for each load
    assert STEPS == 3 and 2+4 == 6
    assert (3*(3+6), 3+3*6) == (27, 21) and (100*(3+6), 3+100*6) == (900, 603)

    # a thousand unknowns and a hundred loads
    n = 1000
    cut, solve = F(2, 3)*n**3, 2*n**2
    assert round(float(100*(cut+solve))/1e9, 3) == 66.867 and round(float(cut+100*solve)/1e9, 3) == 0.867
    assert round(float(100*(cut+solve)/(cut+100*solve)), 1) == 77.2

    # puzzles: the crane, three lines, and the back gate
    assert lu([[3, 1], [6, 4]])[:2] == ([[1, 0], [2, 1]], [[3, 1], [0, 2]])
    assert down([[1, 0], [2, 1]], (5, 14)) == [5, 4] and up([[3, 1], [0, 2]], [5, 4]) == [1, 2]
    T = [[2, 1, 1], [4, -6, 0], [-2, 7, 2]]
    low, u, _ = lu(T)
    assert low == [[1, 0, 0], [2, 1, 0], [-1, -1, 1]] and u == [[2, 1, 1], [0, -8, -2], [0, 0, 1]] and mul(low, u) == T
    assert down(low, (5, -2, 9)) == [5, -12, 2] and up(u, [5, -12, 2]) == [1, 1, 2]
    B, P = [[0, 1], [1, 1]], [[0, 1], [1, 0]]
    assert mul(P, B) == [[1, 1], [0, 1]] and up([[1, 1], [0, 1]], [5, 2]) == [3, 2]
    assert mul(B, [[3], [2]]) == [[2], [5]]

    # the play: each table, its triangles and its loads
    JOBS = {'bridge': (A, 2, [(3, 9), (4, 14), (8, 22)]), 'crane': ([[3, 1], [6, 4]], 2, [(5, 14), (7, 16), (11, 26)]),
            'ferry': ([[1, 2], [-1, 1]], -1, [(5, 1), (8, 1), (1, -4)]), 'lift': ([[2, 3], [6, 8]], 3, [(5, 14), (8, 22), (7, 20)])}
    for name, (m, k, loads) in JOBS.items():
        low, u, _ = lu(m)
        assert low[1][0] == k, name
        for b in loads: assert all(x.denominator == 1 and -6 <= x <= 6 for x in up(u, down(low, b))), (name, b)
    print('3.7 ok')
