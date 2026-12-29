"""Check the numbers of tale 5.4: the recipe of the trainer, the wrong line, the stair, Number Eight and the puzzles."""


def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def one(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mix(c, M):
    n = len(M[0])
    return [[sum(c[k]*M[k][i][j] for k in range(len(c))) for j in range(n)] for i in range(n)]


def put(p, A):
    """The plate p(A). The recipe p begins with the number."""
    P, out = one(len(A)), []
    for _ in p:
        out.append(P); P = mm(P, A)
    return mix(p, out)


def mul(p, q):
    r = [0]*(len(p)+len(q)-1)
    for i in range(len(p)):
        for j in range(len(q)):
            r[i+j] += p[i]*q[j]
    return r


def chi(A):
    """det(t I - A) as a recipe, by going along the first row."""
    M = [[[-A[i][j], int(i == j)] for j in range(len(A))] for i in range(len(A))]

    def det(M):
        if len(M) == 1:
            return M[0][0]
        s = [0]*(len(M)*1+1)
        for j in range(len(M)):
            for k, c in enumerate(mul(M[0][j], det([r[:j]+r[j+1:] for r in M[1:]]))):
                if c:
                    s[k] += (-1)**j*c
        return s
    return det(M)


Z = [[0, 0], [0, 0]]
A, I = [[2, 1], [1, 1]], one(2)
assert chi(A) == [1, -3, 1] and put([1, -3, 1], A) == Z and mm(A, A) == [[5, 3], [3, 2]]
# the slips for the two starts
assert [[r[0] for r in M] for M in (I, A, mm(A, A))] == [[1, 0], [2, 1], [5, 3]] and [[r[1] for r in M] for M in (I, A, mm(A, A))] == [[0, 1], [1, 1], [3, 2]]
# the wrong line, with the slope in the place of the square
assert 2+1 == 3 and put([-3, 2], A) == [[1, 2], [2, -1]] != Z
# the stair: (t - A)(t + C) = (t^2 - 3t + 1) standing still
C = [[-1, 1], [1, -2]]
assert C == mix([1, -3], [A, I]) and mix([1, -1], [C, A]) == [[-3, 0], [0, -3]] and mm(A, C) == [[-1, 0], [0, -1]]
A2, AC = mm(A, A), mm(A, C)
L = [A2, mix([1, -1], [AC, A2]), mix([-1], [AC])]
assert L[1] == mix([-3], [A]) and L[2] == I and mix([1, 1, 1], L) == Z
for t in range(-5, 6):
    U, V = [[t-2, -1], [-1, t-1]], [[t-1, 1], [1, t-2]]
    assert mm(U, V) == [[t*t-3*t+1, 0], [0, t*t-3*t+1]]
# Number Eight: the last factor comes from the sum of the slope, which is minus one
m = [0, 0, 0, 1, 1, 2, 1, 1]
for c in range(-9, 10):
    assert (mul(m, [-c, 1])[7] == 1) == (c == 0)
assert mul(m, [0, 1]) == [0, 0, 0, 0, 1, 1, 2, 1, 1]


# an own model with the same recipe, only to check the text: stairs of three and one, a quarter turn and a third of a turn
def blocks(*B):
    n = sum(len(b) for b in B); M = [[0]*n for _ in range(n)]; o = 0
    for b in B:
        for i in range(len(b)):
            for j in range(len(b)):
                M[o+i][o+j] = b[i][j]
        o += len(b)
    return M


E = blocks([[0, 1, 0], [0, 0, 1], [0, 0, 0]], [[0]], [[0, -1], [1, 0]], [[0, -1], [1, -1]])
assert chi(E) == [0, 0, 0, 0, 1, 1, 2, 1, 1] and sum(E[i][i] for i in range(8)) == -1 and put(chi(E), E) == [[0]*8 for _ in range(8)]
assert 8*8 == 64 and 93-64 == 29
# the play
assert chi([[3, 0], [0, 3]]) == [9, -6, 1] and all((put([q, -p, 1], [[3, 0], [0, 3]]) == Z) == (q == 3*p-9) for p in range(-12, 13) for q in range(-12, 13))
S = [[1, 1], [0, 1]]; T = one(2)
for k in range(1, 101):
    T = mm(T, S); assert T == [[1, k], [0, 1]] == mix([k, 1-k], [S, I])
# the puzzles
N = [[4, 1], [2, 3]]
assert chi(N) == [10, -7, 1] and mm(N, N) == [[18, 7], [14, 11]] and put(chi(N), N) == Z
B = mix([3, -1], [I, A]); assert B == [[1, -1], [-1, 2]] and mm(A, B) == I
print('5.4 ok')
