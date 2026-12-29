"""Check the numbers of tale 5.3: the slips of the trainer, the shortest recipes, the gauge of Number Eight and the puzzles."""
from fractions import Fraction as F


def beat(A, v):
    return [sum(row[j]*v[j] for j in range(len(v))) for row in A]


def slips(A, v, k):
    out = [v]
    for _ in range(k):
        out.append(beat(A, out[-1]))
    return out


def mix(p, s):
    return [sum(p[k]*s[k][i] for k in range(len(p))) for i in range(len(s[0]))]


def solve(cols, b):
    """Numbers c with c0 cols0 + c1 cols1 + ... = b, or None. The columns are independent."""
    n = len(cols); M = [[F(c[i]) for c in cols]+[F(b[i])] for i in range(len(b))]; r = 0
    for j in range(n):
        p = next(i for i in range(r, len(M)) if M[i][j])
        M[r], M[p] = M[p], M[r]; M[r] = [x/M[r][j] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][j]:
                f = M[i][j]; M[i] = [M[i][k]-f*M[r][k] for k in range(n+1)]
        r += 1
    return None if any(row[n] for row in M[r:]) else [M[i][n] for i in range(n)]


def shortest(A, v):
    """The shortest recipe that makes nought from the start v, with 1 in front of the last slip."""
    s = [v]
    while True:
        w = beat(A, s[-1]); c = solve(s, w)
        if c is not None:
            return [int(-x) for x in c]+[1]
        s.append(w)


def mul(p, q):
    r = [0]*(len(p)+len(q)-1)
    for i in range(len(p)):
        for j in range(len(q)):
            r[i+j] += p[i]*q[j]
    return r


# the trainer with three dials: a quarter turn in two of them, and the last one is wiped out
T = [[0, -1, 0], [1, 0, 0], [0, 0, 0]]
s = slips(T, [1, 0, 1], 5)
assert s == [[1, 0, 1], [0, 1, 0], [-1, 0, 0], [0, -1, 0], [1, 0, 0], [0, 1, 0]]
assert shortest(T, [0, 0, 1]) == [0, 1] and shortest(T, [1, 0, 0]) == [1, 0, 1] and shortest(T, [1, 0, 1]) == [0, 1, 0, 1]
assert mix([1, 1, 1], s) == [0, 1, 1] and mix([0, 1, 0, 1], s) == [0, 0, 0] and mul([0, 1], [1, 0, 1]) == [0, 1, 0, 1]
assert mix([0, -1, 0, 0, 0, 1], s) == [0, 0, 0] and mul([0, 1, 0, 1], [-1, 0, 1]) == [0, -1, 0, 0, 0, 1]
# good for all starts: the three starts with one dial at 1
assert all(mix([0, 1, 0, 1], slips(T, v, 3)) == [0, 0, 0] for v in ([1, 0, 0], [0, 1, 0], [0, 0, 1]))
# the cracked gauge of Number Eight, slips 0 to 11
g = [7, 1, -4, 0, 4, -2, -1, 1, -1, 2, 0, -4]
R = [0, 0, 0, 1, 1, 2, 1, 1]
assert [R[k]*g[k] for k in range(3, 8)] == [0, 4, -4, -1, 1] and all(sum(R[k]*g[k+i] for k in range(8)) == 0 for i in range(5))
# the breath
assert 300-3 == 297 and 297-200 == 97 and 97-4 == 93 and 80+80+40 == 200
# the play
assert shortest([[1, 1], [1, 0]], [1, 0]) == [-1, -1, 1]
P = [[0, 1, 0], [1, 0, 0], [0, 0, 2]]
assert shortest(P, [1, 0, 0]) == [-1, 0, 1] and shortest(P, [0, 0, 1]) == [-2, 1] and shortest(P, [1, 0, 1]) == mul([-1, 0, 1], [-2, 1]) == [2, -1, -2, 1]
# the puzzles
A = [[2, 1, 0], [0, 2, 0], [0, 0, 3]]; e = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
assert [shortest(A, v) for v in e] == [[-2, 1], [4, -4, 1], [-3, 1]] and slips(A, e[1], 2) == [[0, 1, 0], [1, 2, 0], [4, 4, 0]]
assert mul([4, -4, 1], [-3, 1]) == [-12, 16, -7, 1] and all(mix([-12, 16, -7, 1], slips(A, v, 3)) == [0, 0, 0] for v in e)
Q = [[1, -2], [0, 0]]
assert [shortest(Q, v) for v in ([1, 0], [0, 1])] == [[-1, 1], [0, -1, 1]] and beat(Q, [-2, 0]) == [-2, 0]
print('5.3 ok')
