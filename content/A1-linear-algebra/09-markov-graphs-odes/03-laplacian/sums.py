"""The numbers of A1 9.3: four baths, five bridges, and three ways to join six islands."""
from math import sqrt

FOUR = (4, [(0, 1), (0, 2), (0, 3), (1, 3), (2, 3)])  # Heron, Goose, Reed, Onion
TRIANGLES = (6, [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)])
LINE = (6, [(i, i + 1) for i in range(5)])
JOINED = (6, [*TRIANGLES[1], (2, 3)])
RING = (6, [(i, (i + 1) % 6) for i in range(6)])
ALL = (6, [(i, j) for i in range(6) for j in range(i + 1, 6)])
STEP = .1  # in one round this part of a difference goes over each bridge


def adjacency(graph):
    n, edges = graph
    return [[int((i, j) in edges or (j, i) in edges) for j in range(n)] for i in range(n)]


def degree(graph):
    return [sum(row) for row in adjacency(graph)]


def laplacian(graph):
    a, d = adjacency(graph), degree(graph)
    return [[d[i] if i == j else -a[i][j] for j in range(len(d))] for i in range(len(d))]


def incidence(graph):
    """One row for each bridge, with 1 at its first end and -1 at its second."""
    n, edges = graph
    return [[(k == i) - (k == j) for k in range(n)] for i, j in edges]


def apply(m, u):
    return [sum(a * b for a, b in zip(row, u, strict=True)) for row in m]


def rounds(graph, u, k, step=STEP):
    m, out = laplacian(graph), [list(u)]
    for _ in range(k):
        out.append([a - step * b for a, b in zip(out[-1], apply(m, out[-1]), strict=True)])
    return out


def grumble(graph, u):
    return [(u[i] - u[j]) ** 2 for i, j in graph[1]]


def eigen(m):
    """Eigenvalues and eigenvectors of a symmetric matrix by Jacobi's turns, the smallest first."""
    n = len(m)
    a, v = [[float(x) for x in row] for row in m], [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(60):
        for p in range(n):
            for q in range(p + 1, n):
                if abs(a[p][q]) < 1e-15:
                    continue
                th = (a[q][q] - a[p][p]) / (2 * a[p][q])
                t = (1 if th >= 0 else -1) / (abs(th) + sqrt(th * th + 1))
                c = 1 / sqrt(t * t + 1)
                s = t * c
                for k in range(n):
                    a[k][p], a[k][q] = c * a[k][p] - s * a[k][q], s * a[k][p] + c * a[k][q]
                for k in range(n):
                    a[p][k], a[q][k] = c * a[p][k] - s * a[q][k], s * a[p][k] + c * a[q][k]
                for k in range(n):
                    v[k][p], v[k][q] = c * v[k][p] - s * v[k][q], s * v[k][p] + c * v[k][q]
    order = sorted(range(n), key=lambda i: a[i][i])
    return [a[i][i] for i in order], [[v[k][i] for k in range(n)] for i in order]


def second(graph):
    return eigen(laplacian(graph))[0][1]


def until(graph, limit=1):
    """The rounds until the warmest and the coldest bath differ by less than one degree, when one bath starts at 80 and the others at 20."""
    u, m, k = [80] + [20] * (graph[0] - 1), laplacian(graph), 0
    while max(u) - min(u) >= limit:
        u = [a - STEP * b for a, b in zip(u, apply(m, u), strict=True)]
        k += 1
        if k > 5000:
            return None
    return k


START = [80, 20, 20, 20]
SHOWN = (0, 1, 2, 5, 10)
TABLE = [[round(v, 1) for v in rounds(FOUR, START, 10)[k]] for k in SHOWN]
MAPS = [TRIANGLES, LINE, JOINED, RING, ALL]

if __name__ == '__main__':
    m = laplacian(FOUR)
    assert degree(FOUR) == [3, 2, 2, 3] and m == [[3, -1, -1, -1], [-1, 2, 0, -1], [-1, 0, 2, -1], [-1, -1, -1, 3]]
    assert apply(m, START) == [180, -60, -60, -60] and TABLE[1] == [62, 26, 26, 26]
    assert TABLE == [[80, 20, 20, 20], [62, 26, 26, 26], [51.2, 29.6, 29.6, 29.6], [38.5, 33.8, 33.8, 33.8], [35.3, 34.9, 34.9, 34.9]]
    assert all(abs(sum(u) - 140) < 1e-9 for u in rounds(FOUR, START, 10)) and sum(START) / 4 == 35
    # one round is a stochastic matrix, if the step is not too large
    one = [[(i == j) - STEP * m[i][j] for j in range(4)] for i in range(4)]
    assert all(x >= 0 for row in one for x in row) and all(abs(sum(row[j] for row in one) - 1) < 1e-12 for j in range(4))
    assert rounds(FOUR, START, 1, step=1)[1][0] == -100
    # the bridges
    assert grumble(FOUR, START) == [3600, 3600, 3600, 0, 0]
    assert sum(grumble(FOUR, START)) == 10800 == sum(a * b for a, b in zip(START, apply(m, START), strict=True))
    assert round(sum(grumble(FOUR, rounds(FOUR, START, 1)[1]))) == 3888
    b = incidence(FOUR)
    assert [[sum(r[i] * r[j] for r in b) for j in range(4)] for i in range(4)] == m
    assert [round(x, 6) for x in eigen(m)[0]] == [0, 2, 4, 4]
    assert apply(m, [0, 1, -1, 0]) == [0, 2, -2, 0] and apply(b, START) == [60, 60, 60, 0, 0]
    # six islands
    assert [len(g[1]) for g in MAPS] == [6, 5, 7, 6, 15]
    assert [round(x, 6) for x in eigen(laplacian(TRIANGLES))[0]] == [0, 0, 3, 3, 3, 3]
    assert [sum(abs(x) < 1e-9 for x in eigen(laplacian(g))[0]) for g in MAPS] == [2, 1, 1, 1, 1]
    assert [round(abs(second(g)), 2) for g in MAPS] == [0, .27, .44, 1, 6] and [until(g) for g in MAPS] == [None, 134, 73, 36, 5]
    assert abs(second(JOINED) - (5 - sqrt(17)) / 2) < 1e-9 and abs(second(LINE) - (2 - sqrt(3))) < 1e-9
    weak = eigen(laplacian(JOINED))[1][1]
    assert [round(abs(x), 2) for x in weak] == [.46, .46, .26, .26, .46, .46] and weak[0] * weak[1] > 0 > weak[2] * weak[3]
    assert [round(x) for x in rounds(TRIANGLES, [80] + [20] * 5, 60)[-1]] == [40, 40, 40, 20, 20, 20]
